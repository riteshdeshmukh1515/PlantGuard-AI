import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

const resources = {
  en: {
    translation: {
      app: {
        name: 'PlantGuard AI',
        tagline: 'Intelligent Plant Disease Detection',
        description: 'Upload a leaf image to detect diseases instantly using our advanced AI model.'
      },
      nav: {
        home: 'Home',
        dashboard: 'Dashboard',
        scan: 'Scan',
        history: 'History',
        settings: 'Settings',
        login: 'Login',
        register: 'Register',
        logout: 'Logout',
        profile: 'Profile'
      },
      auth: {
        loginTitle: 'Welcome Back',
        loginSubtitle: 'Sign in to your account',
        registerTitle: 'Create Account',
        registerSubtitle: 'Join PlantGuard AI today',
        email: 'Email Address',
        password: 'Password',
        confirmPassword: 'Confirm Password',
        name: 'Full Name',
        loginBtn: 'Sign In',
        registerBtn: 'Create Account',
        forgotPassword: 'Forgot Password?',
        noAccount: "Don't have an account?",
        hasAccount: 'Already have an account?',
        signUp: 'Sign Up',
        signIn: 'Sign In'
      },
      home: {
        heroTitle: 'Detect Plant Diseases',
        heroTitleHighlight: 'with AI Precision',
        heroSubtitle: 'Our advanced deep learning model can identify 38 different plant diseases with over 97% accuracy. Protect your crops and gardens with instant diagnosis.',
        getStarted: 'Get Started',
        learnMore: 'Learn More',
        features: 'Features',
        howItWorks: 'How It Works',
        upload: 'Upload Image',
        uploadDesc: 'Take a photo or upload an image of the affected leaf',
        analyze: 'AI Analysis',
        analyzeDesc: 'Our CNN model analyzes the image in seconds',
        results: 'Get Results',
        resultsDesc: 'Receive detailed disease information and treatment',
        stats: {
          accuracy: '97.2%',
          accuracyLabel: 'Detection Accuracy',
          diseases: '38+',
          diseasesLabel: 'Diseases Detected',
          scans: '1M+',
          scansLabel: 'Scans Performed',
          plants: '14',
          plantsLabel: 'Plant Species'
        },
        supportedPlants: 'Supported Plants',
        cta: {
          title: 'Ready to Protect Your Plants?',
          subtitle: 'Start detecting diseases with our AI-powered platform',
          button: 'Start Scanning Now'
        }
      },
      scan: {
        title: 'Plant Disease Detection',
        subtitle: 'Upload or capture a leaf image for instant analysis',
        upload: 'Upload Image',
        camera: 'Use Camera',
        dragDrop: 'Drag & drop your leaf image here',
        or: 'or',
        browse: 'Browse Files',
        supported: 'Supports JPG, PNG, WEBP (Max 10MB)',
        analyze: 'Analyze Image',
        analyzing: 'Analyzing...',
        clear: 'Clear',
        retake: 'Retake',
        result: {
          title: 'Detection Result',
          disease: 'Disease',
          confidence: 'Confidence',
          plant: 'Plant',
          severity: 'Severity',
          healthy: 'Healthy',
          description: 'Description',
          symptoms: 'Symptoms',
          causes: 'Causes',
          prevention: 'Prevention',
          treatment: 'Treatment',
          saveHistory: 'Save to History',
          newScan: 'New Scan',
          downloadReport: 'Download Report'
        }
      },
      dashboard: {
        title: 'Dashboard',
        subtitle: 'Overview of your plant health monitoring',
        totalScans: 'Total Scans',
        healthyPlants: 'Healthy Plants',
        diseasedPlants: 'Diseased Plants',
        accuracy: 'Avg Confidence',
        recentScans: 'Recent Scans',
        diseaseDistribution: 'Disease Distribution',
        scanTrend: 'Scan Trend',
        topDiseases: 'Most Common Diseases',
        healthyVsDiseased: 'Healthy vs Diseased',
        monthlyScans: 'Monthly Scans',
        noData: 'No data available yet. Start scanning plants!'
      },
      history: {
        title: 'Scan History',
        subtitle: 'View all your previous plant disease detections',
        search: 'Search history...',
        filterAll: 'All',
        filterHealthy: 'Healthy',
        filterDiseased: 'Diseased',
        noHistory: 'No scan history found',
        startScanning: 'Start scanning to see your history here',
        delete: 'Delete',
        viewDetails: 'View Details',
        date: 'Date',
        plant: 'Plant',
        disease: 'Disease',
        confidence: 'Confidence'
      },
      settings: {
        title: 'Settings',
        subtitle: 'Customize your experience',
        appearance: 'Appearance',
        darkMode: 'Dark Mode',
        darkModeDesc: 'Switch between light and dark theme',
        language: 'Language',
        languageDesc: 'Choose your preferred language',
        notifications: 'Notifications',
        notificationsDesc: 'Manage notification preferences',
        account: 'Account',
        changePassword: 'Change Password',
        deleteAccount: 'Delete Account',
        exportData: 'Export Data',
        about: 'About',
        version: 'Version',
        save: 'Save Changes'
      },
      common: {
        loading: 'Loading...',
        error: 'Error',
        success: 'Success',
        cancel: 'Cancel',
        save: 'Save',
        delete: 'Delete',
        edit: 'Edit',
        close: 'Close',
        back: 'Back',
        next: 'Next',
        search: 'Search',
        noResults: 'No results found',
        confirmDelete: 'Are you sure you want to delete this?',
        saved: 'Changes saved successfully!',
        deleted: 'Deleted successfully!'
      },
      severity: {
        low: 'Low',
        medium: 'Medium',
        high: 'High',
        critical: 'Critical'
      },
      diseases: {
        healthy: 'Healthy',
        bacterialSpot: 'Bacterial Spot',
        earlyBlight: 'Early Blight',
        lateBlight: 'Late Blight',
        leafMold: 'Leaf Mold',
        septoriaLeafSpot: 'Septoria Leaf Spot',
        spiderMites: 'Spider Mites',
        targetSpot: 'Target Spot',
        yellowLeafCurlVirus: 'Yellow Leaf Curl Virus',
        mosaicVirus: 'Mosaic Virus',
        powderyMildew: 'Powdery Mildew'
      }
    }
  },
  hi: {
    translation: {
      app: {
        name: 'प्लांटगार्ड AI',
        tagline: 'बुद्धिमान पौध रोग पहचान',
        description: 'हमारे उन्नत AI मॉडल का उपयोग करके रोगों का तुरंत पता लगाने के लिए पत्ती की छवि अपलोड करें।'
      },
      nav: {
        home: 'होम',
        dashboard: 'डैशबोर्ड',
        scan: 'स्कैन',
        history: 'इतिहास',
        settings: 'सेटिंग्स',
        login: 'लॉगिन',
        register: 'रजिस्टर',
        logout: 'लॉगआउट',
        profile: 'प्रोफ़ाइल'
      },
      auth: {
        loginTitle: 'वापस स्वागत है',
        loginSubtitle: 'अपने खाते में साइन इन करें',
        registerTitle: 'खाता बनाएं',
        registerSubtitle: 'आज ही प्लांटगार्ड AI से जुड़ें',
        email: 'ईमेल पता',
        password: 'पासवर्ड',
        confirmPassword: 'पासवर्ड की पुष्टि करें',
        name: 'पूरा नाम',
        loginBtn: 'साइन इन करें',
        registerBtn: 'खाता बनाएं',
        forgotPassword: 'पासवर्ड भूल गए?',
        noAccount: 'खाता नहीं है?',
        hasAccount: 'पहले से खाता है?',
        signUp: 'साइन अप करें',
        signIn: 'साइन इन करें'
      },
      home: {
        heroTitle: 'पौध रोगों का पता लगाएं',
        heroTitleHighlight: 'AI सटीकता के साथ',
        heroSubtitle: 'हमारा उन्नत डीप लर्निंग मॉडल 97% से अधिक सटीकता के साथ 38 विभिन्न पौध रोगों की पहचान कर सकता है।',
        getStarted: 'शुरू करें',
        learnMore: 'और जानें',
        features: 'विशेषताएं',
        howItWorks: 'यह कैसे काम करता है',
        upload: 'छवि अपलोड करें',
        uploadDesc: 'प्रभावित पत्ती की तस्वीर लें या छवि अपलोड करें',
        analyze: 'AI विश्लेषण',
        analyzeDesc: 'हमारा CNN मॉडल सेकंडों में छवि का विश्लेषण करता है',
        results: 'परिणाम प्राप्त करें',
        resultsDesc: 'विस्तृत रोग जानकारी और उपचार प्राप्त करें',
        stats: {
          accuracy: '97.2%',
          accuracyLabel: 'पहचान सटीकता',
          diseases: '38+',
          diseasesLabel: 'रोग पहचाने गए',
          scans: '1M+',
          scansLabel: 'स्कैन किए गए',
          plants: '14',
          plantsLabel: 'पौध प्रजातियां'
        },
        supportedPlants: 'समर्थित पौधे',
        cta: {
          title: 'अपने पौधों की सुरक्षा के लिए तैयार?',
          subtitle: 'हमारे AI-संचालित प्लेटफॉर्म से रोगों का पता लगाना शुरू करें',
          button: 'अभी स्कैन शुरू करें'
        }
      },
      scan: {
        title: 'पौध रोग पहचान',
        subtitle: 'तत्काल विश्लेषण के लिए पत्ती की छवि अपलोड या कैप्चर करें',
        upload: 'छवि अपलोड करें',
        camera: 'कैमरा उपयोग करें',
        dragDrop: 'अपनी पत्ती की छवि यहां खींचें और छोड़ें',
        or: 'या',
        browse: 'फ़ाइलें ब्राउज़ करें',
        supported: 'JPG, PNG, WEBP समर्थित (अधिकतम 10MB)',
        analyze: 'छवि का विश्लेषण करें',
        analyzing: 'विश्लेषण हो रहा है...',
        clear: 'साफ़ करें',
        retake: 'फिर से लें',
        result: {
          title: 'पहचान परिणाम',
          disease: 'रोग',
          confidence: 'विश्वास',
          plant: 'पौधा',
          severity: 'गंभीरता',
          healthy: 'स्वस्थ',
          description: 'विवरण',
          symptoms: 'लक्षण',
          causes: 'कारण',
          prevention: 'रोकथाम',
          treatment: 'उपचार',
          saveHistory: 'इतिहास में सहेजें',
          newScan: 'नया स्कैन',
          downloadReport: 'रिपोर्ट डाउनलोड करें'
        }
      },
      dashboard: {
        title: 'डैशबोर्ड',
        subtitle: 'आपके पौध स्वास्थ्य निगरानी का अवलोकन',
        totalScans: 'कुल स्कैन',
        healthyPlants: 'स्वस्थ पौधे',
        diseasedPlants: 'रोगग्रस्त पौधे',
        accuracy: 'औसत विश्वास',
        recentScans: 'हाल के स्कैन',
        diseaseDistribution: 'रोग वितरण',
        scanTrend: 'स्कैन रुझान',
        topDiseases: 'सबसे आम रोग',
        healthyVsDiseased: 'स्वस्थ बनाम रोगग्रस्त',
        monthlyScans: 'मासिक स्कैन',
        noData: 'अभी तक कोई डेटा उपलब्ध नहीं है। पौधों को स्कैन करना शुरू करें!'
      },
      history: {
        title: 'स्कैन इतिहास',
        subtitle: 'अपने पिछले सभी पौध रोग पहचान देखें',
        search: 'इतिहास खोजें...',
        filterAll: 'सभी',
        filterHealthy: 'स्वस्थ',
        filterDiseased: 'रोगग्रस्त',
        noHistory: 'कोई स्कैन इतिहास नहीं मिला',
        startScanning: 'अपना इतिहास देखने के लिए स्कैन करना शुरू करें',
        delete: 'हटाएं',
        viewDetails: 'विवरण देखें',
        date: 'तारीख',
        plant: 'पौधा',
        disease: 'रोग',
        confidence: 'विश्वास'
      },
      settings: {
        title: 'सेटिंग्स',
        subtitle: 'अपने अनुभव को अनुकूलित करें',
        appearance: 'दिखावट',
        darkMode: 'डार्क मोड',
        darkModeDesc: 'लाइट और डार्क थीम के बीच स्विच करें',
        language: 'भाषा',
        languageDesc: 'अपनी पसंदीदा भाषा चुनें',
        notifications: 'सूचनाएं',
        notificationsDesc: 'सूचना प्राथमिकताएं प्रबंधित करें',
        account: 'खाता',
        changePassword: 'पासवर्ड बदलें',
        deleteAccount: 'खाता हटाएं',
        exportData: 'डेटा निर्यात करें',
        about: 'के बारे में',
        version: 'संस्करण',
        save: 'परिवर्तन सहेजें'
      },
      common: {
        loading: 'लोड हो रहा है...',
        error: 'त्रुटि',
        success: 'सफल',
        cancel: 'रद्द करें',
        save: 'सहेजें',
        delete: 'हटाएं',
        edit: 'संपादित करें',
        close: 'बंद करें',
        back: 'वापस',
        next: 'अगला',
        search: 'खोजें',
        noResults: 'कोई परिणाम नहीं मिला',
        confirmDelete: 'क्या आप वाकई इसे हटाना चाहते हैं?',
        saved: 'परिवर्तन सफलतापूर्वक सहेजे गए!',
        deleted: 'सफलतापूर्वक हटाया गया!'
      },
      severity: {
        low: 'कम',
        medium: 'मध्यम',
        high: 'उच्च',
        critical: 'गंभीर'
      }
    }
  },
  mr: {
    translation: {
      app: {
        name: 'प्लांटगार्ड AI',
        tagline: 'बुद्धिमान वनस्पती रोग शोध',
        description: 'आमच्या प्रगत AI मॉडेलचा वापर करून रोगांचा त्वरित शोध घेण्यासाठी पानाची प्रतिमा अपलोड करा.'
      },
      nav: {
        home: 'होम',
        dashboard: 'डॅशबोर्ड',
        scan: 'स्कॅन',
        history: 'इतिहास',
        settings: 'सेटिंग्ज',
        login: 'लॉगिन',
        register: 'नोंदणी',
        logout: 'लॉगआउट',
        profile: 'प्रोफाइल'
      },
      auth: {
        loginTitle: 'पुन्हा स्वागत आहे',
        loginSubtitle: 'तुमच्या खात्यात साइन इन करा',
        registerTitle: 'खाते तयार करा',
        registerSubtitle: 'आजच प्लांटगार्ड AI मध्ये सामील व्हा',
        email: 'ईमेल पत्ता',
        password: 'पासवर्ड',
        confirmPassword: 'पासवर्डची पुष्टी करा',
        name: 'पूर्ण नाव',
        loginBtn: 'साइन इन करा',
        registerBtn: 'खाते तयार करा',
        forgotPassword: 'पासवर्ड विसरलात?',
        noAccount: 'खाते नाही?',
        hasAccount: 'आधीच खाते आहे?',
        signUp: 'साइन अप करा',
        signIn: 'साइन इन करा'
      },
      home: {
        heroTitle: 'वनस्पती रोग शोधा',
        heroTitleHighlight: 'AI अचूकतेसह',
        heroSubtitle: 'आमचे प्रगत डीप लर्निंग मॉडेल 97% पेक्षा जास्त अचूकतेसह 38 वेगवेगळे वनस्पती रोग ओळखू शकते.',
        getStarted: 'सुरू करा',
        learnMore: 'अधिक जाणा',
        features: 'वैशिष्ट्ये',
        howItWorks: 'हे कसे कार्य करते',
        upload: 'प्रतिमा अपलोड करा',
        uploadDesc: 'प्रभावित पानाचा फोटो काढा किंवा प्रतिमा अपलोड करा',
        analyze: 'AI विश्लेषण',
        analyzeDesc: 'आमचे CNN मॉडेल सेकंदांत प्रतिमेचे विश्लेषण करते',
        results: 'परिणाम मिळवा',
        resultsDesc: 'सविस्तर रोग माहिती आणि उपचार मिळवा',
        stats: {
          accuracy: '97.2%',
          accuracyLabel: 'शोध अचूकता',
          diseases: '38+',
          diseasesLabel: 'रोग शोधले',
          scans: '1M+',
          scansLabel: 'स्कॅन केले',
          plants: '14',
          plantsLabel: 'वनस्पती प्रजाती'
        },
        supportedPlants: 'समर्थित वनस्पती',
        cta: {
          title: 'तुमच्या वनस्पतींचे संरक्षण करायला तयार?',
          subtitle: 'आमच्या AI-आधारित प्लॅटफॉर्मसह रोग शोधण्यास सुरुवात करा',
          button: 'आता स्कॅन सुरू करा'
        }
      },
      scan: {
        title: 'वनस्पती रोग शोध',
        subtitle: 'त्वरित विश्लेषणासाठी पानाची प्रतिमा अपलोड किंवा कॅप्चर करा',
        upload: 'प्रतिमा अपलोड करा',
        camera: 'कॅमेरा वापरा',
        dragDrop: 'तुमच्या पानाची प्रतिमा येथे ड्रॅग आणि ड्रॉप करा',
        or: 'किंवा',
        browse: 'फाइल्स ब्राउझ करा',
        supported: 'JPG, PNG, WEBP समर्थित (कमाल 10MB)',
        analyze: 'प्रतिमेचे विश्लेषण करा',
        analyzing: 'विश्लेषण होत आहे...',
        clear: 'साफ करा',
        retake: 'पुन्हा घ्या',
        result: {
          title: 'शोध परिणाम',
          disease: 'रोग',
          confidence: 'विश्वास',
          plant: 'वनस्पती',
          severity: 'गंभीरता',
          healthy: 'निरोगी',
          description: 'वर्णन',
          symptoms: 'लक्षणे',
          causes: 'कारणे',
          prevention: 'प्रतिबंध',
          treatment: 'उपचार',
          saveHistory: 'इतिहासात जतन करा',
          newScan: 'नवीन स्कॅन',
          downloadReport: 'अहवाल डाउनलोड करा'
        }
      },
      dashboard: {
        title: 'डॅशबोर्ड',
        subtitle: 'तुमच्या वनस्पती आरोग्य निरीक्षणाचा आढावा',
        totalScans: 'एकूण स्कॅन',
        healthyPlants: 'निरोगी वनस्पती',
        diseasedPlants: 'रोगग्रस्त वनस्पती',
        accuracy: 'सरासरी विश्वास',
        recentScans: 'अलीकडील स्कॅन',
        diseaseDistribution: 'रोग वितरण',
        scanTrend: 'स्कॅन ट्रेंड',
        topDiseases: 'सर्वात सामान्य रोग',
        healthyVsDiseased: 'निरोगी विरुद्ध रोगग्रस्त',
        monthlyScans: 'मासिक स्कॅन',
        noData: 'अद्याप कोणताही डेटा उपलब्ध नाही. वनस्पती स्कॅन करायला सुरुवात करा!'
      },
      history: {
        title: 'स्कॅन इतिहास',
        subtitle: 'तुमचे सर्व मागील वनस्पती रोग शोध पहा',
        search: 'इतिहास शोधा...',
        filterAll: 'सर्व',
        filterHealthy: 'निरोगी',
        filterDiseased: 'रोगग्रस्त',
        noHistory: 'स्कॅन इतिहास सापडला नाही',
        startScanning: 'तुमचा इतिहास पाहण्यासाठी स्कॅन करायला सुरुवात करा',
        delete: 'हटवा',
        viewDetails: 'तपशील पहा',
        date: 'तारीख',
        plant: 'वनस्पती',
        disease: 'रोग',
        confidence: 'विश्वास'
      },
      settings: {
        title: 'सेटिंग्ज',
        subtitle: 'तुमचा अनुभव सानुकूलित करा',
        appearance: 'दिसावट',
        darkMode: 'डार्क मोड',
        darkModeDesc: 'लाइट आणि डार्क थीम दरम्यान स्विच करा',
        language: 'भाषा',
        languageDesc: 'तुमची पसंतीची भाषा निवडा',
        notifications: 'सूचना',
        notificationsDesc: 'सूचना प्राधान्ये व्यवस्थापित करा',
        account: 'खाते',
        changePassword: 'पासवर्ड बदला',
        deleteAccount: 'खाते हटवा',
        exportData: 'डेटा निर्यात करा',
        about: 'बद्दल',
        version: 'आवृत्ती',
        save: 'बदल जतन करा'
      },
      common: {
        loading: 'लोड होत आहे...',
        error: 'त्रुटी',
        success: 'यशस्वी',
        cancel: 'रद्द करा',
        save: 'जतन करा',
        delete: 'हटवा',
        edit: 'संपादित करा',
        close: 'बंद करा',
        back: 'मागे',
        next: 'पुढे',
        search: 'शोधा',
        noResults: 'कोणतेही परिणाम सापडले नाहीत',
        confirmDelete: 'तुम्हाला खात्रीने हे हटवायचे आहे?',
        saved: 'बदल यशस्वीरित्या जतन केले!',
        deleted: 'यशस्वीरित्या हटवले!'
      },
      severity: {
        low: 'कमी',
        medium: 'मध्यम',
        high: 'उच्च',
        critical: 'गंभीर'
      }
    }
  }
};

i18n
  .use(initReactI18next)
  .init({
    resources,
    lng: localStorage.getItem('language') || 'en',
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false
    }
  });

export default i18n;
