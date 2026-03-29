export default function Header({ lastUpdate, loading }) {
  return (
    <header className="bg-[#0d0d14] border-b border-[#1e1e2e] px-4 py-3">
      <div className="max-w-[1600px] mx-auto flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-[#00ff88] to-[#ffd700] flex items-center justify-center">
            <span className="text-black font-bold text-xs">LPXD</span>
          </div>
          <div>
            <h1 className="text-lg font-bold text-white tracking-wide">
              LOOPEXDUM <span className="text-[#00ff88]">SIGNAL-FX</span>
            </h1>
            <p className="text-[10px] text-gray-500 tracking-widest uppercase">
              Advanced Trading Logic Machine
            </p>
          </div>
        </div>

        <div className="flex items-center gap-4">
          {loading && (
            <div className="flex items-center gap-2 text-[#ffd700] text-xs">
              <div className="w-2 h-2 rounded-full bg-[#ffd700] animate-pulse" />
              Memuat data...
            </div>
          )}
          <div className="text-right">
            <div className="text-xs text-gray-500">Pembaruan Terakhir</div>
            <div className="text-xs font-mono text-gray-400">
              {lastUpdate ? lastUpdate.toLocaleTimeString('id-ID') : '-'}
            </div>
          </div>
          <div className={`w-3 h-3 rounded-full ${loading ? 'bg-yellow-500 animate-pulse' : 'bg-[#00ff88]'}`} 
               title={loading ? 'Memuat...' : 'Terhubung'} />
        </div>
      </div>
    </header>
  );
}
