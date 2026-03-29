import { useEffect, useRef } from 'react';
import { createChart, ColorType } from 'lightweight-charts';

export default function ChartPanel({ data, symbol, timeframe, fullscreen }) {
  const containerRef = useRef(null);
  const chartRef = useRef(null);

  useEffect(() => {
    if (!containerRef.current || !data || data.length === 0) return;

    // Clear previous chart
    if (chartRef.current) {
      chartRef.current.remove();
      chartRef.current = null;
    }

    const chart = createChart(containerRef.current, {
      layout: {
        background: { type: ColorType.Solid, color: '#0a0a0f' },
        textColor: '#666',
        fontFamily: 'JetBrains Mono, monospace',
        fontSize: 11,
      },
      grid: {
        vertLines: { color: '#1a1a25' },
        horzLines: { color: '#1a1a25' },
      },
      width: containerRef.current.clientWidth,
      height: fullscreen ? 600 : 400,
      crosshair: {
        mode: 0,
        vertLine: { color: '#00ff8844', width: 1, style: 2 },
        horzLine: { color: '#00ff8844', width: 1, style: 2 },
      },
      rightPriceScale: {
        borderColor: '#1e1e2e',
      },
      timeScale: {
        borderColor: '#1e1e2e',
        timeVisible: true,
        secondsVisible: false,
      },
    });

    chartRef.current = chart;

    // Candlestick
    const candleSeries = chart.addCandlestickSeries({
      upColor: '#00ff88',
      downColor: '#ff3355',
      borderDownColor: '#ff3355',
      borderUpColor: '#00ff88',
      wickDownColor: '#ff335588',
      wickUpColor: '#00ff8888',
    });

    const candleData = data.map(d => ({
      time: Math.floor(new Date(d.time).getTime() / 1000),
      open: d.open,
      high: d.high,
      low: d.low,
      close: d.close,
    })).sort((a, b) => a.time - b.time);

    // Remove duplicates
    const uniqueData = [];
    const seen = new Set();
    for (const d of candleData) {
      if (!seen.has(d.time)) {
        seen.add(d.time);
        uniqueData.push(d);
      }
    }

    candleSeries.setData(uniqueData);

    // SMA20
    if (data[0]?.sma20) {
      const sma20Series = chart.addLineSeries({
        color: '#ffd700',
        lineWidth: 1,
        title: 'SMA20',
      });
      const sma20Data = data.filter(d => d.sma20).map(d => ({
        time: Math.floor(new Date(d.time).getTime() / 1000),
        value: d.sma20,
      })).sort((a, b) => a.time - b.time);
      
      const uniqueSma = [];
      const seenSma = new Set();
      for (const d of sma20Data) {
        if (!seenSma.has(d.time)) { seenSma.add(d.time); uniqueSma.push(d); }
      }
      sma20Series.setData(uniqueSma);
    }

    // EMA50
    if (data[0]?.ema50) {
      const ema50Series = chart.addLineSeries({
        color: '#00ff88',
        lineWidth: 1,
        title: 'EMA50',
        lineStyle: 2,
      });
      const emaData = data.filter(d => d.ema50).map(d => ({
        time: Math.floor(new Date(d.time).getTime() / 1000),
        value: d.ema50,
      })).sort((a, b) => a.time - b.time);
      
      const uniqueEma = [];
      const seenEma = new Set();
      for (const d of emaData) {
        if (!seenEma.has(d.time)) { seenEma.add(d.time); uniqueEma.push(d); }
      }
      ema50Series.setData(uniqueEma);
    }

    // Bollinger Bands
    if (data[0]?.bb_upper) {
      const bbUpper = chart.addLineSeries({
        color: '#ff335544',
        lineWidth: 1,
        lineStyle: 2,
        title: 'BB Upper',
      });
      const bbLower = chart.addLineSeries({
        color: '#00ff8844',
        lineWidth: 1,
        lineStyle: 2,
        title: 'BB Lower',
      });
      
      const upperData = data.filter(d => d.bb_upper).map(d => ({
        time: Math.floor(new Date(d.time).getTime() / 1000),
        value: d.bb_upper,
      })).sort((a, b) => a.time - b.time);
      
      const lowerData = data.filter(d => d.bb_lower).map(d => ({
        time: Math.floor(new Date(d.time).getTime() / 1000),
        value: d.bb_lower,
      })).sort((a, b) => a.time - b.time);

      const dedupArr = (arr) => {
        const u = []; const s = new Set();
        for (const d of arr) { if (!s.has(d.time)) { s.add(d.time); u.push(d); } }
        return u;
      };
      bbUpper.setData(dedupArr(upperData));
      bbLower.setData(dedupArr(lowerData));
    }

    chart.timeScale().fitContent();

    // Resize
    const handleResize = () => {
      if (containerRef.current) {
        chart.applyOptions({ width: containerRef.current.clientWidth });
      }
    };
    window.addEventListener('resize', handleResize);

    return () => {
      window.removeEventListener('resize', handleResize);
      chart.remove();
      chartRef.current = null;
    };
  }, [data, fullscreen]);

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-sm font-bold text-gray-400">
          📈 Grafik {symbol} - {timeframe.toUpperCase()}
        </h3>
        <div className="flex gap-2">
          <span className="indicator-badge bg-[#ffd700]/10 text-[#ffd700]">SMA20</span>
          <span className="indicator-badge bg-[#00ff88]/10 text-[#00ff88]">EMA50</span>
          <span className="indicator-badge bg-[#ff3355]/10 text-[#ff3355]">BB</span>
        </div>
      </div>
      <div ref={containerRef} className="rounded-lg overflow-hidden" />
      {(!data || data.length === 0) && (
        <div className="flex items-center justify-center h-[400px] text-gray-600">
          Memuat grafik...
        </div>
      )}
    </div>
  );
}
