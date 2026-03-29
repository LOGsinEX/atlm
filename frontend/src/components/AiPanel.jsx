import { useState } from 'react';

export default function AiPanel({ trading, signal }) {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleAnalyze = async () => {
    setLoading(true);
    setResult(null);
    try {
      await trading.requestAiAnalysis();
      // Result comes through trading.aiAnalysis
    } catch (e) {
      setResult({ error: e.message });
    }
    setLoading(false);
  };

  const aiData = trading.aiAnalysis;

  return (
    <div className="space-y-4">
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-bold text-white">
            🤖 Analisis AI DeepSeek
          </h3>
          <button
            onClick={handleAnalyze}
            disabled={loading}
            className="btn-primary text-sm disabled:opacity-50"
          >
            {loading ? '⏳ Menganalisis...' : '🔍 Minta Analisis AI'}
          </button>
        </div>

        <p className="text-xs text-gray-500 mb-4">
          AI DeepSeek akan menganalisis kondisi pasar saat ini berdasarkan semua indikator teknikal, 
          pola candlestick, dan quantum state untuk memberikan rekomendasi yang lebih akurat.
        </p>

        {/* Current Signal Summary */}
        {signal && (
          <div className="bg-[#0a0a0f] rounded-lg p-4 mb-4">
            <div className="text-xs text-gray-500 mb-2">Signal Sistem Saat Ini:</div>
            <div className="flex items-center gap-4">
              <span className={`text-2xl font-black ${
                signal.action === 'BUY' ? 'text-[#00ff88]' : 
                signal.action === 'SELL' ? 'text-[#ff3355]' : 'text-[#ffd700]'
              }`}>
                {signal.action === 'BUY' ? '📈 BELI' : signal.action === 'SELL' ? '📉 JUAL' : '⏸️ TUNGGU'}
              </span>
              <div>
                <div className="text-sm text-gray-400">
                  {trading.activeSymbol} | {trading.activeTimeframe} | {trading.activeStyle}
                </div>
                <div className="text-xs text-gray-600">
                  Kepercayaan: {signal.confidence}% | Regime: {signal.regime}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* AI Analysis Result */}
      {aiData && (
        <div className="card animate-fade">
          <h4 className="text-sm font-bold text-[#00ff88] mb-3">📋 Hasil Analisis AI</h4>
          
          {aiData.error ? (
            <div className="bg-[#ff3355]/10 border border-[#ff3355]/30 rounded-lg p-3 text-sm text-[#ff3355]">
              ❌ {aiData.error}
            </div>
          ) : (
            <div className="space-y-3">
              {/* AI Signal Summary */}
              {aiData.signal && (
                <div className="bg-[#0a0a0f] rounded-lg p-3">
                  <div className="text-xs text-gray-500 mb-1">Signal dari Sistem</div>
                  <div className="font-mono text-sm text-white">
                    {aiData.signal.action} ({aiData.signal.confidence}%)
                  </div>
                </div>
              )}

              {/* AI Analysis Text */}
              {aiData.ai_analysis && (
                <div className="space-y-2">
                  {aiData.ai_analysis.analysis && (
                    <div className="bg-[#0a0a0f] rounded-lg p-3">
                      <div className="text-xs text-[#ffd700] mb-1">📊 Analisis AI</div>
                      <div className="text-sm text-gray-300 whitespace-pre-wrap">
                        {aiData.ai_analysis.analysis}
                      </div>
                    </div>
                  )}

                  {aiData.ai_analysis.confirmation && (
                    <div className={`rounded-lg p-3 ${
                      aiData.ai_analysis.confirmation === 'SETUJU' 
                        ? 'bg-[#00ff88]/10 border border-[#00ff88]/30' 
                        : 'bg-[#ff3355]/10 border border-[#ff3355]/30'
                    }`}>
                      <div className="text-xs text-gray-500 mb-1">Konfirmasi AI</div>
                      <div className={`text-sm font-bold ${
                        aiData.ai_analysis.confirmation === 'SETUJU' ? 'text-[#00ff88]' : 'text-[#ff3355]'
                      }`}>
                        {aiData.ai_analysis.confirmation === 'SETUJU' ? '✅' : '❌'} {aiData.ai_analysis.confirmation}
                      </div>
                    </div>
                  )}

                  {aiData.ai_analysis.sentiment && (
                    <div className="bg-[#0a0a0f] rounded-lg p-3">
                      <div className="text-xs text-gray-500 mb-1">Sentimen Pasar</div>
                      <div className={`text-sm font-bold ${
                        aiData.ai_analysis.sentiment === 'BULLISH' ? 'text-[#00ff88]' : 
                        aiData.ai_analysis.sentiment === 'BEARISH' ? 'text-[#ff3355]' : 'text-[#ffd700]'
                      }`}>
                        {aiData.ai_analysis.sentiment}
                      </div>
                    </div>
                  )}

                  {aiData.ai_analysis.key_levels && (
                    <div className="bg-[#0a0a0f] rounded-lg p-3">
                      <div className="text-xs text-gray-500 mb-1">Level Kunci</div>
                      <div className="text-sm text-gray-300">{aiData.ai_analysis.key_levels}</div>
                    </div>
                  )}

                  {aiData.ai_analysis.risks && (
                    <div className="bg-[#ff3355]/5 rounded-lg p-3">
                      <div className="text-xs text-[#ff3355] mb-1">⚠️ Risiko</div>
                      <div className="text-sm text-gray-300">{aiData.ai_analysis.risks}</div>
                    </div>
                  )}

                  {aiData.ai_analysis.ai_confidence !== undefined && (
                    <div className="bg-[#0a0a0f] rounded-lg p-3">
                      <div className="text-xs text-gray-500 mb-1">Kepercayaan AI</div>
                      <div className="flex items-center gap-3">
                        <div className="confidence-bar flex-1">
                          <div 
                            className="fill"
                            style={{ 
                              width: `${aiData.ai_analysis.ai_confidence}%`,
                              background: aiData.ai_analysis.ai_confidence > 70 ? '#00ff88' : aiData.ai_analysis.ai_confidence > 40 ? '#ffd700' : '#ff3355'
                            }}
                          />
                        </div>
                        <span className="font-mono text-sm font-bold text-white">
                          {aiData.ai_analysis.ai_confidence}%
                        </span>
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* Info about API */}
      <div className="card">
        <h4 className="text-sm font-bold text-gray-400 mb-2">ℹ️ Tentang AI Analysis</h4>
        <div className="text-xs text-gray-600 space-y-1">
          <p>• AI DeepSeek menganalisis semua data teknikal untuk konfirmasi signal</p>
          <p>• Kombinasi 13+ pola candlestick + 25+ indikator + Quantum Physics</p>
          <p>• Pastikan API key DeepSeek sudah dikonfigurasi di Pengaturan</p>
          <p>• Setiap analisis menggunakan 1 request API</p>
        </div>
      </div>
    </div>
  );
}
