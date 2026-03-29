"""
Data Service - TwelveData & DeepSeek API Integration
"""
import requests
import pandas as pd
import numpy as np
import json
import time
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

# =============================================================================
# TWELVE DATA API
# =============================================================================
class TwelveDataService:
    BASE_URL = "https://api.twelvedata.com"
    
    SYMBOL_MAP = {
        "XAUUSD": "XAU/USD",
        "XAGUSD": "XAG/USD",
        "BTCUSD": "BTC/USD",
        "ETHUSD": "ETH/USD",
    }
    
    TIMEFRAME_MAP = {
        "1min": "1min",
        "5min": "5min",
        "15min": "15min",
        "30min": "30min",
        "1h": "1h",
        "4h": "4h",
        "1day": "1day",
    }
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("TWELVEDATA_API_KEY", "")
        self.cache = {}
        self.cache_time = {}
        self.cache_ttl = 30  # seconds
    
    def set_api_key(self, key):
        self.api_key = key
    
    def get_symbol(self, symbol):
        return self.SYMBOL_MAP.get(symbol.upper(), symbol)
    
    def fetch_time_series(self, symbol, interval="1h", outputsize=500):
        """Ambil data time series dari TwelveData"""
        cache_key = f"{symbol}_{interval}"
        now = time.time()
        
        # Check cache
        if cache_key in self.cache and (now - self.cache_time.get(cache_key, 0)) < self.cache_ttl:
            return self.cache[cache_key]
        
        if not self.api_key or self.api_key == "your_twelvedata_api_key_here":
            return None
        
        td_symbol = self.get_symbol(symbol)
        td_interval = self.TIMEFRAME_MAP.get(interval, interval)
        
        try:
            url = f"{self.BASE_URL}/time_series"
            params = {
                "symbol": td_symbol,
                "interval": td_interval,
                "outputsize": outputsize,
                "apikey": self.api_key,
                "format": "JSON",
                "dp": 5
            }
            
            resp = requests.get(url, params=params, timeout=15)
            data = resp.json()
            
            if "values" not in data:
                print(f"[TwelveData] Error: {data.get('message', 'Unknown')}")
                return None
            
            values = data["values"]
            df = pd.DataFrame(values)
            df['datetime'] = pd.to_datetime(df['datetime'])
            df = df.sort_values('datetime').reset_index(drop=True)
            
            for col in ['open', 'high', 'low', 'close']:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            if 'volume' in df.columns:
                df['tick_volume'] = pd.to_numeric(df['volume'], errors='coerce').fillna(0)
            else:
                df['tick_volume'] = 0
            
            df = df.dropna(subset=['open', 'high', 'low', 'close'])
            
            # Cache
            self.cache[cache_key] = df
            self.cache_time[cache_key] = now
            
            return df
            
        except Exception as e:
            print(f"[TwelveData] Exception: {e}")
            return None
    
    def get_quote(self, symbol):
        """Ambil harga realtime"""
        if not self.api_key or self.api_key == "your_twelvedata_api_key_here":
            return None
        
        td_symbol = self.get_symbol(symbol)
        try:
            url = f"{self.BASE_URL}/quote"
            params = {
                "symbol": td_symbol,
                "apikey": self.api_key,
            }
            resp = requests.get(url, params=params, timeout=10)
            return resp.json()
        except:
            return None
    
    def check_api_status(self):
        """Cek apakah API key valid"""
        if not self.api_key or self.api_key == "your_twelvedata_api_key_here":
            return {"valid": False, "message": "API key belum diset"}
        try:
            url = f"{self.BASE_URL}/api_usage"
            params = {"apikey": self.api_key}
            resp = requests.get(url, params=params, timeout=10)
            data = resp.json()
            if "daily_usage" in data:
                return {
                    "valid": True,
                    "daily_usage": data["daily_usage"],
                    "plan_limit": data.get("plan_daily_limit", 0),
                    "message": f"API aktif. Penggunaan: {data['daily_usage']}/{data.get('plan_daily_limit', '?')}"
                }
            return {"valid": False, "message": data.get("message", "Error tidak diketahui")}
        except Exception as e:
            return {"valid": False, "message": str(e)}


