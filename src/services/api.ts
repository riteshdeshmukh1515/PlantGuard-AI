import axios from 'axios';
import { ScanResult } from '../types';
import { diseases } from '../data/diseases';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('plantguard_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Simulated disease prediction for demo
const simulatePrediction = async (imageFile: File): Promise<ScanResult> => {
  // Simulate processing time
  await new Promise(resolve => setTimeout(resolve, 2000 + Math.random() * 1000));

  const diseaseKeys = Object.keys(diseases);
  const randomKey = diseaseKeys[Math.floor(Math.random() * diseaseKeys.length)];
  const disease = diseases[randomKey];

  const confidence = disease.isHealthy 
    ? 95 + Math.random() * 5 
    : 75 + Math.random() * 25;

  return {
    id: Date.now().toString(),
    userId: 'current',
    imageUrl: URL.createObjectURL(imageFile),
    disease: disease.name,
    diseaseKey: disease.id,
    confidence: Math.round(confidence * 10) / 10,
    plant: disease.plant,
    plantScientific: disease.plantScientific,
    severity: disease.severity,
    isHealthy: disease.isHealthy,
    description: disease.description,
    symptoms: disease.symptoms,
    causes: disease.causes,
    prevention: disease.prevention,
    treatment: disease.treatment,
    createdAt: new Date().toISOString()
  };
};

export const predictDisease = async (imageFile: File): Promise<ScanResult> => {
  try {
    // Try real API first
    const formData = new FormData();
    formData.append('file', imageFile);
    
    const response = await api.post('/predict', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    
    return response.data;
  } catch (error) {
    // Fallback to simulation for demo
    console.log('Using demo prediction mode');
    return simulatePrediction(imageFile);
  }
};

export const getHistory = async () => {
  try {
    const response = await api.get('/history');
    return response.data;
  } catch (error) {
    return [];
  }
};

export const saveScanResult = async (scan: ScanResult) => {
  try {
    const response = await api.post('/history', scan);
    return response.data;
  } catch (error) {
    return scan;
  }
};

export const deleteScanResult = async (id: string) => {
  try {
    await api.delete(`/history/${id}`);
  } catch (error) {
    console.log('Delete from local storage');
  }
};

export default api;
