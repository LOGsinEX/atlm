export default function SignalCard({ signal, symbol, isActive, onClick }) {
  if (!signal) {
    return (
      <div onClick={onClick} className="card cursor-pointer opacity-50">
        <div className="text-center py-4">
          <div className="text-sm text-gray-500">Memuat {symbol}...</div>
        </div>
      </div>
    );
  }

  const action = signal.action || 'HOLD';
  const confidence = signal.confidence || 0;
  const price = signal.price || signal.entry || 0;

  const actionConfig = {
    BUY: { bg: 'signal-buy', color: '#00ff88', text: 'BELI', glow: 'glow-green' },
    SELL: { bg: 'signal-sell', color: '#ff3355', text: 'JUAL', glow: 'glow-red' },
    HOLD: { bg: 'signal-hold', color: '#ffd700', text: 'TUNGGU', glow: 'glow-gold' },
  };

  const cfg = actionConfig[action] || actionConfig.HOLD;

  return (
    <div 
      onClick={onClick}
      className={`card cursor-pointer ${cfg.bg} ${isActive ? 'ring-2 ring-[#00ff88]/40' : ''} animate-slide`}
    >
      <div className="flex items-center justify-between mb-3">
        <div>
          <div className="text-xs text-gray-500 uppercase tracking-wider">{symbol}</div>
          <div className="font-mono text-lg font-bold text-white">
            {price.toLocaleString('en-US', { minimumFractionDigits: 2 })}
          </div>
        </div>
        <div className={`text-3xl font-black ${cfg.glow}`} style={{ color: cfg.color }}>
          {cfg.text}
        </div>
      </div>

      {/* Confidence Bar */}
      <div className="mb-2">
        <div className="flex justify-between text-xs mb-1">
          <span className="text-gray-500">Kepercayaan</span>
          <span className="font-mono font-bold" style={{ color: cfg.color }}>{confidence}%</span>
        </div>
        <div className="confidence-bar">
          <div 
            className="fill"
            style={{ 
              width: `${Math.min(confidence, 100)}%`, 
              background: `linear-gradient(90deg, ${cfg.color}88, ${cfg.color})` 
            }}
          />
        </div>
      </div>

      {/* Quick Info */}
      <div className="grid grid-cols-3 gap-2 text-xs">
        <div>
          <div className="text-gray-600">Regime</div>
          <div className="font-mono text-gray-400 truncate">{signal.regime || '-'}</div>
        </div>
        <div>
          <div className="text-gray-600">Sesi</div>
          <div className="font-mono text-gray-400 truncate">{signal.session || '-'}</div>
        </div>
        <div>
          <div className="text-gray-600">R:R</div>
          <div className="font-mono text-gray-400">
            {signal.rr ? `1:${signal.rr}` : '-'}
          </div>
        </div>
      </div>

      {/* SL/TP */}
      {action !== 'HOLD' && signal.sl && signal.tp && (
        <div className="mt-2 pt-2 border-t border-white/5 grid grid-cols-2 gap-2 text-xs">
          <div>
            <span className="text-[#ff3355]">SL: </span>
            <span className="font-mono text-gray-400">{signal.sl}</span>
          </div>
          <div>
            <span className="text-[#00ff88]">TP: </span>
            <span className="font-mono text-gray-400">{signal.tp}</span>
          </div>
        </div>
      )}

      {/* Candle Patterns */}
      {signal.candle_patterns && signal.candle_patterns.length > 0 && signal.candle_patterns[0].name !== 'NONE' && (
        <div className="mt-2 pt-2 border-t border-white/5">
          <div className="flex flex-wrap gap-1">
            {signal.candle_patterns.slice(0, 2).map((p, i) => (
              <span key={i} className={`indicator-badge text-[10px] ${
                p.name.includes('BULL') ? 'bg-[#00ff88]/10 text-[#00ff88]' : 
                p.name.includes('BEAR') ? 'bg-[#ff3355]/10 text-[#ff3355]' : 
                'bg-[#ffd700]/10 text-[#ffd700]'
              }`}>
                {p.name}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
