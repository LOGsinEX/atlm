export default function ReasoningPanel({ signal }) {
  if (!signal) {
    return (
      <div className="card">
        <h3 className="text-sm font-bold text-gray-400 mb-2">🔍 Alasan Signal</h3>
        <p className="text-gray-600 text-sm">Memilih simbol untuk melihat alasan...</p>
      </div>
    );
  }

  const action = signal.action || 'HOLD';
  const actionColors = {
    BUY: { bg: 'bg-[#00ff88]/10', text: 'text-[#00ff88]', border: 'border-[#00ff88]/30' },
    SELL: { bg: 'bg-[#ff3355]/10', text: 'text-[#ff3355]', border: 'border-[#ff3355]/30' },
    HOLD: { bg: 'bg-[#ffd700]/10', text: 'text-[#ffd700]', border: 'border-[#ffd700]/30' },
  };
  const colors = actionColors[action] || actionColors.HOLD;

  return (
    <div className="card">
      <h3 className="text-sm font-bold text-gray-400 mb-3">🔍 Alasan Signal & Penalaran</h3>
      
      {/* Signal Summary */}
      <div className={`${colors.bg} ${colors.border} border rounded-lg p-3 mb-3`}>
        <div className="flex items-center justify-between">
          <span className={`text-lg font-black ${colors.text}`}>
            {action === 'BUY' ? '📈 BELI' : action === 'SELL' ? '📉 JUAL' : '⏸️ TUNGGU'}
          </span>
          <span className={`font-mono font-bold ${colors.text}`}>
            {signal.confidence}%
          </span>
        </div>
        {signal.entry && action !== 'HOLD' && (
          <div className="mt-2 grid grid-cols-3 gap-2 text-xs">
            <div>
              <span className="text-gray-500">Entry: </span>
              <span className="font-mono text-white">{signal.entry}</span>
            </div>
            <div>
              <span className="text-[#ff3355]">SL: </span>
              <span className="font-mono text-gray-300">{signal.sl}</span>
            </div>
            <div>
              <span className="text-[#00ff88]">TP: </span>
              <span className="font-mono text-gray-300">{signal.tp}</span>
            </div>
          </div>
        )}
      </div>

      {/* Reasons List */}
      <div className="space-y-1.5 max-h-[300px] overflow-y-auto pr-1">
        {(signal.reasons || []).map((reason, i) => (
          <div key={i} className="flex items-start gap-2 text-xs">
            <span className="text-[#00ff88] mt-0.5">
              {reason.includes('Bearish') || reason.includes('turun') || reason.includes('Overbought') 
                ? '🔴' : reason.includes('Bullish') || reason.includes('naik') || reason.includes('Oversold')
                ? '🟢' : '🟡'}
            </span>
            <span className="text-gray-400">{reason}</span>
          </div>
        ))}
      </div>

      {/* Warnings */}
      {signal.warnings && signal.warnings.length > 0 && (
        <div className="mt-3 pt-2 border-t border-[#1e1e2e]">
          <div className="text-xs text-[#ffd700] font-bold mb-1">⚠️ Peringatan:</div>
          {signal.warnings.map((w, i) => (
            <div key={i} className="text-xs text-[#ffd700]/70 ml-4">• {w}</div>
          ))}
        </div>
      )}

      {/* Quantum State */}
      {signal.quantum && signal.quantum.state && (
        <div className="mt-3 pt-2 border-t border-[#1e1e2e]">
          <div className="text-xs text-gray-500 mb-1">🔬 Quantum Physics</div>
          <div className="grid grid-cols-2 gap-2 text-xs">
            <div>
              <span className="text-gray-600">State: </span>
              <span className="font-mono text-[#00ff88]">{signal.quantum.state}</span>
            </div>
            <div>
              <span className="text-gray-600">Hurst: </span>
              <span className="font-mono text-white">{signal.quantum.hurst}</span>
            </div>
            <div>
              <span className="text-gray-600">Entropy: </span>
              <span className="font-mono text-white">{signal.quantum.entropy}</span>
            </div>
            <div>
              <span className="text-gray-600">Konf: </span>
              <span className="font-mono text-[#ffd700]">{signal.quantum.confidence}%</span>
            </div>
          </div>
          {signal.quantum.detail && (
            <div className="mt-1 text-xs text-gray-500 italic">{signal.quantum.detail}</div>
          )}
        </div>
      )}
    </div>
  );
}
