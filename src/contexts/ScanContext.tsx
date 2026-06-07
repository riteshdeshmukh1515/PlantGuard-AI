import React, { createContext, useContext, useState, useEffect, ReactNode, useCallback } from 'react';
import { ScanResult, DashboardStats } from '../types';
import { useAuth } from './AuthContext';

interface ScanContextType {
  scans: ScanResult[];
  addScan: (scan: ScanResult) => void;
  deleteScan: (id: string) => void;
  getDashboardStats: () => DashboardStats;
  loading: boolean;
}

const ScanContext = createContext<ScanContextType | undefined>(undefined);

const getStorageKey = (userId: string) => `plantguard_scans_${userId}`;

export const ScanProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [scans, setScans] = useState<ScanResult[]>([]);
  const [loading] = useState(false);
  const { user } = useAuth();

  useEffect(() => {
    if (user) {
      const stored = localStorage.getItem(getStorageKey(user.id));
      if (stored) {
        setScans(JSON.parse(stored));
      }
    } else {
      setScans([]);
    }
  }, [user]);

  const saveScans = useCallback((newScans: ScanResult[]) => {
    if (user) {
      localStorage.setItem(getStorageKey(user.id), JSON.stringify(newScans));
    }
  }, [user]);

  const addScan = useCallback((scan: ScanResult) => {
    const newScans = [scan, ...scans];
    setScans(newScans);
    saveScans(newScans);
  }, [scans, saveScans]);

  const deleteScan = useCallback((id: string) => {
    const newScans = scans.filter(s => s.id !== id);
    setScans(newScans);
    saveScans(newScans);
  }, [scans, saveScans]);

  const getDashboardStats = useCallback((): DashboardStats => {
    const totalScans = scans.length;
    const healthyPlants = scans.filter(s => s.isHealthy).length;
    const diseasedPlants = totalScans - healthyPlants;
    const averageConfidence = totalScans > 0 
      ? scans.reduce((acc, s) => acc + s.confidence, 0) / totalScans 
      : 0;

    // Disease distribution
    const diseaseMap = new Map<string, number>();
    scans.forEach(scan => {
      if (!scan.isHealthy) {
        diseaseMap.set(scan.disease, (diseaseMap.get(scan.disease) || 0) + 1);
      }
    });

    const colors = ['#ef4444', '#f97316', '#eab308', '#84cc16', '#22c55e', '#14b8a6', '#06b6d4', '#3b82f6', '#8b5cf6', '#ec4899'];
    const diseaseDistribution = Array.from(diseaseMap.entries())
      .map(([name, value], index) => ({
        name,
        value,
        color: colors[index % colors.length]
      }))
      .sort((a, b) => b.value - a.value);

    // Monthly scans (last 6 months)
    const monthNames = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    const monthlyScans = Array.from({ length: 6 }, (_, i) => {
      const date = new Date();
      date.setMonth(date.getMonth() - (5 - i));
      const monthName = monthNames[date.getMonth()];
      const monthScans = scans.filter(s => {
        const scanDate = new Date(s.createdAt);
        return scanDate.getMonth() === date.getMonth() && scanDate.getFullYear() === date.getFullYear();
      });
      return {
        month: monthName,
        scans: monthScans.length,
        healthy: monthScans.filter(s => s.isHealthy).length,
        diseased: monthScans.filter(s => !s.isHealthy).length
      };
    });

    // Top diseases
    const topDiseases = diseaseDistribution.slice(0, 5).map(d => ({
      name: d.name,
      count: d.value,
      percentage: totalScans > 0 ? Math.round((d.value / totalScans) * 100) : 0
    }));

    return {
      totalScans,
      healthyPlants,
      diseasedPlants,
      averageConfidence,
      diseaseDistribution,
      monthlyScans,
      topDiseases
    };
  }, [scans]);

  return (
    <ScanContext.Provider value={{ scans, addScan, deleteScan, getDashboardStats, loading }}>
      {children}
    </ScanContext.Provider>
  );
};

export const useScan = () => {
  const context = useContext(ScanContext);
  if (!context) throw new Error('useScan must be used within ScanProvider');
  return context;
};
