"""
PlantGuard AI - Plant Disease Detection Backend
FastAPI server with TensorFlow/Keras model for plant disease classification.

Compatible with Python 3.13.x
"""

from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
from pydantic import BaseModel
import numpy as np
from PIL import Image
import io
import os
import json
import uuid

app = FastAPI(
    title="PlantGuard AI API",
    description="Plant Disease Detection using Deep Learning",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
SECRET_KEY = os.getenv("SECRET_KEY", "plantguard-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1440  # 24 hours

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

# In-memory storage (use database in production)
users_db: dict = {}
scan_history: dict = {}

# Disease information database
DISEASES_DB = {
    "Tomato___Bacterial_spot": {
        "name": "Bacterial Spot",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "high",
        "description": "Bacterial spot is caused by Xanthomonas species and affects leaves, stems, and fruit of tomato plants. It causes significant yield loss in severe cases.",
        "symptoms": [
            "Small, dark, water-soaked spots on leaves",
            "Spots may have yellow halos",
            "Raised, scab-like spots on fruit",
            "Leaf yellowing and defoliation",
            "Reduced fruit quality and yield"
        ],
        "causes": [
            "Xanthomonas campestris pv. vesicatoria",
            "Warm, humid weather conditions",
            "Overhead irrigation or rain splash",
            "Contaminated seeds or transplants",
            "Infected plant debris"
        ],
        "prevention": [
            "Use certified disease-free seeds",
            "Practice crop rotation (2-3 years)",
            "Avoid overhead irrigation",
            "Remove and destroy infected plant material",
            "Use resistant tomato varieties"
        ],
        "treatment": [
            "Apply copper-based bactericides",
            "Use streptomycin sprays (where permitted)",
            "Remove severely infected plants",
            "Improve air circulation between plants",
            "Apply fixed copper + mancozeb combination"
        ]
    },
    "Tomato___Early_blight": {
        "name": "Early Blight",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Early blight is a fungal disease caused by Alternaria solani. It is one of the most common tomato diseases, affecting leaves, stems, and fruit.",
        "symptoms": [
            "Dark, concentric rings forming target-like spots",
            "Lower leaves affected first",
            "Yellowing around the spots",
            "Leaf drop progressing upward",
            "Dark, sunken lesions on stems and fruit"
        ],
        "causes": [
            "Alternaria solani fungus",
            "Warm, humid weather (24-29°C)",
            "Prolonged leaf wetness",
            "Poor air circulation",
            "Nutrient deficiency, especially nitrogen"
        ],
        "prevention": [
            "Practice crop rotation",
            "Remove plant debris after harvest",
            "Mulch around plants to prevent soil splash",
            "Water at the base of plants",
            "Provide adequate plant spacing"
        ],
        "treatment": [
            "Apply fungicides containing chlorothalonil",
            "Use copper-based fungicides",
            "Apply mancozeb or azoxystrobin",
            "Remove infected lower leaves",
            "Ensure proper nutrition for plant vigor"
        ]
    },
    "Tomato___Late_blight": {
        "name": "Late Blight",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "critical",
        "description": "Late blight is a devastating disease caused by Phytophthora infestans. It can destroy entire crops within days under favorable conditions.",
        "symptoms": [
            "Large, dark, water-soaked lesions on leaves",
            "White fuzzy growth on leaf undersides",
            "Rapid browning and death of foliage",
            "Dark, firm lesions on fruit",
            "Stems show dark brown to black lesions"
        ],
        "causes": [
            "Phytophthora infestans (oomycete)",
            "Cool, wet weather (15-25°C)",
            "High humidity (>90%)",
            "Prolonged leaf wetness",
            "Infected seed potatoes or transplants"
        ],
        "prevention": [
            "Use resistant varieties when available",
            "Avoid overhead irrigation",
            "Ensure good air circulation",
            "Remove volunteer potato plants",
            "Monitor weather forecasts for disease alerts"
        ],
        "treatment": [
            "Apply fungicides immediately (mefenoxam, chlorothalonil)",
            "Use systemic fungicides for active infections",
            "Remove and destroy all infected plant material",
            "Apply copper-based products",
            "Harvest unripe fruit to save crop if severe"
        ]
    },
    "Tomato___Leaf_Mold": {
        "name": "Leaf Mold",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Leaf mold is a fungal disease caused by Passalora fulva. It primarily affects greenhouse-grown tomatoes.",
        "symptoms": [
            "Pale green to yellow spots on upper leaf surface",
            "Olive-green to brown velvety mold on lower leaf surface",
            "Leaves curl and dry out",
            "Severe defoliation in advanced stages"
        ],
        "causes": [
            "Passalora fulva fungus",
            "High humidity (>85%)",
            "Poor air circulation",
            "Greenhouse conditions"
        ],
        "prevention": [
            "Improve air circulation and ventilation",
            "Reduce humidity in greenhouse",
            "Avoid wetting leaves when watering",
            "Use resistant varieties"
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb)",
            "Use copper-based fungicides",
            "Remove heavily infected leaves",
            "Improve ventilation immediately"
        ]
    },
    "Tomato___Septoria_leaf_spot": {
        "name": "Septoria Leaf Spot",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Septoria leaf spot is caused by the fungus Septoria lycopersici. It primarily affects the foliage.",
        "symptoms": [
            "Small circular spots with dark borders",
            "Gray or tan centers with tiny dark specks",
            "Lower leaves affected first",
            "Progressive yellowing and leaf drop"
        ],
        "causes": [
            "Septoria lycopersici fungus",
            "Warm, wet weather",
            "Rain splash dispersing spores",
            "Overhead irrigation"
        ],
        "prevention": [
            "Remove and destroy infected plant debris",
            "Practice crop rotation (3-4 years)",
            "Mulch to prevent soil splash",
            "Avoid overhead watering"
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, copper)",
            "Use mancozeb or azoxystrobin",
            "Remove infected lower leaves",
            "Ensure good plant nutrition"
        ]
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "name": "Two-Spotted Spider Mites",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Two-spotted spider mites are tiny arachnids that feed on plant cells, causing stippling and webbing.",
        "symptoms": [
            "Tiny yellow or white spots (stippling) on leaves",
            "Fine webbing on leaf undersides",
            "Leaves turn bronze or yellow",
            "Leaf curling and drying"
        ],
        "causes": [
            "Tetranychus urticae (two-spotted spider mite)",
            "Hot, dry conditions",
            "Dusty environments",
            "Water stress in plants"
        ],
        "prevention": [
            "Maintain adequate soil moisture",
            "Avoid dusty conditions near plants",
            "Encourage beneficial predatory mites",
            "Regular monitoring of leaf undersides"
        ],
        "treatment": [
            "Apply miticides (abamectin, spiromesifen)",
            "Use insecticidal soap or neem oil",
            "Introduce predatory mites",
            "Spray undersides of leaves thoroughly"
        ]
    },
    "Tomato___Target_Spot": {
        "name": "Target Spot",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Target spot is caused by the fungus Corynespora cassiicola. It affects leaves, stems, and fruit.",
        "symptoms": [
            "Brown lesions with concentric rings (target pattern)",
            "Yellow halos around lesions",
            "Premature defoliation",
            "Dark, sunken lesions on fruit"
        ],
        "causes": [
            "Corynespora cassiicola fungus",
            "Warm, humid conditions",
            "Prolonged leaf wetness",
            "Poor air circulation"
        ],
        "prevention": [
            "Remove and destroy crop debris",
            "Practice crop rotation",
            "Ensure proper plant spacing",
            "Avoid overhead irrigation"
        ],
        "treatment": [
            "Apply fungicides (azoxystrobin, difenoconazole)",
            "Use chlorothalonil or mancozeb",
            "Remove severely infected leaves",
            "Improve air circulation"
        ]
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "critical",
        "description": "Tomato Yellow Leaf Curl Virus (TYLCV) is a geminivirus transmitted by whiteflies. It causes severe stunting and yield loss.",
        "symptoms": [
            "Upward curling of leaves",
            "Yellowing of leaf margins",
            "Stunted plant growth",
            "Reduced flower production",
            "Small, misshapen fruit"
        ],
        "causes": [
            "Tomato Yellow Leaf Curl Virus (TYLCV)",
            "Transmitted by whiteflies (Bemisia tabaci)",
            "Infected transplants",
            "Weed hosts serving as reservoirs"
        ],
        "prevention": [
            "Use virus-resistant varieties",
            "Control whitefly populations",
            "Use reflective mulches to repel whiteflies",
            "Remove infected plants immediately"
        ],
        "treatment": [
            "No direct cure for virus-infected plants",
            "Remove and destroy infected plants",
            "Apply insecticides to control whiteflies",
            "Use neem oil or insecticidal soap"
        ]
    },
    "Tomato___Tomato_mosaic_virus": {
        "name": "Tomato Mosaic Virus",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": False,
        "severity": "high",
        "description": "Tomato Mosaic Virus (ToMV) is a highly contagious virus that causes mottling and distortion of leaves.",
        "symptoms": [
            "Light and dark green mottling on leaves",
            "Leaf curling and distortion",
            "Stunted growth",
            "Reduced fruit set",
            "Fruit may show yellow spots"
        ],
        "causes": [
            "Tomato Mosaic Virus (ToMV)",
            "Mechanical transmission through tools",
            "Contaminated seeds",
            "Infected plant debris"
        ],
        "prevention": [
            "Use certified virus-free seeds",
            "Disinfect tools with 10% bleach solution",
            "Wash hands before handling plants",
            "Remove infected plants immediately"
        ],
        "treatment": [
            "No cure for virus-infected plants",
            "Remove and destroy infected plants",
            "Disinfect all tools and equipment",
            "Use milk solution (20% milk) as sanitizer"
        ]
    },
    "Tomato___healthy": {
        "name": "Healthy",
        "plant": "Tomato",
        "plantScientific": "Solanum lycopersicum",
        "isHealthy": True,
        "severity": "none",
        "description": "The tomato plant appears healthy with no visible signs of disease. The leaves show normal coloration and structure.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Continue regular watering schedule",
            "Maintain proper fertilization",
            "Ensure adequate sunlight exposure",
            "Practice crop rotation"
        ],
        "treatment": []
    },
    "Potato___Early_blight": {
        "name": "Early Blight",
        "plant": "Potato",
        "plantScientific": "Solanum tuberosum",
        "isHealthy": False,
        "severity": "medium",
        "description": "Early blight in potatoes is caused by Alternaria solani. It affects foliage and can reduce tuber yield.",
        "symptoms": [
            "Dark, concentric rings on lower leaves",
            "Target-like spots with yellow halos",
            "Premature defoliation",
            "Dark, sunken lesions on tubers"
        ],
        "causes": [
            "Alternaria solani fungus",
            "Warm, humid weather",
            "Plant stress or nutrient deficiency",
            "Infected crop debris"
        ],
        "prevention": [
            "Practice crop rotation (3+ years)",
            "Remove and destroy crop debris",
            "Maintain adequate plant nutrition",
            "Use certified disease-free seed potatoes"
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb)",
            "Use azoxystrobin or pyraclostrobin",
            "Remove heavily infected foliage",
            "Ensure proper plant nutrition"
        ]
    },
    "Potato___Late_blight": {
        "name": "Late Blight",
        "plant": "Potato",
        "plantScientific": "Solanum tuberosum",
        "isHealthy": False,
        "severity": "critical",
        "description": "Late blight is the most devastating potato disease, caused by Phytophthora infestans.",
        "symptoms": [
            "Water-soaked lesions on leaves",
            "White sporulation on leaf undersides",
            "Rapid browning and death of foliage",
            "Dark, reddish-brown dry rot in tubers"
        ],
        "causes": [
            "Phytophthora infestans",
            "Cool, wet weather (10-25°C)",
            "High humidity and leaf wetness",
            "Infected seed potatoes"
        ],
        "prevention": [
            "Use certified disease-free seed potatoes",
            "Apply preventive fungicides",
            "Destroy all potato debris after harvest",
            "Use resistant varieties"
        ],
        "treatment": [
            "Apply systemic fungicides immediately",
            "Use metalaxyl/mefenoxam-based products",
            "Destroy all infected plants and tubers",
            "Harvest healthy tubers early if disease spreads"
        ]
    },
    "Potato___healthy": {
        "name": "Healthy",
        "plant": "Potato",
        "plantScientific": "Solanum tuberosum",
        "isHealthy": True,
        "severity": "none",
        "description": "The potato plant appears healthy with vigorous growth and no visible signs of disease.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Continue regular monitoring",
            "Maintain proper hilling practices",
            "Ensure adequate watering",
            "Practice crop rotation"
        ],
        "treatment": []
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "name": "Gray Leaf Spot",
        "plant": "Corn (Maize)",
        "plantScientific": "Zea mays",
        "isHealthy": False,
        "severity": "medium",
        "description": "Gray leaf spot is caused by Cercospora zeae-maydis and is one of the most yield-limiting diseases of corn.",
        "symptoms": [
            "Rectangular, gray to tan lesions",
            "Lesions parallel to leaf veins",
            "Starts on lower leaves and moves up"
        ],
        "causes": [
            "Cercospora zeae-maydis fungus",
            "Warm, humid conditions",
            "Extended periods of leaf wetness"
        ],
        "prevention": [
            "Practice crop rotation with non-host crops",
            "Use resistant hybrids",
            "Ensure adequate plant nutrition"
        ],
        "treatment": [
            "Apply fungicides (strobilurins, triazoles)",
            "Use pyraclostrobin or propiconazole",
            "Apply at tasseling for best results"
        ]
    },
    "Corn_(maize)___Common_rust_": {
        "name": "Common Rust",
        "plant": "Corn (Maize)",
        "plantScientific": "Zea mays",
        "isHealthy": False,
        "severity": "medium",
        "description": "Common rust is caused by Puccinia sorghi and produces cinnamon-brown pustules on corn leaves.",
        "symptoms": [
            "Cinnamon-brown oval pustules on leaves",
            "Pustules on both leaf surfaces",
            "Chlorotic halos around pustules"
        ],
        "causes": [
            "Puccinia sorghi fungus",
            "Cool, moist weather (16-22°C)",
            "Wind-dispersed spores"
        ],
        "prevention": [
            "Plant resistant hybrids",
            "Plant early to avoid peak rust periods",
            "Monitor fields regularly"
        ],
        "treatment": [
            "Apply fungicides if severe",
            "Use triazole or strobilurin fungicides",
            "Apply at early disease detection"
        ]
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "name": "Northern Leaf Blight",
        "plant": "Corn (Maize)",
        "plantScientific": "Zea mays",
        "isHealthy": False,
        "severity": "high",
        "description": "Northern corn leaf blight is caused by Exserohilum turcicum and produces distinctive cigar-shaped lesions.",
        "symptoms": [
            "Long, elliptical, cigar-shaped lesions",
            "Gray-green to tan colored lesions",
            "Lesions 1-6 inches long"
        ],
        "causes": [
            "Exserohilum turcicum fungus",
            "Moderate temperatures (18-27°C)",
            "High humidity and prolonged dew"
        ],
        "prevention": [
            "Use resistant hybrids (Ht genes)",
            "Practice crop rotation",
            "Manage crop residue"
        ],
        "treatment": [
            "Apply fungicides at disease onset",
            "Use strobilurin or triazole fungicides",
            "Protect upper canopy leaves"
        ]
    },
    "Corn_(maize)___healthy": {
        "name": "Healthy",
        "plant": "Corn (Maize)",
        "plantScientific": "Zea mays",
        "isHealthy": True,
        "severity": "none",
        "description": "The corn plant appears healthy with normal growth and development.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper spacing",
            "Ensure adequate fertilization",
            "Monitor for pests regularly"
        ],
        "treatment": []
    },
    "Apple___Apple_scab": {
        "name": "Apple Scab",
        "plant": "Apple",
        "plantScientific": "Malus domestica",
        "isHealthy": False,
        "severity": "medium",
        "description": "Apple scab is caused by Venturia inaequalis and is the most common disease of apple trees worldwide.",
        "symptoms": [
            "Olive-green to brown spots on leaves",
            "Velvety, circular lesions on leaf surface",
            "Scabby, cracked lesions on fruit",
            "Premature leaf and fruit drop"
        ],
        "causes": [
            "Venturia inaequalis fungus",
            "Cool, wet spring weather",
            "Prolonged rain or dew periods"
        ],
        "prevention": [
            "Remove and destroy fallen leaves",
            "Prune for better air circulation",
            "Apply dormant sprays",
            "Use resistant varieties"
        ],
        "treatment": [
            "Apply fungicides (captan, myclobutanil)",
            "Use sulfur or lime-sulfur sprays",
            "Apply systemic fungicides during wet periods"
        ]
    },
    "Apple___Black_rot": {
        "name": "Black Rot",
        "plant": "Apple",
        "plantScientific": "Malus domestica",
        "isHealthy": False,
        "severity": "high",
        "description": "Black rot is caused by Botryosphaeria obtusa and affects leaves, fruit, and branches.",
        "symptoms": [
            "Large brown spots with concentric rings on leaves",
            "Frog-eye leaf spot",
            "Black, rotting fruit",
            "Cankers on branches"
        ],
        "causes": [
            "Botryosphaeria obtusa fungus",
            "Warm, humid weather",
            "Wounds from insects or pruning"
        ],
        "prevention": [
            "Remove all mummified fruit and dead wood",
            "Prune out cankers and dead branches",
            "Maintain tree vigor"
        ],
        "treatment": [
            "Apply fungicides (captan, thiophanate-methyl)",
            "Prune out infected branches 6+ inches below canker",
            "Remove all mummified fruit"
        ]
    },
    "Apple___Cedar_apple_rust": {
        "name": "Cedar Apple Rust",
        "plant": "Apple",
        "plantScientific": "Malus domestica",
        "isHealthy": False,
        "severity": "medium",
        "description": "Cedar apple rust is caused by Gymnosporangium juniperi-virginianae and requires both apple and juniper hosts.",
        "symptoms": [
            "Bright yellow-orange spots on upper leaf surface",
            "Cup-shaped spore structures on leaf undersides",
            "Premature leaf drop"
        ],
        "causes": [
            "Gymnosporangium juniperi-virginianae fungus",
            "Requires both apple and juniper hosts",
            "Spring rains spread spores from juniper"
        ],
        "prevention": [
            "Remove nearby juniper/cedar trees if possible",
            "Use resistant apple varieties",
            "Apply preventive fungicides in spring"
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, mancozeb)",
            "Begin applications at pink bud stage",
            "Repeat applications during wet springs"
        ]
    },
    "Apple___healthy": {
        "name": "Healthy",
        "plant": "Apple",
        "plantScientific": "Malus domestica",
        "isHealthy": True,
        "severity": "none",
        "description": "The apple tree leaves appear healthy with normal coloration and no signs of disease.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper pruning schedule",
            "Ensure adequate nutrition",
            "Monitor for pest and disease regularly"
        ],
        "treatment": []
    },
    "Grape___Black_rot": {
        "name": "Black Rot",
        "plant": "Grape",
        "plantScientific": "Vitis vinifera",
        "isHealthy": False,
        "severity": "high",
        "description": "Black rot is caused by Guignardia bidwellii and is one of the most serious diseases of grapes.",
        "symptoms": [
            "Small, circular, reddish-brown spots on leaves",
            "Black, shriveled, mummified berries",
            "Tan lesions on shoots"
        ],
        "causes": [
            "Guignardia bidwellii fungus",
            "Warm, humid weather (20-27°C)",
            "Rainy periods during growing season"
        ],
        "prevention": [
            "Remove and destroy mummified berries",
            "Prune for better air circulation",
            "Apply dormant sprays"
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, mancozeb)",
            "Use captan or ziram",
            "Begin applications before bloom"
        ]
    },
    "Grape___Esca_(Black_Measles)": {
        "name": "Esca (Black Measles)",
        "plant": "Grape",
        "plantScientific": "Vitis vinifera",
        "isHealthy": False,
        "severity": "critical",
        "description": "Esca is a complex disease caused by multiple fungi that affects the woody tissue of grapevines.",
        "symptoms": [
            "Interveinal chlorosis and necrosis on leaves",
            "Tiger-stripe pattern on leaves",
            "Black spots (measles) on berries",
            "Internal wood staining and decay"
        ],
        "causes": [
            "Complex of fungi (Phaeomoniella, Phaeoacremonium)",
            "Wounds from pruning",
            "Stress conditions"
        ],
        "prevention": [
            "Use clean planting material",
            "Apply wound protectants after pruning",
            "Maintain vine vigor"
        ],
        "treatment": [
            "No effective cure once infected",
            "Apply Trichoderma to pruning wounds",
            "Paint large wounds with sealants"
        ]
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "name": "Leaf Blight",
        "plant": "Grape",
        "plantScientific": "Vitis vinifera",
        "isHealthy": False,
        "severity": "medium",
        "description": "Isariopsis leaf spot is caused by Pseudocercospora vitis and is common in warm, humid regions.",
        "symptoms": [
            "Dark brown to black spots on leaves",
            "Irregular shaped lesions",
            "Premature defoliation"
        ],
        "causes": [
            "Pseudocercospora vitis fungus",
            "Warm, humid conditions",
            "Prolonged leaf wetness"
        ],
        "prevention": [
            "Practice canopy management",
            "Ensure proper vine spacing",
            "Remove infected leaves"
        ],
        "treatment": [
            "Apply fungicides (mancozeb, copper)",
            "Use systemic fungicides for severe infections",
            "Improve canopy management"
        ]
    },
    "Grape___healthy": {
        "name": "Healthy",
        "plant": "Grape",
        "plantScientific": "Vitis vinifera",
        "isHealthy": True,
        "severity": "none",
        "description": "The grape vine appears healthy with normal leaf development and no disease symptoms.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper canopy management",
            "Ensure good air circulation",
            "Monitor regularly for disease"
        ],
        "treatment": []
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "name": "Citrus Greening (Huanglongbing)",
        "plant": "Orange",
        "plantScientific": "Citrus sinensis",
        "isHealthy": False,
        "severity": "critical",
        "description": "Huanglongbing (HLB) or citrus greening is a devastating bacterial disease spread by Asian citrus psyllids.",
        "symptoms": [
            "Blotchy mottled leaves",
            "Yellowing of leaf veins",
            "Small, lopsided, green fruit",
            "Bitter, inedible fruit",
            "Tree decline and death"
        ],
        "causes": [
            "Candidatus Liberibacter asiaticus bacterium",
            "Transmitted by Asian citrus psyllid",
            "Infected budwood"
        ],
        "prevention": [
            "Control Asian citrus psyllid populations",
            "Use disease-free nursery stock",
            "Remove infected trees immediately"
        ],
        "treatment": [
            "No cure for infected trees",
            "Remove and destroy infected trees",
            "Control psyllid vectors with insecticides"
        ]
    },
    "Peach___Bacterial_spot": {
        "name": "Bacterial Spot",
        "plant": "Peach",
        "plantScientific": "Prunus persica",
        "isHealthy": False,
        "severity": "medium",
        "description": "Bacterial spot of peach is caused by Xanthomonas arboricola pv. pruni.",
        "symptoms": [
            "Small, angular, water-soaked spots on leaves",
            "Shot-holes in leaves",
            "Sunken lesions on fruit"
        ],
        "causes": [
            "Xanthomonas arboricola pv. pruni",
            "Warm, wet weather",
            "Overhead irrigation"
        ],
        "prevention": [
            "Plant resistant varieties",
            "Avoid overhead irrigation",
            "Apply copper sprays"
        ],
        "treatment": [
            "Apply copper-based bactericides",
            "Use oxytetracycline sprays",
            "Improve air circulation through pruning"
        ]
    },
    "Peach___healthy": {
        "name": "Healthy",
        "plant": "Peach",
        "plantScientific": "Prunus persica",
        "isHealthy": True,
        "severity": "none",
        "description": "The peach tree appears healthy with no visible signs of disease.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper pruning",
            "Apply dormant sprays",
            "Monitor for diseases regularly"
        ],
        "treatment": []
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "name": "Powdery Mildew",
        "plant": "Cherry",
        "plantScientific": "Prunus avium",
        "isHealthy": False,
        "severity": "medium",
        "description": "Powdery mildew is caused by Podosphaera clandestina and affects cherry leaves and shoots.",
        "symptoms": [
            "White, powdery growth on leaf surfaces",
            "Curled and distorted young leaves",
            "Stunted shoot growth"
        ],
        "causes": [
            "Podosphaera clandestina fungus",
            "Moderate temperatures (15-25°C)",
            "High humidity but not necessarily rain"
        ],
        "prevention": [
            "Prune for good air circulation",
            "Remove infected shoots",
            "Plant in sunny locations"
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, sulfur)",
            "Use potassium bicarbonate sprays",
            "Apply neem oil"
        ]
    },
    "Cherry_(including_sour)___healthy": {
        "name": "Healthy",
        "plant": "Cherry",
        "plantScientific": "Prunus avium",
        "isHealthy": True,
        "severity": "none",
        "description": "The cherry tree appears healthy with normal leaf growth.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper pruning",
            "Ensure good air circulation",
            "Monitor for diseases"
        ],
        "treatment": []
    },
    "Strawberry___Leaf_scorch": {
        "name": "Leaf Scorch",
        "plant": "Strawberry",
        "plantScientific": "Fragaria × ananassa",
        "isHealthy": False,
        "severity": "medium",
        "description": "Leaf scorch is caused by the fungus Diplocarpon earlianum.",
        "symptoms": [
            "Dark purple spots on upper leaf surface",
            "Leaves appear burned or scorched",
            "Premature leaf drying"
        ],
        "causes": [
            "Diplocarpon earlianum fungus",
            "Warm, wet weather",
            "Rain splash dispersing spores"
        ],
        "prevention": [
            "Remove old and infected leaves",
            "Use disease-free transplants",
            "Ensure good air circulation"
        ],
        "treatment": [
            "Apply fungicides (captan, myclobutanil)",
            "Remove and destroy infected leaves",
            "Renovate beds after harvest"
        ]
    },
    "Strawberry___healthy": {
        "name": "Healthy",
        "plant": "Strawberry",
        "plantScientific": "Fragaria × ananassa",
        "isHealthy": True,
        "severity": "none",
        "description": "The strawberry plant appears healthy with vigorous leaf growth.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper irrigation",
            "Remove old leaves regularly",
            "Ensure good drainage"
        ],
        "treatment": []
    },
    "Soybean___healthy": {
        "name": "Healthy",
        "plant": "Soybean",
        "plantScientific": "Glycine max",
        "isHealthy": True,
        "severity": "none",
        "description": "The soybean plant appears healthy with normal growth.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Use quality seeds",
            "Practice crop rotation",
            "Monitor for diseases regularly"
        ],
        "treatment": []
    },
    "Squash___Powdery_mildew": {
        "name": "Powdery Mildew",
        "plant": "Squash",
        "plantScientific": "Cucurbita spp.",
        "isHealthy": False,
        "severity": "medium",
        "description": "Powdery mildew is a common fungal disease of squash.",
        "symptoms": [
            "White powdery spots on leaf surfaces",
            "Yellowing and premature leaf death",
            "Reduced fruit quality"
        ],
        "causes": [
            "Podosphaera xanthii fungus",
            "Warm, dry conditions",
            "High humidity without rain"
        ],
        "prevention": [
            "Use resistant varieties",
            "Ensure proper plant spacing",
            "Monitor early for symptoms"
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, sulfur)",
            "Use potassium bicarbonate sprays",
            "Apply neem oil"
        ]
    },
    "Pepper,_bell___Bacterial_spot": {
        "name": "Bacterial Spot",
        "plant": "Bell Pepper",
        "plantScientific": "Capsicum annuum",
        "isHealthy": False,
        "severity": "high",
        "description": "Bacterial spot of pepper is caused by Xanthomonas species.",
        "symptoms": [
            "Small, circular, water-soaked spots on leaves",
            "Shot-holing of leaves",
            "Raised, scab-like spots on fruit"
        ],
        "causes": [
            "Xanthomonas campestris pv. vesicatoria",
            "Warm, wet weather",
            "Contaminated seeds"
        ],
        "prevention": [
            "Use certified disease-free seeds",
            "Practice crop rotation",
            "Avoid overhead irrigation"
        ],
        "treatment": [
            "Apply copper-based bactericides",
            "Use copper + mancozeb combinations",
            "Remove severely infected plants"
        ]
    },
    "Pepper,_bell___healthy": {
        "name": "Healthy",
        "plant": "Bell Pepper",
        "plantScientific": "Capsicum annuum",
        "isHealthy": True,
        "severity": "none",
        "description": "The bell pepper plant appears healthy with normal leaf coloration.",
        "symptoms": [],
        "causes": [],
        "prevention": [
            "Maintain proper watering",
            "Ensure adequate nutrition",
            "Monitor for pests and diseases"
        ],
        "treatment": []
    },
    "Blueberry___healthy": {
        "name": "Healthy",
        "plant": "Blueberry",
        "plantScientific": "Vaccinium corymbosum",
        "isHealthy": True,
        "severity": "none",
        "description": "The blueberry plant appears healthy.",
        "symptoms": [],
        "causes": [],
        "prevention": ["Maintain proper soil pH", "Ensure adequate watering"],
        "treatment": []
    },
    "Raspberry___healthy": {
        "name": "Healthy",
        "plant": "Raspberry",
        "plantScientific": "Rubus idaeus",
        "isHealthy": True,
        "severity": "none",
        "description": "The raspberry plant appears healthy.",
        "symptoms": [],
        "causes": [],
        "prevention": ["Maintain proper spacing", "Prune regularly"],
        "treatment": []
    }
}

