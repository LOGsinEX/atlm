import { useState } from 'react';
import { useTrading } from './hooks/useTrading';
import Header from './components/Header';
import SymbolBar from './components/SymbolBar';
import SignalCard from './components/SignalCard';
import ChartPanel from './components/ChartPanel';
import IndicatorsPanel from './components/IndicatorsPanel';
import ReasoningPanel from './components/ReasoningPanel';
import AiPanel from './components/AiPanel';
import SettingsPanel from './components/SettingsPanel';
import MemoryPanel from './components/MemoryPanel';
import ControlBar from './components/ControlBar';

export default function App() {
  const trading = useTrading();
  const [activeTab, setActiveTab] = useState('dashboard');
  const currentSignal = trading.signals[trading.activeSymbol] || null;

  const tabs = [
    { id: 'dashboard', label: 'Dashboard', icon: '📊' },
    { id: 'chart', label: 'Grafik', icon: '📈' },
    { id: 'ai', label: 'AI DeepSeek', icon: '🤖' },
    { id: 'memory', label: 'Memori Trading', icon: '🧠' },
    { id: 'settings', label: 'Pengaturan', icon: '⚙️' },
  ];

  return (
    <div className="min-h-screen bg-[#0a0a0f]">
      <Header lastUpdate={trading.lastUpdate} loading={trading.loading} />
      
      {/* Tabs */}
      <div className="border-b border-[#1e1e2e] px-4">
        <div className="max-w-[1600px] mx-auto flex gap-1 overflow-x-auto py-1">
          {tabs.map(t => (
            <button
              key={t.id}
              onClick={() => setActiveTab(t.id)}
              className={`px-4 py-2 rounded-t-lg text-sm font-medium transition-all whitespace-nowrap
                ${activeTab === t.id 
                  ? 'bg-[#111118] text-[#00ff88] border border-b-0 border-[#00ff88]/30' 
                  : 'text-gray-500 hover:text-gray-300 border border-transparent'}`}
            >
              {t.icon} {t.label}
            </button>
          ))}
        </div>
      </div>

      <div className="max-w-[1600px] mx-auto p-4">
        {/* Control Bar */}
        <ControlBar trading={trading} />
        
        {/* Symbol Quick Bar */}
        <SymbolBar trading={trading} />

        {activeTab === 'dashboard' && (
          <div className="animate-fade">
            {/* Signal Cards Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4 mb-6">
              {['XAUUSD', 'XAGUSD', 'BTCUSD', 'ETHUSD'].map(sym => (
                <SignalCard 
                  key={sym} 
                  signal={trading.signals[sym]} 
                  symbol={sym}
                  isActive={sym === trading.activeSymbol}
                  onClick={() => trading.setActiveSymbol(sym)}
                />
              ))}
            </div>

            {/* Main Content */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
              {/* Chart */}
              <div className="lg:col-span-2">
                <ChartPanel 
                  data={trading.chartData} 
                  symbol={trading.activeSymbol}
                  timeframe={trading.activeTimeframe}
                />
              </div>
              {/* Signal Detail & Reasoning */}
              <div className="space-y-4">
                <ReasoningPanel signal={currentSignal} />
                <IndicatorsPanel signal={currentSignal} />
              </div>
            </div>
          </div>
        )}

        {activeTab === 'chart' && (
          <div className="animate-fade">
            <ChartPanel 
              data={trading.chartData} 
              symbol={trading.activeSymbol}
              timeframe={trading.activeTimeframe}
              fullscreen
            />
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4">
              <ReasoningPanel signal={currentSignal} />
              <IndicatorsPanel signal={currentSignal} />
            </div>
          </div>
        )}

        {activeTab === 'ai' && (
          <div className="animate-fade">
            <AiPanel 
              trading={trading} 
              signal={currentSignal}
            />
          </div>
        )}

        {activeTab === 'memory' && (
          <div className="animate-fade">
            <MemoryPanel />
          </div>
        )}

        {activeTab === 'settings' && (
          <div className="animate-fade">
            <SettingsPanel trading={trading} />
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="border-t border-[#1e1e2e] mt-8 py-4 text-center text-xs text-gray-600">
        LOOPEXDUM ATLM - Advanced Trading Logic Machine | Dibuat dengan React + Python Flask
      </footer>
    </div>
  );
}
