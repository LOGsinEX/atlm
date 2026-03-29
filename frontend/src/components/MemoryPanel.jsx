import { useState, useEffect } from 'react';
import { fetchMemoryStats, fetchMemoryTrades, recordOutcome } from '../utils/api';

export default function MemoryPanel() {
  const [stats, setStats] = useState({});
  const [trades, setTrades] = useState([]);
  const [loading, setLoading] = useState(true);

  const loadData = async () => {
    setLoading(true);
    try {
      const [s, t] = await Promise.all([
        fetchMemoryStats(),
        fetchMemoryTrades(30)
      ]);
      setStats(s);
      setTrades(t);
    } catch {}
    setLoading(false);
  };

  useEffect(() => { loadData(); }, []);

  const handleOutcome = async (symbol, correct) => {
    await recordOutcome(symbol, correct);
    loadData();
  };

  return (
    <div className="space-y-4">
      {/* Stats */}
      <div className="card">
        <h3 className="text-lg font-bold text-white mb-4">🧠 Memori Trading & Pembelajaran</h3>
        <p className="text-xs text-gray-500 mb-4">
          Sistem belajar dari setiap signal yang dihasilkan. Tandai apakah signal sebelumnya benar atau salah 
          untuk meningkatkan akurasi ke depannya.
        </p>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
          <div className="bg-[#0a0a0f] rounded-lg p-4 text-center">
            <div className="text-2xl font-black text-white">{stats.total_signals || 0}</div>
            <div className="text-xs text-gray-500">Total Signal</div>
          </div>
          <div className="bg-[#0a0a0f] rounded-lg p-4 text-center">
            <div className="text-2xl font-black text-[#00ff88]">{stats.total_wins || 0}</div>
            <div className="text-xs text-gray-500">Kemenangan</div>
          </div>
          <div className="bg-[#0a0a0f] rounded-lg p-4 text-center">
            <div className="text-2xl font-black text-[#ff3355]">{stats.total_losses || 0}</div>
            <div className="text-xs text-gray-500">Kekalahan</div>
          </div>
          <div className="bg-[#0a0a0f] rounded-lg p-4 text-center">
            <div className="text-2xl font-black text-[#ffd700]">{stats.win_rate || 0}%</div>
            <div className="text-xs text-gray-500">Win Rate</div>
          </div>
        </div>

        {/* Win Rate Bar */}
        {stats.total_signals > 0 && (
          <div className="mb-4">
            <div className="flex justify-between text-xs mb-1">
              <span className="text-gray-500">Win Rate</span>
              <span className="text-[#ffd700] font-mono">{stats.win_rate || 0}%</span>
            </div>
            <div className="h-4 bg-[#1a1a25] rounded-full overflow-hidden flex">
              <div 
                className="h-full bg-[#00ff88] transition-all duration-1000"
                style={{ width: `${stats.win_rate || 0}%` }}
              />
              <div 
                className="h-full bg-[#ff3355] transition-all duration-1000"
                style={{ width: `${100 - (stats.win_rate || 0)}%` }}
              />
            </div>
          </div>
        )}
      </div>

      {/* Recent Trades */}
      <div className="card">
        <h4 className="text-sm font-bold text-gray-400 mb-3">📜 Riwayat Signal Terbaru</h4>
        
        {trades.length === 0 ? (
          <div className="text-center py-8 text-gray-600">
            <div className="text-4xl mb-2">📭</div>
            <div className="text-sm">Belum ada riwayat signal</div>
            <div className="text-xs mt-1">Signal akan dicatat otomatis saat data diambil</div>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead>
                <tr className="text-gray-500 border-b border-[#1e1e2e]">
                  <th className="text-left py-2 px-2">Waktu</th>
                  <th className="text-left py-2 px-2">Simbol</th>
                  <th className="text-left py-2 px-2">Aksi</th>
                  <th className="text-left py-2 px-2">Kepercayaan</th>
                  <th className="text-left py-2 px-2">RSI</th>
                  <th className="text-center py-2 px-2">Hasil</th>
                </tr>
              </thead>
              <tbody>
                {trades.slice().reverse().map((trade, i) => (
                  <tr key={i} className="border-b border-[#1e1e2e]/50 hover:bg-[#1a1a25]/50">
                    <td className="py-2 px-2 font-mono text-gray-500">
                      {new Date(trade.timestamp).toLocaleString('id-ID', { 
                        hour: '2-digit', minute: '2-digit', day: '2-digit', month: 'short' 
                      })}
                    </td>
                    <td className="py-2 px-2 font-mono text-white">{trade.symbol}</td>
                    <td className="py-2 px-2">
                      <span className={`font-bold ${
                        trade.action === 'BUY' ? 'text-[#00ff88]' : 
                        trade.action === 'SELL' ? 'text-[#ff3355]' : 'text-[#ffd700]'
                      }`}>
                        {trade.action}
                      </span>
                    </td>
                    <td className="py-2 px-2 font-mono">{trade.confidence}%</td>
                    <td className="py-2 px-2 font-mono text-gray-400">{trade.rsi?.toFixed(1) || '-'}</td>
                    <td className="py-2 px-2 text-center">
                      <div className="flex gap-1 justify-center">
                        <button
                          onClick={() => handleOutcome(trade.symbol, true)}
                          className="px-2 py-0.5 rounded bg-[#00ff88]/10 text-[#00ff88] hover:bg-[#00ff88]/20 transition"
                          title="Signal benar"
                        >
                          ✓
                        </button>
                        <button
                          onClick={() => handleOutcome(trade.symbol, false)}
                          className="px-2 py-0.5 rounded bg-[#ff3355]/10 text-[#ff3355] hover:bg-[#ff3355]/20 transition"
                          title="Signal salah"
                        >
                          ✗
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Learning Info */}
      <div className="card">
        <h4 className="text-sm font-bold text-gray-400 mb-2">💡 Cara Kerja Memori Trading</h4>
        <div className="text-xs text-gray-600 space-y-1">
          <p>1. Setiap signal yang dihasilkan dicatat secara otomatis</p>
          <p>2. Tandai signal sebagai ✓ (benar) atau ✗ (salah) untuk melatih sistem</p>
          <p>3. Sistem menyimpan pola dari signal yang salah (Mistake Bank)</p>
          <p>4. Pola yang mirip dengan kesalahan sebelumnya akan dihindari</p>
          <p>5. Pola kemenangan diperkuat untuk meningkatkan akurasi</p>
          <p>6. Data tersimpan secara persisten di server</p>
        </div>
      </div>
    </div>
  );
}
