export interface User {
  id: string;
  name: string;
  email: string;
  avatar?: string;
  createdAt: string;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterCredentials {
  name: string;
  email: string;
  password: string;
}

export interface ScanResult {
  id: string;
  userId: string;
  imageUrl: string;
  disease: string;
  diseaseKey: string;
  confidence: number;
  plant: string;
  plantScientific: string;
  severity: 'low' | 'medium' | 'high' | 'critical' | 'none';
  isHealthy: boolean;
  description: string;
  symptoms: string[];
  causes: string[];
  prevention: string[];
  treatment: string[];
  createdAt: string;
}

export interface ScanHistory extends ScanResult {
  thumbnail?: string;
}

export interface DashboardStats {
  totalScans: number;
  healthyPlants: number;
  diseasedPlants: number;
  averageConfidence: number;
  diseaseDistribution: { name: string; value: number; color: string }[];
  monthlyScans: { month: string; scans: number; healthy: number; diseased: number }[];
  topDiseases: { name: string; count: number; percentage: number }[];
}

export interface DiseaseInfo {
  id: string;
  name: string;
  nameEs: string;
  plant: string;
  plantScientific: string;
  isHealthy: boolean;
  severity: 'low' | 'medium' | 'high' | 'critical' | 'none';
  description: string;
  symptoms: string[];
  causes: string[];
  prevention: string[];
  treatment: string[];
}

export type Language = 'en' | 'hi' | 'mr';

export type Theme = 'light' | 'dark';
