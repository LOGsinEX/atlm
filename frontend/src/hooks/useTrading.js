import { useState, useEffect, useCallback, useRef } from 'react';
import { fetchAllSignals, fetchChart, fetchSettings, fetchAiAnalysis, fetchInfo } from '../utils/api';

export function useTrading() {
  const [signals, setSignals] = useState({});
  const [chartData, setChartData] = useState([]);
  const [settings, setSettings] = useState(null);
  const [aiAnalysis, setAiAnalysis] = useState(null);
  const [systemInfo, setSystemInfo] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [lastUpdate, setLastUpdate] = useState(null);
  
  const [activeSymbol, setActiveSymbol] = useState('XAUUSD');
  const [activeTimeframe, setActiveTimeframe] = useState('1h');
  const [activeStyle, setActiveStyle] = useState('intraday');
  const [autoRefresh, setAutoRefresh] = useState(false);
  const [refreshInterval, setRefreshInterval] = useState(30);
  
  const intervalRef = useRef(null);
  const mountedRef = useRef(true);

  const refreshData = useCallback(async () => {
    if (!mountedRef.current) return;
    setLoading(true);
    setError(null);
    try {
      const [sigs, chart] = await Promise.all([
        fetchAllSignals(activeTimeframe, activeStyle),
        fetchChart(activeSymbol, activeTimeframe, 200)
      ]);
      if (mountedRef.current) {
        setSignals(sigs);
        setChartData(chart);
        setLastUpdate(new Date());
      }
    } catch (e) {
      if (mountedRef.current) setError('Gagal mengambil data: ' + e.message);
    } finally {
      if (mountedRef.current) setLoading(false);
    }
  }, [activeSymbol, activeTimeframe, activeStyle]);

  const loadSettings = useCallback(async () => {
    try {
      const s = await fetchSettings();
      if (mountedRef.current) setSettings(s);
    } catch {}
  }, []);

  const loadInfo = useCallback(async () => {
    try {
      const info = await fetchInfo();
      if (mountedRef.current) setSystemInfo(info);
    } catch {}
  }, []);

  const requestAiAnalysis = useCallback(async () => {
    setAiAnalysis(null);
    try {
      const result = await fetchAiAnalysis(activeSymbol, activeTimeframe, activeStyle);
      if (mountedRef.current) setAiAnalysis(result);
    } catch (e) {
      if (mountedRef.current) setAiAnalysis({ error: e.message });
    }
  }, [activeSymbol, activeTimeframe, activeStyle]);

  // Initial load
  useEffect(() => {
    mountedRef.current = true;
    refreshData();
    loadSettings();
    loadInfo();
    return () => { mountedRef.current = false; };
  }, []);

  // Refresh when params change
  useEffect(() => {
    refreshData();
  }, [activeSymbol, activeTimeframe, activeStyle]);

  // Auto refresh
  useEffect(() => {
    if (intervalRef.current) clearInterval(intervalRef.current);
    if (autoRefresh && refreshInterval > 0) {
      intervalRef.current = setInterval(refreshData, refreshInterval * 1000);
    }
    return () => { if (intervalRef.current) clearInterval(intervalRef.current); };
  }, [autoRefresh, refreshInterval, refreshData]);

  return {
    signals, chartData, settings, aiAnalysis, systemInfo,
    loading, error, lastUpdate,
    activeSymbol, setActiveSymbol,
    activeTimeframe, setActiveTimeframe,
    activeStyle, setActiveStyle,
    autoRefresh, setAutoRefresh,
    refreshInterval, setRefreshInterval,
    refreshData, loadSettings, requestAiAnalysis,
  };
}
