import { useState, useEffect } from 'react';
import { updateApiKeys, fetchSettings } from '../utils/api';

export default function SettingsPanel({ trading }) {
  const [tdKey, setTdKey] = useState('');
  const [dsKey, setDsKey] = useState('');
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState('');
  const [settings, setSettings] = useState(null);

  useEffect(() => {
    loadSettings();
  }, []);

  const loadSettings = async () => {
    try {
      const s = await fetchSettings();
      setSettings(s);
    } catch {}
  };

  const handleSave = async () => {
    setSaving(true);
    setMessage('');
    try {
      const result = await updateApiKeys(
        tdKey || undefined,
        dsKey || undefined
      );
      if (result.success) {
        setMessage('✅ API keys berhasil diperbarui!');
        setTdKey('');
        setDsKey('');
        loadSettings();
        trading.loadSettings();
        trading.refreshData();
      }
    } catch (e) {
      setMessage('❌ Gagal menyimpan: ' + e.message);
    }
    setSaving(false);
  };

  return (
    <div className="space-y-4 max-w-3xl">
      <div className="card">
        <h3 className="text-lg font-bold text-white mb-4">⚙️ Pengaturan API</h3>
        <p className="text-xs text-gray-500 mb-6">
          Konfigurasi API key untuk mengambil data pasar realtime dan analisis AI. 
          API key disimpan di server dan tidak dibagikan ke pihak manapun.
        </p>

        {/* Status */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          {/* TwelveData Status */}
          <div className={`rounded-lg p-4 border ${
            settings?.twelvedata?.connected 
              ? 'bg-[#00ff88]/5 border-[#00ff88]/30' 
              : 'bg-[#ff3355]/5 border-[#ff3355]/30'
          }`}>
            <div className="flex items-center gap-2 mb-2">
              <div className={`w-2 h-2 rounded-full ${
                settings?.twelvedata?.connected ? 'bg-[#00ff88]' : 'bg-[#ff3355]'
              }`} />
              <span className="text-sm font-bold text-white">TwelveData</span>
            </div>
            <div className="text-xs text-gray-400">
              {settings?.twelvedata?.connected ? '✅ Terhubung' : '❌ Tidak terhubung'}
            </div>
            <div className="text-xs text-gray-500 mt-1">
              {settings?.twelvedata?.message || 'Belum dikonfigurasi'}
            </div>
            {settings?.twelvedata?.has_key && (
              <div className="text-xs text-gray-600 mt-1">API Key: ●●●●●●●●</div>
            )}
          </div>

          {/* DeepSeek Status */}
          <div className={`rounded-lg p-4 border ${
            settings?.deepseek?.connected 
              ? 'bg-[#00ff88]/5 border-[#00ff88]/30' 
              : 'bg-[#ff3355]/5 border-[#ff3355]/30'
          }`}>
            <div className="flex items-center gap-2 mb-2">
              <div className={`w-2 h-2 rounded-full ${
                settings?.deepseek?.connected ? 'bg-[#00ff88]' : 'bg-[#ff3355]'
              }`} />
              <span className="text-sm font-bold text-white">DeepSeek AI</span>
            </div>
            <div className="text-xs text-gray-400">
              {settings?.deepseek?.connected ? '✅ Terhubung' : '❌ Tidak terhubung'}
            </div>
            <div className="text-xs text-gray-500 mt-1">
              {settings?.deepseek?.message || 'Belum dikonfigurasi'}
            </div>
            {settings?.deepseek?.has_key && (
              <div className="text-xs text-gray-600 mt-1">API Key: ●●●●●●●●</div>
            )}
          </div>
        </div>

        {/* Input Fields */}
        <div className="space-y-4">
          <div>
            <label className="text-xs text-gray-500 block mb-1">
              TwelveData API Key
              <a href="https://twelvedata.com/apikey" target="_blank" rel="noreferrer" 
                 className="ml-2 text-[#00ff88] hover:underline">
                (Dapatkan gratis →)
              </a>
            </label>
            <input
              type="password"
              value={tdKey}
              onChange={e => setTdKey(e.target.value)}
              placeholder="Masukkan TwelveData API key..."
              className="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-4 py-2 text-sm text-white placeholder-gray-600 focus:border-[#00ff88]/50 focus:outline-none"
            />
            <p className="text-[10px] text-gray-600 mt-1">
              Digunakan untuk mengambil data harga realtime XAUUSD, XAGUSD, BTCUSD, ETHUSD
            </p>
          </div>

          <div>
            <label className="text-xs text-gray-500 block mb-1">
              DeepSeek API Key
              <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noreferrer"
                 className="ml-2 text-[#00ff88] hover:underline">
                (Dapatkan →)
              </a>
            </label>
            <input
              type="password"
              value={dsKey}
              onChange={e => setDsKey(e.target.value)}
              placeholder="Masukkan DeepSeek API key..."
              className="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-4 py-2 text-sm text-white placeholder-gray-600 focus:border-[#00ff88]/50 focus:outline-none"
            />
            <p className="text-[10px] text-gray-600 mt-1">
              Digunakan untuk analisis AI dan konfirmasi signal trading
            </p>
          </div>

          {message && (
            <div className={`text-sm p-3 rounded-lg ${
              message.includes('✅') ? 'bg-[#00ff88]/10 text-[#00ff88]' : 'bg-[#ff3355]/10 text-[#ff3355]'
            }`}>
              {message}
            </div>
          )}

          <button
            onClick={handleSave}
            disabled={saving || (!tdKey && !dsKey)}
            className="btn-primary w-full py-3 disabled:opacity-50"
          >
            {saving ? '⏳ Menyimpan...' : '💾 Simpan API Keys'}
          </button>
        </div>
      </div>

      {/* System Info */}
      {trading.systemInfo && (
        <div className="card">
          <h4 className="text-sm font-bold text-gray-400 mb-3">ℹ️ Informasi Sistem</h4>
          <div className="grid grid-cols-2 gap-2 text-xs">
            <div className="bg-[#0a0a0f] rounded p-2">
              <span className="text-gray-600">Nama: </span>
              <span className="text-white">{trading.systemInfo.name}</span>
            </div>
            <div className="bg-[#0a0a0f] rounded p-2">
              <span className="text-gray-600">Versi: </span>
              <span className="text-[#00ff88]">{trading.systemInfo.version}</span>
            </div>
          </div>
          <div className="mt-3">
            <div className="text-xs text-gray-500 mb-2">Fitur Aktif:</div>
            <div className="flex flex-wrap gap-1">
              {(trading.systemInfo.features || []).map((f, i) => (
                <span key={i} className="indicator-badge bg-[#00ff88]/5 text-gray-400">
                  ✓ {f}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Mode Demo Info */}
      <div className="card border-[#ffd700]/20">
        <h4 className="text-sm font-bold text-[#ffd700] mb-2">📢 Mode Demo</h4>
        <div className="text-xs text-gray-500 space-y-1">
          <p>Tanpa API key, aplikasi menggunakan data demo yang dihasilkan secara acak.</p>
          <p>Untuk data pasar realtime, daftarkan API key TwelveData gratis.</p>
          <p>Untuk analisis AI, daftarkan API key DeepSeek.</p>
          <p className="text-[#ffd700]">⚠️ API key bisa diganti kapan saja saat habis atau expired.</p>
        </div>
      </div>
    </div>
  );
}
