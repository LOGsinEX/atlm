export default function IndicatorsPanel({ signal }) {
  if (!signal || !signal.indicators) {
    return (
      <div className="card">
        <h3 className="text-sm font-bold text-gray-400 mb-2">📊 Indikator Teknikal</h3>
        <p className="text-gray-600 text-sm">Memuat indikator...</p>
      </div>
    );
  }

  const ind = signal.indicators;

  const getColor = (value, low, high) => {
    if (value <= low) return '#00ff88';
    if (value >= high) return '#ff3355';
    return '#ffd700';
  };

  const indicators = [
    { 
      name: 'RSI', value: ind.rsi, 
      color: getColor(ind.rsi, 30, 70),
      desc: ind.rsi < 30 ? 'Oversold' : ind.rsi > 70 ? 'Overbought' : 'Netral',
      bar: ind.rsi
    },
    { 
      name: 'ADX', value: ind.adx,
      color: ind.adx > 25 ? '#00ff88' : '#ffd700',
      desc: ind.adx > 40 ? 'Tren Sangat Kuat' : ind.adx > 25 ? 'Tren Kuat' : 'Tren Lemah',
      bar: ind.adx
    },
    {
      name: 'Stoch K', value: ind.stoch_k,
      color: getColor(ind.stoch_k, 20, 80),
      desc: ind.stoch_k < 20 ? 'Oversold' : ind.stoch_k > 80 ? 'Overbought' : 'Netral',
      bar: ind.stoch_k
    },
    {
      name: 'Stoch D', value: ind.stoch_d,
      color: getColor(ind.stoch_d, 20, 80),
      desc: ind.stoch_d < 20 ? 'Oversold' : ind.stoch_d > 80 ? 'Overbought' : 'Netral',
      bar: ind.stoch_d
    },
  ];

  const textIndicators = [
    { name: 'MACD', value: ind.macd, color: ind.macd > 0 ? '#00ff88' : '#ff3355' },
    { name: 'MACD Hist', value: ind.macd_hist, color: ind.macd_hist > 0 ? '#00ff88' : '#ff3355' },
    { name: 'ATR', value: ind.atr, color: '#ffd700' },
    { name: 'BB Width', value: ind.bb_width, color: '#ffd700' },
    { name: 'EMA50', value: ind.ema50, color: '#00ff88' },
    { name: 'SMA200', value: ind.sma200, color: '#ffd700' },
    { name: 'Volatilitas', value: `${ind.vol_expansion}x`, color: ind.vol_expansion > 2 ? '#ff3355' : '#00ff88' },
  ];

  return (
    <div className="card">
      <h3 className="text-sm font-bold text-gray-400 mb-3">📊 Indikator Teknikal</h3>
      
      {/* Bar Indicators */}
      <div className="space-y-3 mb-4">
        {indicators.map((ind, i) => (
          <div key={i}>
            <div className="flex justify-between text-xs mb-1">
              <span className="text-gray-500">{ind.name}</span>
              <span className="font-mono" style={{ color: ind.color }}>
                {typeof ind.value === 'number' ? ind.value.toFixed(1) : ind.value} 
                <span className="text-gray-600 ml-1">({ind.desc})</span>
              </span>
            </div>
            <div className="h-2 bg-[#1a1a25] rounded-full overflow-hidden">
              <div 
                className="h-full rounded-full transition-all duration-1000"
                style={{ 
                  width: `${Math.min(Math.max(ind.bar || 0, 0), 100)}%`,
                  background: ind.color 
                }}
              />
            </div>
          </div>
        ))}
      </div>

      {/* Text Indicators */}
      <div className="grid grid-cols-2 gap-2">
        {textIndicators.map((ind, i) => (
          <div key={i} className="bg-[#0a0a0f] rounded-lg p-2">
            <div className="text-[10px] text-gray-600 uppercase">{ind.name}</div>
            <div className="font-mono text-xs font-bold" style={{ color: ind.color }}>
              {ind.value}
            </div>
          </div>
        ))}
      </div>

      {/* Golden/Death Cross */}
      <div className="mt-3 pt-2 border-t border-[#1e1e2e] flex gap-2">
        {signal.golden_cross && (
          <span className="indicator-badge bg-[#00ff88]/10 text-[#00ff88]">
            ✨ Golden Cross
          </span>
        )}
        {signal.death_cross && (
          <span className="indicator-badge bg-[#ff3355]/10 text-[#ff3355]">
            💀 Death Cross
          </span>
        )}
        {!signal.golden_cross && !signal.death_cross && (
          <span className="indicator-badge bg-[#ffd700]/10 text-[#ffd700]">
            ↔️ Netral
          </span>
        )}
      </div>

      {/* Pivot */}
      {signal.details && signal.details.pivot > 0 && (
        <div className="mt-2 pt-2 border-t border-[#1e1e2e]">
          <div className="text-xs text-gray-500 mb-1">Pivot Points</div>
          <div className="grid grid-cols-3 gap-2 text-xs">
            <div className="text-center">
              <div className="text-[#ff3355]">R1</div>
              <div className="font-mono text-gray-400">{signal.details.r1}</div>
            </div>
            <div className="text-center">
              <div className="text-[#ffd700]">Pivot</div>
              <div className="font-mono text-white">{signal.details.pivot}</div>
            </div>
            <div className="text-center">
              <div className="text-[#00ff88]">S1</div>
              <div className="font-mono text-gray-400">{signal.details.s1}</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
