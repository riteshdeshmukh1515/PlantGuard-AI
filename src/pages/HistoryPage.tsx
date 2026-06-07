import React, { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useScan } from '../contexts/ScanContext';
import { Link } from 'react-router-dom';

const HistoryPage: React.FC = () => {
  const { t } = useTranslation();
  const { scans, deleteScan } = useScan();
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState<'all' | 'healthy' | 'diseased'>('all');
  const [selectedScan, setSelectedScan] = useState<string | null>(null);

  const filteredScans = scans.filter(scan => {
    const matchesSearch = scan.disease.toLowerCase().includes(search.toLowerCase()) ||
                          scan.plant.toLowerCase().includes(search.toLowerCase());
    const matchesFilter = filter === 'all' ||
                          (filter === 'healthy' && scan.isHealthy) ||
                          (filter === 'diseased' && !scan.isHealthy);
    return matchesSearch && matchesFilter;
  });

  const severityColors: Record<string, string> = {
    none: 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400',
    low: 'bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400',
    medium: 'bg-orange-100 text-orange-700 dark:bg-orange-900/30 dark:text-orange-400',
    high: 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400',
    critical: 'bg-red-200 text-red-800 dark:bg-red-900/40 dark:text-red-300'
  };

  const activeScan = scans.find(s => s.id === selectedScan);

  if (scans.length === 0) {
    return (
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900 py-12 px-4">
        <div className="max-w-7xl mx-auto">
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
              {t('history.title')}
            </h1>
            <p className="text-gray-500 dark:text-gray-400 mt-1">
              {t('history.subtitle')}
            </p>
          </div>
          <div className="bg-white dark:bg-gray-800 rounded-2xl p-12 text-center border border-gray-200 dark:border-gray-700">
            <div className="text-6xl mb-4">📋</div>
            <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
              {t('history.noHistory')}
            </h3>
            <p className="text-gray-500 dark:text-gray-400 mb-6">
              {t('history.startScanning')}
            </p>
            <Link
              to="/scan"
              className="inline-flex items-center gap-2 px-6 py-3 bg-primary-600 text-white rounded-xl font-medium hover:bg-primary-700 transition-colors shadow-lg shadow-primary-500/25"
            >
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 13a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              Start Scanning
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 px-4">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
              {t('history.title')}
            </h1>
            <p className="text-gray-500 dark:text-gray-400 mt-1">
              {t('history.subtitle')} ({scans.length} scans)
            </p>
          </div>
          <Link
            to="/scan"
            className="inline-flex items-center gap-2 px-5 py-2.5 bg-primary-600 text-white rounded-xl font-medium hover:bg-primary-700 transition-colors shadow-lg shadow-primary-500/25"
          >
            <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
            </svg>
            New Scan
          </Link>
        </div>

        {/* Search and Filter */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl p-4 border border-gray-100 dark:border-gray-700 mb-6">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1 relative">
              <svg className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder={t('history.search')}
                className="w-full pl-10 pr-4 py-2.5 bg-gray-50 dark:bg-gray-700 border border-gray-200 dark:border-gray-600 rounded-xl text-gray-900 dark:text-white placeholder-gray-400 focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
            <div className="flex gap-2">
              {(['all', 'healthy', 'diseased'] as const).map((f) => (
                <button
                  key={f}
                  onClick={() => setFilter(f)}
                  className={`px-4 py-2.5 rounded-xl text-sm font-medium transition-colors ${
                    filter === f
                      ? 'bg-primary-100 dark:bg-primary-900/30 text-primary-700 dark:text-primary-400'
                      : 'bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-400 hover:bg-gray-200 dark:hover:bg-gray-600'
                  }`}
                >
                  {t(`history.filter${f.charAt(0).toUpperCase() + f.slice(1)}`)}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* History Grid */}
        <div className="grid lg:grid-cols-3 gap-6">
          {/* Scan List */}
          <div className="lg:col-span-2 space-y-4">
            {filteredScans.length === 0 ? (
              <div className="bg-white dark:bg-gray-800 rounded-2xl p-8 text-center border border-gray-100 dark:border-gray-700">
                <p className="text-gray-500 dark:text-gray-400">{t('common.noResults')}</p>
              </div>
            ) : (
              filteredScans.map((scan) => (
                <div
                  key={scan.id}
                  onClick={() => setSelectedScan(scan.id)}
                  className={`bg-white dark:bg-gray-800 rounded-2xl p-4 border cursor-pointer transition-all duration-200 ${
                    selectedScan === scan.id
                      ? 'border-primary-500 dark:border-primary-400 shadow-lg shadow-primary-500/10'
                      : 'border-gray-100 dark:border-gray-700 hover:border-gray-300 dark:hover:border-gray-600'
                  }`}
                >
                  <div className="flex items-start gap-4">
                    <div className="w-16 h-16 bg-gray-100 dark:bg-gray-700 rounded-xl flex items-center justify-center text-2xl flex-shrink-0">
                      {scan.imageUrl ? (
                        <img src={scan.imageUrl} alt={scan.plant} className="w-full h-full object-cover rounded-xl" />
                      ) : (
                        '🌱'
                      )}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-start justify-between gap-2">
                        <div>
                          <h3 className={`font-semibold ${scan.isHealthy ? 'text-green-600 dark:text-green-400' : 'text-gray-900 dark:text-white'}`}>
                            {scan.disease}
                          </h3>
                          <p className="text-sm text-gray-500 dark:text-gray-400">
                            {scan.plant}
                          </p>
                        </div>
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            deleteScan(scan.id);
                          }}
                          className="p-2 text-gray-400 hover:text-red-500 dark:hover:text-red-400 transition-colors"
                        >
                          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                          </svg>
                        </button>
                      </div>
                      <div className="flex items-center gap-3 mt-2">
                        <span className={`inline-flex px-2 py-0.5 rounded-full text-xs font-medium ${severityColors[scan.severity]}`}>
                          {scan.isHealthy ? 'Healthy' : scan.severity}
                        </span>
                        <span className="text-xs text-gray-400 dark:text-gray-500">
                          {scan.confidence}% confidence
                        </span>
                        <span className="text-xs text-gray-400 dark:text-gray-500">
                          {new Date(scan.createdAt).toLocaleDateString()}
                        </span>
                      </div>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>

          {/* Detail Panel */}
          <div className="lg:col-span-1">
            {activeScan ? (
              <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 overflow-hidden sticky top-24 animate-fade-in">
                <div className={`p-6 ${
                  activeScan.isHealthy 
                    ? 'bg-gradient-to-br from-green-500 to-green-600' 
                    : 'bg-gradient-to-br from-red-500 to-orange-500'
                }`}>
                  <div className="text-center text-white">
                    <div className="text-5xl mb-3">
                      {activeScan.isHealthy ? '✅' : '⚠️'}
                    </div>
                    <h3 className="text-xl font-bold">{activeScan.disease}</h3>
                    <p className="text-sm opacity-90">{activeScan.plant}</p>
                    <div className="mt-4 inline-flex items-center gap-2 px-4 py-2 bg-white/20 rounded-full">
                      <span className="text-2xl font-bold">{activeScan.confidence}%</span>
                      <span className="text-sm">confidence</span>
                    </div>
                  </div>
                </div>

                <div className="p-6 space-y-4 max-h-96 overflow-y-auto">
                  <div>
                    <h4 className="text-sm font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-2">
                      {t('scan.result.description')}
                    </h4>
                    <p className="text-sm text-gray-600 dark:text-gray-300">
                      {activeScan.description}
                    </p>
                  </div>

                  {activeScan.symptoms.length > 0 && (
                    <div>
                      <h4 className="text-sm font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-2">
                        {t('scan.result.symptoms')}
                      </h4>
                      <ul className="space-y-1">
                        {activeScan.symptoms.map((s, i) => (
                          <li key={i} className="text-sm text-gray-600 dark:text-gray-300 flex items-start gap-2">
                            <span className="w-1.5 h-1.5 bg-orange-400 rounded-full mt-1.5 flex-shrink-0" />
                            {s}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {activeScan.treatment.length > 0 && (
                    <div>
                      <h4 className="text-sm font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-2">
                        {t('scan.result.treatment')}
                      </h4>
                      <ul className="space-y-1">
                        {activeScan.treatment.map((t, i) => (
                          <li key={i} className="text-sm text-gray-600 dark:text-gray-300 flex items-start gap-2">
                            <span className="w-1.5 h-1.5 bg-green-400 rounded-full mt-1.5 flex-shrink-0" />
                            {t}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </div>
            ) : (
              <div className="bg-white dark:bg-gray-800 rounded-2xl p-8 border border-gray-100 dark:border-gray-700 text-center sticky top-24">
                <div className="text-4xl mb-4">👆</div>
                <h3 className="text-lg font-semibold text-gray-700 dark:text-gray-300 mb-2">
                  Select a scan
                </h3>
                <p className="text-sm text-gray-500 dark:text-gray-400">
                  Click on any scan from the list to view detailed information
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default HistoryPage;
