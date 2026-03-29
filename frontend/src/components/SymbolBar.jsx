const SYMBOL_INFO = {
  XAUUSD: { name: 'Emas/USD', icon: '🥇', color: '#ffd700' },
  XAGUSD: { name: 'Perak/USD', icon: '🥈', color: '#c0c0c0' },
  BTCUSD: { name: 'Bitcoin/USD', icon: '₿', color: '#f7931a' },
  ETHUSD: { name: 'Ethereum/USD', icon: '⟠', color: '#627eea' },
};

export default function SymbolBar({ trading }) {
  const { signals, activeSymbol, setActiveSymbol } = trading;

  return (
    <div className="flex gap-2 mb-4 overflow-x-auto pb-2">
      {Object.entries(SYMBOL_INFO).map(([sym, info]) => {
        const sig = signals[sym];
        const isActive = sym === activeSymbol;
        const price = sig?.price || sig?.entry || 0;
        const change = sig?.change_pct || 0;

        return (
          <button
            key={sym}
            onClick={() => setActiveSymbol(sym)}
            className={`flex items-center gap-3 px-4 py-2 rounded-xl transition-all min-w-[200px]
              ${isActive 
                ? 'bg-[#111118] border-2 border-[#00ff88]/40 shadow-lg shadow-[#00ff88]/5' 
                : 'bg-[#111118]/50 border border-[#1e1e2e] hover:border-gray-600'}`}
          >
            <span className="text-2xl">{info.icon}</span>
            <div className="text-left">
              <div className="text-xs text-gray-500">{info.name}</div>
              <div className="font-mono font-bold text-sm" style={{ color: info.color }}>
                {sym}
              </div>
            </div>
            <div className="ml-auto text-right">
              <div className="font-mono text-sm font-bold text-white">
                {price ? price.toLocaleString('en-US', { minimumFractionDigits: 2 }) : '-'}
              </div>
              <div className={`text-xs font-mono ${change >= 0 ? 'text-[#00ff88]' : 'text-[#ff3355]'}`}>
                {change >= 0 ? '+' : ''}{change.toFixed(3)}%
              </div>
            </div>
          </button>
        );
      })}
    </div>
  );
}