# ============ Pydantic Models ============

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: dict

# ============ ML Model Class ============

class PlantDiseaseModel:
    def __init__(self):
        self.model = None
        self.class_names = [
            "Apple___Apple_scab",
            "Apple___Black_rot",
            "Apple___Cedar_apple_rust",
            "Apple___healthy",
            "Blueberry___healthy",
            "Cherry_(including_sour)___Powdery_mildew",
            "Cherry_(including_sour)___healthy",
            "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
            "Corn_(maize)___Common_rust_",
            "Corn_(maize)___Northern_Leaf_Blight",
            "Corn_(maize)___healthy",
            "Grape___Black_rot",
            "Grape___Esca_(Black_Measles)",
            "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
            "Grape___healthy",
            "Orange___Haunglongbing_(Citrus_greening)",
            "Peach___Bacterial_spot",
            "Peach___healthy",
            "Pepper,_bell___Bacterial_spot",
            "Pepper,_bell___healthy",
            "Potato___Early_blight",
            "Potato___Late_blight",
            "Potato___healthy",
            "Raspberry___healthy",
            "Soybean___healthy",
            "Squash___Powdery_mildew",
            "Strawberry___Leaf_scorch",
            "Strawberry___healthy",
            "Tomato___Bacterial_spot",
            "Tomato___Early_blight",
            "Tomato___Late_blight",
            "Tomato___Leaf_Mold",
            "Tomato___Septoria_leaf_spot",
            "Tomato___Spider_mites Two-spotted_spider_mite",
            "Tomato___Target_Spot",
            "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
            "Tomato___Tomato_mosaic_virus",
            "Tomato___healthy"
        ]
        self.model_loaded = False
        
    def load_model(self, model_path: str = "model/plant_disease_model.keras"):
        """Load the trained model"""
        try:
            import tensorflow as tf
            if os.path.exists(model_path):
                self.model = tf.keras.models.load_model(model_path)
                self.model_loaded = True
                print(f"✅ Model loaded from {model_path}")
                return True
            else:
                print(f"⚠️ Model file not found at: {model_path}")
                print("📝 Using demo mode with simulated predictions")
                return False
        except ImportError:
            print("⚠️ TensorFlow not installed")
            print("📝 Using demo mode with simulated predictions")
            return False
        except Exception as e:
            print(f"⚠️ Model not loaded: {e}")
            print("📝 Using demo mode with simulated predictions")
            return False
    
    def predict(self, image_bytes: bytes) -> dict:
        """Predict disease from image"""
        if self.model_loaded:
            return self._predict_with_model(image_bytes)
        else:
            return self._predict_demo(image_bytes)
    
    def _predict_with_model(self, image_bytes: bytes) -> dict:
        """Real prediction using TensorFlow model"""
        import tensorflow as tf
        
        # Preprocess image
        img = Image.open(io.BytesIO(image_bytes))
        img = img.convert('RGB')
        img = img.resize((224, 224))
        img_array = tf.keras.preprocessing.image.img_to_array(img)
        img_array = img_array / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        # Predict
        predictions = self.model.predict(img_array, verbose=0)
        predicted_class_idx = int(np.argmax(predictions[0]))
        confidence = float(predictions[0][predicted_class_idx]) * 100
        predicted_class = self.class_names[predicted_class_idx]
        
        # Get disease info
        disease_info = DISEASES_DB.get(predicted_class, {
            "name": predicted_class.split("___")[1].replace("_", " ") if "___" in predicted_class else predicted_class,
            "plant": predicted_class.split("___")[0] if "___" in predicted_class else "Unknown",
            "plantScientific": "",
            "isHealthy": "healthy" in predicted_class.lower(),
            "severity": "none" if "healthy" in predicted_class.lower() else "medium",
            "description": f"Disease detected: {predicted_class}",
            "symptoms": [],
            "causes": [],
            "prevention": [],
            "treatment": []
        })
        
        return {
            "disease": disease_info["name"],
            "confidence": round(confidence, 1),
            "plant": disease_info["plant"],
            "plantScientific": disease_info.get("plantScientific", ""),
            "isHealthy": disease_info["isHealthy"],
            "severity": disease_info["severity"],
            "description": disease_info["description"],
            "symptoms": disease_info["symptoms"],
            "causes": disease_info["causes"],
            "prevention": disease_info["prevention"],
            "treatment": disease_info["treatment"]
        }
    
    def _predict_demo(self, image_bytes: bytes) -> dict:
        """Demo prediction for testing without trained model"""
        import random
        
        # Random prediction for demo
        predicted_class = random.choice(self.class_names)
        confidence = random.uniform(75, 99)
        
        disease_info = DISEASES_DB.get(predicted_class, {
            "name": predicted_class.split("___")[1].replace("_", " ") if "___" in predicted_class else predicted_class,
            "plant": predicted_class.split("___")[0] if "___" in predicted_class else "Unknown",
            "plantScientific": "",
            "isHealthy": "healthy" in predicted_class.lower(),
            "severity": "none" if "healthy" in predicted_class.lower() else random.choice(["low", "medium", "high"]),
            "description": f"This is a simulated prediction for {predicted_class}.",
            "symptoms": ["Simulated symptom 1", "Simulated symptom 2"],
            "causes": ["Simulated cause 1", "Simulated cause 2"],
            "prevention": ["Simulated prevention 1", "Simulated prevention 2"],
            "treatment": ["Simulated treatment 1", "Simulated treatment 2"]
        })
        
        return {
            "disease": disease_info["name"],
            "confidence": round(confidence, 1),
            "plant": disease_info["plant"],
            "plantScientific": disease_info.get("plantScientific", ""),
            "isHealthy": disease_info["isHealthy"],
            "severity": disease_info["severity"],
            "description": disease_info["description"],
            "symptoms": disease_info["symptoms"],
            "causes": disease_info["causes"],
            "prevention": disease_info["prevention"],
            "treatment": disease_info["treatment"]
        }

