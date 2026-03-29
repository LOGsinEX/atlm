"""
LOOPEXDUM ATLM - Flask Backend Server
Signal Trading Forex Fullstack Application
"""
import os
import json
import time
import numpy as np
from datetime import datetime
from flask import Flask, jsonify, request, send_from_directory
from flask.json.provider import DefaultJSONProvider
from flask_cors import CORS
from flask_socketio import SocketIO, emit
from dotenv import load_dotenv

from trading_engine import TechnicalEngine, CandlePatternEngine, QuantumEngine, SignalGenerator
from data_service import TwelveDataService, DeepSeekService, DemoDataService, TradingMemory, NewsService

load_dotenv()

class NumpyJSONProvider(DefaultJSONProvider):
    def default(self, o):
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (np.bool_,)):
            return bool(o)
        if isinstance(o, np.ndarray):
            return o.tolist()
        return super().default(o)

app = Flask(__name__, static_folder='../frontend/dist', static_url_path='')
app.json_provider_class = NumpyJSONProvider
app.json = NumpyJSONProvider(app)
CORS(app, origins=["*"])
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# =============================================================================
# SERVICES INITIALIZATION
# =============================================================================
twelve_data = TwelveDataService()
deepseek = DeepSeekService()
memory = TradingMemory()

SUPPORTED_SYMBOLS = ["XAUUSD", "XAGUSD", "BTCUSD", "ETHUSD"]
SUPPORTED_TIMEFRAMES = ["1min", "5min", "15min", "30min", "1h", "4h", "1day"]
SUPPORTED_STYLES = ["scalping", "intraday", "swing"]

# Cache for signals
signal_cache = {}
signal_cache_time = {}


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def get_market_data(symbol, timeframe="1h", bars=500):
    """Ambil data market dari TwelveData atau Demo"""
    df = twelve_data.fetch_time_series(symbol, timeframe, bars)
    if df is None:
        df = DemoDataService.generate(symbol, timeframe, bars)
    return df


def generate_full_signal(symbol, timeframe="1h", style="intraday"):
    """Generate signal lengkap dengan semua analisis"""
    cache_key = f"{symbol}_{timeframe}_{style}"
    now = time.time()
    
    # Check cache (15 seconds for real data, instant for demo)
    if cache_key in signal_cache and (now - signal_cache_time.get(cache_key, 0)) < 15:
        return signal_cache[cache_key]
    
    # 1. Get data
    df = get_market_data(symbol, timeframe)
    if df is None or len(df) < 30:
        return {"error": "Gagal mengambil data market"}
    
    # 2. Calculate indicators
    df = TechnicalEngine.calculate_all(df)
    
    # 3. Detect candle patterns
    candle_patterns = CandlePatternEngine.identify_all(df)
    
    # 4. Quantum analysis
    quantum = QuantumEngine.analyze(df)
    
    # 5. Generate signal
    signal = SignalGenerator.generate(df, style, quantum, candle_patterns)
    
    # 6. Add metadata
    signal["symbol"] = symbol
    signal["timeframe"] = timeframe
    signal["timestamp"] = datetime.utcnow().isoformat()
    signal["price"] = round(float(df['close'].iloc[-1]), 5)
    signal["change_pct"] = round(float(
        ((df['close'].iloc[-1] - df['close'].iloc[-2]) / df['close'].iloc[-2]) * 100
    ), 3) if len(df) > 1 else 0
    
    # 7. Record to memory
    memory.record_signal(symbol, signal["action"], signal["confidence"], signal.get("indicators", {}))
    
    # Cache
    signal_cache[cache_key] = signal
    signal_cache_time[cache_key] = now
    
    return signal


