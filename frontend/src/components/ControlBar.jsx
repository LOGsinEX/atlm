export default function ControlBar({ trading }) {
  const {
    activeTimeframe, setActiveTimeframe,
    activeStyle, setActiveStyle,
    autoRefresh, setAutoRefresh,
    refreshInterval, setRefreshInterval,
    refreshData, loading
  } = trading;

  const timeframes = [
    { id: '1min', label: '1M' },
    { id: '5min', label: '5M' },
    { id: '15min', label: '15M' },
    { id: '30min', label: '30M' },
    { id: '1h', label: '1J' },
    { id: '4h', label: '4J' },
    { id: '1day', label: '1H' },
  ];

  const styles = [
    { id: 'scalping', label: 'Scalping', icon: '⚡' },
    { id: 'intraday', label: 'Intraday', icon: '📊' },
    { id: 'swing', label: 'Swing', icon: '🌊' },
  ];

  const intervals = [
    { value: 10, label: '10 dtk' },
    { value: 30, label: '30 dtk' },
    { value: 60, label: '1 mnt' },
    { value: 300, label: '5 mnt' },
    { value: 900, label: '15 mnt' },
    { value: 3600, label: '1 jam' },
  ];

  return (
    <div className="card mb-4">
      <div className="flex flex-wrap items-center gap-4">
        {/* Timeframe */}
        <div>
          <label className="text-xs text-gray-500 block mb-1">Timeframe</label>
          <div className="flex gap-1">
            {timeframes.map(tf => (
              <button
                key={tf.id}
                onClick={() => setActiveTimeframe(tf.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all
                  ${activeTimeframe === tf.id
                    ? 'bg-[#00ff88]/20 text-[#00ff88] border border-[#00ff88]/30'
                    : 'bg-[#0a0a0f] text-gray-500 border border-[#1e1e2e] hover:text-gray-300'}`}
              >
                {tf.label}
              </button>
            ))}
          </div>
        </div>

        {/* Style */}
        <div>
          <label className="text-xs text-gray-500 block mb-1">Gaya Trading</label>
          <div className="flex gap-1">
            {styles.map(s => (
              <button
                key={s.id}
                onClick={() => setActiveStyle(s.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all
                  ${activeStyle === s.id
                    ? 'bg-[#ffd700]/20 text-[#ffd700] border border-[#ffd700]/30'
                    : 'bg-[#0a0a0f] text-gray-500 border border-[#1e1e2e] hover:text-gray-300'}`}
              >
                {s.icon} {s.label}
              </button>
            ))}
          </div>
        </div>

        {/* Auto Refresh */}
        <div>
          <label className="text-xs text-gray-500 block mb-1">Auto Refresh</label>
          <div className="flex items-center gap-2">
            <button
              onClick={() => setAutoRefresh(!autoRefresh)}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all
                ${autoRefresh
                  ? 'bg-[#00ff88]/20 text-[#00ff88] border border-[#00ff88]/30'
                  : 'bg-[#0a0a0f] text-gray-500 border border-[#1e1e2e]'}`}
            >
              {autoRefresh ? '🟢 AKTIF' : '⏸️ NONAKTIF'}
            </button>
            {autoRefresh && (
              <select
                value={refreshInterval}
                onChange={e => setRefreshInterval(Number(e.target.value))}
                className="bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-2 py-1.5 text-xs text-gray-400"
              >
                {intervals.map(i => (
                  <option key={i.value} value={i.value}>{i.label}</option>
                ))}
              </select>
            )}
          </div>
        </div>

        {/* Manual Refresh */}
        <div className="ml-auto">
          <label className="text-xs text-gray-500 block mb-1">&nbsp;</label>
          <button
            onClick={refreshData}
            disabled={loading}
            className="btn-primary text-xs disabled:opacity-50"
          >
            {loading ? '⏳ Memuat...' : '🔄 Refresh Sekarang'}
          </button>
        </div>
      </div>
    </div>
  );
}