# Initialize model
ml_model = PlantDiseaseModel()

# ============ Helper Functions ============

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = users_db.get(email)
    if user is None:
        raise credentials_exception
    return user

# ============ API Routes ============

@app.get("/")
async def root():
    return {
        "name": "PlantGuard AI API",
        "version": "1.0.0",
        "status": "running",
        "model_loaded": ml_model.model_loaded,
        "endpoints": {
            "docs": "/docs",
            "health": "/api/health",
            "predict": "/api/predict",
            "auth": "/api/auth/login"
        }
    }

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": ml_model.model_loaded,
        "num_classes": len(ml_model.class_names),
        "timestamp": datetime.utcnow().isoformat()
    }

# Auth Routes
@app.post("/api/auth/register", response_model=Token)
async def register(user: UserCreate):
    if user.email in users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = pwd_context.hash(user.password)
    user_data = {
        "id": str(uuid.uuid4()),
        "name": user.name,
        "email": user.email,
        "password": hashed_password,
        "created_at": datetime.utcnow().isoformat()
    }
    users_db[user.email] = user_data
    scan_history[user.email] = []
    
    access_token = create_access_token(data={"sub": user.email})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user_data["id"],
            "name": user_data["name"],
            "email": user_data["email"]
        }
    }

@app.post("/api/auth/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_db.get(form_data.username)
    
    if not user or not pwd_context.verify(form_data.password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )
    
    access_token = create_access_token(data={"sub": user["email"]})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }
    }