def get_chart_data(symbol, timeframe="1h", bars=200):
    """Ambil data untuk chart"""
    df = get_market_data(symbol, timeframe, bars)
    if df is None:
        return []
    
    df = TechnicalEngine.calculate_all(df)
    
    # Convert to list of dicts for chart
    chart_data = []
    for _, row in df.tail(bars).iterrows():
        entry = {
            "time": row['datetime'].isoformat() if hasattr(row['datetime'], 'isoformat') else str(row['datetime']),
            "open": round(float(row['open']), 5),
            "high": round(float(row['high']), 5),
            "low": round(float(row['low']), 5),
            "close": round(float(row['close']), 5),
        }
        
        # Add indicators
        for ind in ['sma20', 'ema50', 'sma200', 'bb_upper', 'bb_lower', 'rsi', 'macd', 'macd_signal']:
            if ind in row and not (hasattr(row[ind], '__float__') and (row[ind] != row[ind])):
                try:
                    val = float(row[ind])
                    if not (val != val):  # NaN check
                        entry[ind] = round(val, 5)
                except:
                    pass
        
        chart_data.append(entry)
    
    return chart_data


# =============================================================================
# API ROUTES
# =============================================================================

@app.route('/')
def serve_frontend():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')


# --- Signal Endpoints ---
@app.route('/api/signal', methods=['GET'])
def get_signal():
    """Get trading signal"""
    symbol = request.args.get('symbol', 'XAUUSD').upper()
    timeframe = request.args.get('timeframe', '1h')
    style = request.args.get('style', 'intraday')
    
    if symbol not in SUPPORTED_SYMBOLS:
        return jsonify({"error": f"Simbol {symbol} tidak didukung"}), 400
    
    signal = generate_full_signal(symbol, timeframe, style)
    return jsonify(signal)


@app.route('/api/signals/all', methods=['GET'])
def get_all_signals():
    """Get signals for all symbols"""
    timeframe = request.args.get('timeframe', '1h')
    style = request.args.get('style', 'intraday')
    
    signals = {}
    for symbol in SUPPORTED_SYMBOLS:
        signals[symbol] = generate_full_signal(symbol, timeframe, style)
    
    return jsonify(signals)


# --- Chart Data ---
@app.route('/api/chart', methods=['GET'])
def get_chart():
    """Get chart OHLCV data"""
    symbol = request.args.get('symbol', 'XAUUSD').upper()
    timeframe = request.args.get('timeframe', '1h')
    bars = min(int(request.args.get('bars', 200)), 500)
    
    data = get_chart_data(symbol, timeframe, bars)
    return jsonify(data)


# --- AI Analysis ---
@app.route('/api/ai-analysis', methods=['POST'])
def ai_analysis():
    """Get DeepSeek AI analysis"""
    body = request.json or {}
    symbol = body.get('symbol', 'XAUUSD')
    timeframe = body.get('timeframe', '1h')
    style = body.get('style', 'intraday')
    
    signal = generate_full_signal(symbol, timeframe, style)
    
    if "error" in signal:
        return jsonify({"error": signal["error"]})
    
    ai_result = deepseek.analyze_market(
        symbol,
        signal.get("indicators", {}),
        signal,
        signal.get("candle_patterns", [])
    )
    
    return jsonify({
        "signal": signal,
        "ai_analysis": ai_result
    })


# --- API Settings ---
@app.route('/api/settings', methods=['GET'])
def get_settings():
    """Get current API status"""
    td_status = twelve_data.check_api_status()
    ds_status = deepseek.check_api_status()
    
    return jsonify({
        "twelvedata": {
            "connected": td_status.get("valid", False),
            "message": td_status.get("message", ""),
            "usage": td_status.get("daily_usage", 0),
            "limit": td_status.get("plan_limit", 0),
            "has_key": bool(twelve_data.api_key and twelve_data.api_key != "your_twelvedata_api_key_here")
        },
        "deepseek": {
            "connected": ds_status.get("valid", False),
            "message": ds_status.get("message", ""),
            "has_key": bool(deepseek.api_key and deepseek.api_key != "your_deepseek_api_key_here")
        }
    })


@app.route('/api/settings/api-keys', methods=['POST'])
def update_api_keys():
    """Update API keys"""
    body = request.json or {}
    
    td_key = body.get('twelvedata_key')
    ds_key = body.get('deepseek_key')
    
    results = {}
    
    if td_key:
        twelve_data.set_api_key(td_key)
        status = twelve_data.check_api_status()
        results['twelvedata'] = status
        # Save to env
        os.environ['TWELVEDATA_API_KEY'] = td_key
    
    if ds_key:
        deepseek.set_api_key(ds_key)
        status = deepseek.check_api_status()
        results['deepseek'] = status
        os.environ['DEEPSEEK_API_KEY'] = ds_key
    
    # Clear signal cache
    signal_cache.clear()
    signal_cache_time.clear()
    
    return jsonify({"success": True, "results": results})


