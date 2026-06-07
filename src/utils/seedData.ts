import { ScanResult } from '../types';
import { diseases } from '../data/diseases';

// Seed demo scan history for testing
export const seedDemoData = (userId: string): ScanResult[] => {
  const diseaseKeys = Object.keys(diseases);
  const demoScans: ScanResult[] = [];
  
  // Create 15 demo scans over the past 6 months
  for (let i = 0; i < 15; i++) {
    const randomKey = diseaseKeys[Math.floor(Math.random() * diseaseKeys.length)];
    const disease = diseases[randomKey];
    const daysAgo = Math.floor(Math.random() * 180);
    const date = new Date();
    date.setDate(date.getDate() - daysAgo);
    
    const confidence = disease.isHealthy 
      ? 95 + Math.random() * 5 
      : 75 + Math.random() * 25;
    
    demoScans.push({
      id: `demo_${Date.now()}_${i}`,
      userId,
      imageUrl: '',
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
      createdAt: date.toISOString()
    });
  }
  
  // Sort by date (newest first)
  demoScans.sort((a, b) => new Date(b.createdAt).getTime() - new Date(a.createdAt).getTime());
  
  return demoScans;
};

// Seed data to localStorage
export const seedToStorage = (userId: string) => {
  const key = `plantguard_scans_${userId}`;
  const existing = localStorage.getItem(key);
  
  if (!existing) {
    const demoData = seedDemoData(userId);
    localStorage.setItem(key, JSON.stringify(demoData));
    console.log(`Seeded ${demoData.length} demo scans`);
    return demoData;
  }
  
  return JSON.parse(existing);
};