@app.get("/api/auth/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    return {
        "id": current_user["id"],
        "name": current_user["name"],
        "email": current_user["email"]
    }

# Prediction Routes
@app.post("/api/predict")
async def predict_disease(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user)
):
    # Validate file type
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Read image
    contents = await file.read()
    
    # Validate file size (max 10MB)
    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File too large (max 10MB)")
    
    # Get prediction
    result = ml_model.predict(contents)
    
    # Generate scan ID
    scan_id = f"scan_{uuid.uuid4().hex[:12]}"
    
    # Save to history
    scan_record = {
        "id": scan_id,
        "userId": current_user["email"],
        "createdAt": datetime.utcnow().isoformat(),
        **result
    }
    
    if current_user["email"] not in scan_history:
        scan_history[current_user["email"]] = []
    scan_history[current_user["email"]].append(scan_record)
    
    return scan_record

# History Routes
@app.get("/api/history")
async def get_history(current_user: dict = Depends(get_current_user)):
    return scan_history.get(current_user["email"], [])

@app.get("/api/history/{scan_id}")
async def get_scan_detail(scan_id: str, current_user: dict = Depends(get_current_user)):
    user_history = scan_history.get(current_user["email"], [])
    scan = next((s for s in user_history if s["id"] == scan_id), None)
    
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    
    return scan