# =============================================================================
# DEEPSEEK API (AI Analysis)
# =============================================================================
class DeepSeekService:
    BASE_URL = "https://api.deepseek.com/v1"
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY", "")
    
    def set_api_key(self, key):
        self.api_key = key
    
    def analyze_market(self, symbol, indicators, signal_data, candle_patterns):
        """Minta analisis AI dari DeepSeek"""
        if not self.api_key or self.api_key == "your_deepseek_api_key_here":
            return {
                "analysis": "API DeepSeek belum dikonfigurasi. Masukkan API key di pengaturan.",
                "sentiment": "NEUTRAL",
                "ai_confidence": 0
            }
        
        try:
            prompt = f"""Kamu adalah analis trading forex profesional. Analisis data berikut dalam Bahasa Indonesia:

Simbol: {symbol}
Harga Saat Ini: {signal_data.get('entry', 'N/A')}
Signal Sistem: {signal_data.get('action', 'HOLD')} (Kepercayaan: {signal_data.get('confidence', 0)}%)
Gaya Trading: {signal_data.get('style', 'intraday')}

Indikator Teknikal:
- RSI: {indicators.get('rsi', 'N/A')}
- MACD: {indicators.get('macd', 'N/A')} (Hist: {indicators.get('macd_hist', 'N/A')})
- ADX: {indicators.get('adx', 'N/A')}
- Stochastic: K={indicators.get('stoch_k', 'N/A')}, D={indicators.get('stoch_d', 'N/A')}
- Bollinger Width: {indicators.get('bb_width', 'N/A')}
- ATR: {indicators.get('atr', 'N/A')}
- EMA50: {indicators.get('ema50', 'N/A')}
- SMA200: {indicators.get('sma200', 'N/A')}
- Golden Cross: {signal_data.get('golden_cross', False)}

Pola Candle: {', '.join([p['name'] for p in (signal_data.get('candle_patterns') or [])])}
Quantum State: {signal_data.get('quantum', {}).get('state', 'N/A')}
Regime: {signal_data.get('regime', 'N/A')}
Sesi: {signal_data.get('session', 'N/A')}

SL: {signal_data.get('sl', 'N/A')}
TP: {signal_data.get('tp', 'N/A')}
Risk:Reward = 1:{signal_data.get('rr', 'N/A')}

Berikan:
1. Analisis singkat kondisi pasar saat ini (3-5 kalimat)
2. Konfirmasi atau koreksi signal sistem
3. Sentimen pasar: BULLISH / BEARISH / NEUTRAL
4. Level kunci yang harus diperhatikan
5. Risiko utama
6. Skor kepercayaan AI (0-100)

Format jawaban dalam JSON:
{{"analysis": "...", "confirmation": "SETUJU/TIDAK SETUJU", "sentiment": "BULLISH/BEARISH/NEUTRAL", "key_levels": "...", "risks": "...", "ai_confidence": 0-100}}"""

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "deepseek-chat",
                "messages": [
                    {"role": "system", "content": "Kamu adalah analis trading forex profesional. Selalu jawab dalam format JSON yang valid."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 800
            }
            
            resp = requests.post(
                f"{self.BASE_URL}/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            data = resp.json()
            
            if "choices" in data and len(data["choices"]) > 0:
                content = data["choices"][0]["message"]["content"]
                # Try to parse JSON
                try:
                    # Remove markdown code block if present
                    content = content.strip()
                    if content.startswith("```"):
                        content = content.split("\n", 1)[1]
                        content = content.rsplit("```", 1)[0]
                    result = json.loads(content)
                    return result
                except:
                    return {
                        "analysis": content,
                        "sentiment": "NEUTRAL",
                        "ai_confidence": 50
                    }
            
            return {
                "analysis": f"Error dari DeepSeek: {data.get('error', {}).get('message', 'Unknown')}",
                "sentiment": "NEUTRAL",
                "ai_confidence": 0
            }
            
        except Exception as e:
            return {
                "analysis": f"Gagal menghubungi DeepSeek: {str(e)}",
                "sentiment": "NEUTRAL",
                "ai_confidence": 0
            }
    
    def check_api_status(self):
        if not self.api_key or self.api_key == "your_deepseek_api_key_here":
            return {"valid": False, "message": "API key belum diset"}
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": "test"}],
                "max_tokens": 5
            }
            resp = requests.post(f"{self.BASE_URL}/chat/completions", headers=headers, json=payload, timeout=10)
            data = resp.json()
            if "choices" in data:
                return {"valid": True, "message": "API DeepSeek aktif dan berfungsi"}
            return {"valid": False, "message": data.get("error", {}).get("message", "Error")}
        except Exception as e:
            return {"valid": False, "message": str(e)}


# =============================================================================
# DEMO DATA GENERATOR (Fallback when no API)
# =============================================================================
class DemoDataService:
    """Generate demo data for testing when API not available"""
    
    PRICE_RANGES = {
        "XAUUSD": {"base": 2650, "volatility": 30},
        "XAGUSD": {"base": 31.5, "volatility": 1.5},
        "BTCUSD": {"base": 87000, "volatility": 3000},
        "ETHUSD": {"base": 2050, "volatility": 150},
    }
    
    @staticmethod
    def generate(symbol, interval="1h", bars=500):
        """Generate realistic OHLCV data"""
        config = DemoDataService.PRICE_RANGES.get(symbol, {"base": 100, "volatility": 5})
        base = config["base"]
        vol = config["volatility"]
        
        # Time intervals
        interval_minutes = {
            "1min": 1, "5min": 5, "15min": 15, "30min": 30,
            "1h": 60, "4h": 240, "1day": 1440
        }
        minutes = interval_minutes.get(interval, 60)
        
        now = datetime.utcnow()
        dates = [now - timedelta(minutes=minutes * (bars - i)) for i in range(bars)]
        
        # Generate price with random walk
        np.random.seed(int(time.time()) % 1000)
        returns = np.random.normal(0, 0.001, bars)
        prices = [base]
        for r in returns[1:]:
            prices.append(prices[-1] * (1 + r))
        
        data = []
        for i in range(bars):
            p = prices[i]
            spread = vol * 0.01 * (1 + abs(np.random.normal(0, 1)))
            o = p + np.random.uniform(-spread, spread)
            h = max(o, p) + abs(np.random.normal(0, spread))
            l = min(o, p) - abs(np.random.normal(0, spread))
            c = p + np.random.uniform(-spread * 0.5, spread * 0.5)
            v = max(100, int(np.random.exponential(1000)))
            
            data.append({
                "datetime": dates[i],
                "open": round(o, 5),
                "high": round(h, 5),
                "low": round(l, 5),
                "close": round(c, 5),
                "tick_volume": v
            })
        
        df = pd.DataFrame(data)
        return df


# =============================================================================
# NEWS SERVICE (Free)
# =============================================================================
class NewsService:
    """Fetch news from free APIs"""
    
    @staticmethod
    def get_forex_news():
        """Ambil berita forex dari berbagai sumber gratis"""
        news_items = []
        
        # Try fetching from free APIs
        try:
            # Using forex factory or similar free sources
            # For now, return curated news
            url = "https://newsdata.io/api/1/latest?apikey=pub_&category=business&language=en&q=gold%20forex"
            # This is a demo - would use actual API in production
        except:
            pass
        
        # Return default news items if API fails
        if not news_items:
            now = datetime.utcnow()
            news_items = [
                {
                    "title": "Data pasar terkini",
                    "description": "Pantau pergerakan harga secara realtime melalui dashboard.",
                    "time": now.strftime("%Y-%m-%d %H:%M"),
                    "source": "System",
                    "sentiment": "neutral"
                }
            ]
        
        return news_items


# =============================================================================
# TRADING MEMORY (Learn from mistakes/victories)
# =============================================================================
class TradingMemory:
    """Persistent memory for trading decisions"""
    
    def __init__(self, data_dir="trading_memory"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        self.memories = self._load()
    
    def _load(self):
        path = os.path.join(self.data_dir, "memories.json")
        if os.path.exists(path):
            try:
                with open(path, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {"trades": [], "mistakes": [], "victories": [], "stats": {}}
    
    def _save(self):
        path = os.path.join(self.data_dir, "memories.json")
        try:
            with open(path, 'w') as f:
                json.dump(self.memories, f, indent=2, default=str)
        except:
            pass
    
    def record_signal(self, symbol, action, confidence, indicators, result=None):
        """Record signal for learning"""
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "symbol": symbol,
            "action": action,
            "confidence": confidence,
            "rsi": indicators.get("rsi", 0),
            "macd": indicators.get("macd", 0),
            "adx": indicators.get("adx", 0),
            "result": result
        }
        self.memories["trades"].append(entry)
        
        # Keep last 1000
        if len(self.memories["trades"]) > 1000:
            self.memories["trades"] = self.memories["trades"][-1000:]
        
        self._save()
    
    def record_outcome(self, symbol, was_correct):
        """Record if signal was correct"""
        if was_correct:
            self.memories["victories"].append({
                "timestamp": datetime.utcnow().isoformat(),
                "symbol": symbol
            })
        else:
            self.memories["mistakes"].append({
                "timestamp": datetime.utcnow().isoformat(),
                "symbol": symbol
            })
        
        # Update stats
        total = len(self.memories["victories"]) + len(self.memories["mistakes"])
        wins = len(self.memories["victories"])
        self.memories["stats"]["total_signals"] = total
        self.memories["stats"]["win_rate"] = round(wins / total * 100, 1) if total > 0 else 0
        self.memories["stats"]["total_wins"] = wins
        self.memories["stats"]["total_losses"] = len(self.memories["mistakes"])
        
        self._save()
    
    def get_stats(self):
        return self.memories.get("stats", {})
    
    def get_recent_trades(self, limit=20):
        return self.memories.get("trades", [])[-limit:]
    
    def should_avoid(self, indicators):
        """Check if current conditions match previous mistakes"""
        mistakes = self.memories.get("mistakes", [])
        if len(mistakes) < 3:
            return False, ""
        
        # Simple pattern matching (could be more sophisticated)
        recent_mistakes = mistakes[-10:]
        # For now, return False - ML models handle this better
        return False, ""