# --- Memory & History ---
@app.route('/api/memory/stats', methods=['GET'])
def get_memory_stats():
    """Get trading memory statistics"""
    return jsonify(memory.get_stats())


@app.route('/api/memory/trades', methods=['GET'])
def get_memory_trades():
    """Get recent recorded trades"""
    limit = int(request.args.get('limit', 20))
    return jsonify(memory.get_recent_trades(limit))


@app.route('/api/memory/outcome', methods=['POST'])
def record_outcome():
    """Record trade outcome"""
    body = request.json or {}
    symbol = body.get('symbol', '')
    was_correct = body.get('correct', False)
    memory.record_outcome(symbol, was_correct)
    return jsonify({"success": True, "stats": memory.get_stats()})


# --- News ---
@app.route('/api/news', methods=['GET'])
def get_news():
    """Get market news"""
    news = NewsService.get_forex_news()
    return jsonify(news)


# --- System Info ---
@app.route('/api/info', methods=['GET'])
def get_info():
    """Get system information"""
    return jsonify({
        "name": "LOOPEXDUM ATLM",
        "version": "2.0.0",
        "description": "Advanced Trading Logic Machine",
        "symbols": SUPPORTED_SYMBOLS,
        "timeframes": SUPPORTED_TIMEFRAMES,
        "styles": SUPPORTED_STYLES,
        "server_time": datetime.utcnow().isoformat(),
        "features": [
            "13+ Pola Candlestick",
            "25+ Indikator Teknikal",
            "Quantum Physics Engine (Hurst + Entropy)",
            "Multi-Style: Scalping, Intraday, Swing",
            "AI Analysis via DeepSeek",
            "Data Realtime via TwelveData",
            "Trading Memory System",
            "Auto-Refresh",
            "Grafik Chart Interaktif"
        ]
    })


# --- Health Check ---
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "timestamp": datetime.utcnow().isoformat()})


# =============================================================================
# WEBSOCKET EVENTS (Real-time updates)
# =============================================================================
@socketio.on('connect')
def handle_connect():
    print('[WS] Client terhubung')
    emit('connected', {'status': 'ok'})


@socketio.on('subscribe_signal')
def handle_subscribe(data):
    """Subscribe to real-time signal updates"""
    symbol = data.get('symbol', 'XAUUSD')
    timeframe = data.get('timeframe', '1h')
    style = data.get('style', 'intraday')
    
    signal = generate_full_signal(symbol, timeframe, style)
    emit('signal_update', signal)


@socketio.on('request_refresh')
def handle_refresh(data):
    """Manual refresh request"""
    symbol = data.get('symbol', 'XAUUSD')
    timeframe = data.get('timeframe', '1h')
    style = data.get('style', 'intraday')
    
    # Clear cache for this pair
    cache_key = f"{symbol}_{timeframe}_{style}"
    if cache_key in signal_cache:
        del signal_cache[cache_key]
    
    signal = generate_full_signal(symbol, timeframe, style)
    emit('signal_update', signal)


# =============================================================================
# MAIN
# =============================================================================
if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 3000))
    debug = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    
    print(f"""
╔══════════════════════════════════════════════════════╗
║         LOOPEXDUM ATLM v2.0 - Trading Engine         ║
║         Advanced Trading Logic Machine               ║
╠══════════════════════════════════════════════════════╣
║  Server: http://localhost:{port}                     ║
║  API:    http://localhost:{port}/api                 ║
║  Simbol: {', '.join(SUPPORTED_SYMBOLS)}              ║
║  Mode:   Scalping | Intraday | Swing                 ║
╚══════════════════════════════════════════════════════╝
    """)
    
    socketio.run(app, host='0.0.0.0', port=port, debug=debug)