@app.delete("/api/history/{scan_id}")
async def delete_scan(scan_id: str, current_user: dict = Depends(get_current_user)):
    user_history = scan_history.get(current_user["email"], [])
    scan_history[current_user["email"]] = [s for s in user_history if s["id"] != scan_id]
    return {"message": "Scan deleted successfully"}

# Statistics Route
@app.get("/api/stats")
async def get_stats(current_user: dict = Depends(get_current_user)):
    user_history = scan_history.get(current_user["email"], [])
    
    total_scans = len(user_history)
    healthy_count = sum(1 for s in user_history if s.get("isHealthy", False))
    diseased_count = total_scans - healthy_count
    avg_confidence = sum(s.get("confidence", 0) for s in user_history) / total_scans if total_scans > 0 else 0
    
    # Disease distribution
    disease_counts: dict = {}
    for scan in user_history:
        if not scan.get("isHealthy"):
            disease = scan.get("disease", "Unknown")
            disease_counts[disease] = disease_counts.get(disease, 0) + 1
    
    return {
        "totalScans": total_scans,
        "healthyPlants": healthy_count,
        "diseasedPlants": diseased_count,
        "averageConfidence": round(avg_confidence, 1),
        "diseaseDistribution": disease_counts
    }

# Model training info
@app.get("/api/model/info")
async def model_info():
    return {
        "model_loaded": ml_model.model_loaded,
        "num_classes": len(ml_model.class_names),
        "class_names": ml_model.class_names,
        "input_shape": [224, 224, 3],
        "architecture": "CNN (Convolutional Neural Network)",
        "dataset": "PlantVillage",
        "supported_plants": [
            "Apple", "Blueberry", "Cherry", "Corn", "Grape",
            "Orange", "Peach", "Pepper", "Potato", "Raspberry",
            "Soybean", "Squash", "Strawberry", "Tomato"
        ]
    }

# Load model on startup
@app.on_event("startup")
async def startup_event():
    print("\n" + "="*50)
    print("🌱 PlantGuard AI API Starting...")
    print("="*50)
    
    model_path = os.getenv("MODEL_PATH", "model/plant_disease_model.keras")
    ml_model.load_model(model_path)
    
    print(f"📊 Disease classes: {len(ml_model.class_names)}")
    print(f"🔗 API Docs: http://localhost:8000/docs")
    print("="*50 + "\n")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
