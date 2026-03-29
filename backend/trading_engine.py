"""
LOOPEXDUM SIGNAL-FX - Advanced Trading Logic Machine
Engine Inti Signal Trading Forex
"""
import numpy as np
import pandas as pd
import warnings
from datetime import datetime

warnings.filterwarnings("ignore")
pd.options.mode.chained_assignment = None


def to_native(obj):
    """Convert numpy types to Python native types for JSON serialization"""
    if isinstance(obj, dict):
        return {k: to_native(v) for k, v in obj.items()}
    elif isinstance(obj, (list, tuple)):
        return [to_native(v) for v in obj]
    elif isinstance(obj, (np.integer,)):
        return int(obj)
    elif isinstance(obj, (np.floating,)):
        return float(obj)
    elif isinstance(obj, (np.bool_,)):
        return bool(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, (np.str_,)):
        return str(obj)
    return obj

# =============================================================================
# CANDLESTICK PATTERN RECOGNITION (13 Patterns)
# =============================================================================
class CandlePatternEngine:
    PATTERNS = {
        "DOJI": {"type": "neutral", "strength": 10, "desc": "Ketidakpastian pasar, body sangat kecil"},
        "HAMMER_BULL": {"type": "bullish", "strength": 45, "desc": "Hammer - sinyal pembalikan naik yang kuat"},
        "SHOOTING_STAR_BEAR": {"type": "bearish", "strength": 45, "desc": "Shooting Star - sinyal pembalikan turun"},
        "ENGULFING_BULL": {"type": "bullish", "strength": 55, "desc": "Bullish Engulfing - candle hijau menelan merah"},
        "ENGULFING_BEAR": {"type": "bearish", "strength": 55, "desc": "Bearish Engulfing - candle merah menelan hijau"},
        "3_SOLDIERS_BULL": {"type": "bullish", "strength": 65, "desc": "Three White Soldiers - tren naik kuat"},
        "3_CROWS_BEAR": {"type": "bearish", "strength": 65, "desc": "Three Black Crows - tren turun kuat"},
        "MORNING_STAR_BULL": {"type": "bullish", "strength": 70, "desc": "Morning Star - pembalikan naik signifikan"},
        "EVENING_STAR_BEAR": {"type": "bearish", "strength": 70, "desc": "Evening Star - pembalikan turun signifikan"},
        "PIERCING_BULL": {"type": "bullish", "strength": 60, "desc": "Piercing Line - sinyal bullish"},
        "DARK_CLOUD_BEAR": {"type": "bearish", "strength": 60, "desc": "Dark Cloud Cover - sinyal bearish"},
        "HARAMI_BULL": {"type": "bullish", "strength": 40, "desc": "Bullish Harami - inside bar bullish"},
        "HARAMI_BEAR": {"type": "bearish", "strength": 40, "desc": "Bearish Harami - inside bar bearish"},
        "DRAGONFLY_DOJI_BULL": {"type": "bullish", "strength": 50, "desc": "Dragonfly Doji - sinyal reversal bullish"},
        "GRAVESTONE_DOJI_BEAR": {"type": "bearish", "strength": 50, "desc": "Gravestone Doji - sinyal reversal bearish"},
        "TWEEZER_TOP_BEAR": {"type": "bearish", "strength": 55, "desc": "Tweezer Top - double top kecil bearish"},
        "TWEEZER_BOTTOM_BULL": {"type": "bullish", "strength": 55, "desc": "Tweezer Bottom - double bottom kecil bullish"},
    }

    @staticmethod
    def identify_all(df):
        """Identifikasi semua pola candle dan kembalikan list"""
        if len(df) < 5:
            return [("NONE", 0.0, "Data tidak cukup")]
        
        patterns_found = []
        c = df.iloc[-1]
        p = df.iloc[-2]
        pp = df.iloc[-3]
        
        body = abs(c['close'] - c['open'])
        range_ = c['high'] - c['low']
        upper_wick = c['high'] - max(c['close'], c['open'])
        lower_wick = min(c['close'], c['open']) - c['low']
        avg_body = (abs(p['close'] - p['open']) + abs(pp['close'] - pp['open'])) / 2
        
        if avg_body == 0:
            avg_body = 0.0001
        if range_ == 0:
            range_ = 0.0001
        if body == 0:
            body = 0.00001

        # 1. DOJI
        if body <= (range_ * 0.1) and range_ > (avg_body * 0.5):
            # Check sub-types
            if lower_wick > (range_ * 0.6) and upper_wick < (range_ * 0.1):
                patterns_found.append(("DRAGONFLY_DOJI_BULL", 50.0, "Dragonfly Doji terdeteksi"))
            elif upper_wick > (range_ * 0.6) and lower_wick < (range_ * 0.1):
                patterns_found.append(("GRAVESTONE_DOJI_BEAR", 50.0, "Gravestone Doji terdeteksi"))
            else:
                patterns_found.append(("DOJI", 10.0, "Doji standar terdeteksi"))
        
        # 2. HAMMER
        if lower_wick > (body * 2.5) and upper_wick < (body * 0.3):
            patterns_found.append(("HAMMER_BULL", 45.0, "Hammer bullish terdeteksi"))
        
        # 3. SHOOTING STAR
        if upper_wick > (body * 2.5) and lower_wick < (body * 0.3):
            patterns_found.append(("SHOOTING_STAR_BEAR", 45.0, "Shooting Star bearish terdeteksi"))
        
        # 4. BULLISH ENGULFING
        if c['close'] > c['open'] and p['close'] < p['open']:
            if c['close'] > p['open'] and c['open'] < p['close']:
                patterns_found.append(("ENGULFING_BULL", 55.0, "Bullish Engulfing terdeteksi"))
        
        # 5. BEARISH ENGULFING
        if c['close'] < c['open'] and p['close'] > p['open']:
            if c['close'] < p['open'] and c['open'] > p['close']:
                patterns_found.append(("ENGULFING_BEAR", 55.0, "Bearish Engulfing terdeteksi"))
        
        # 6. THREE WHITE SOLDIERS
        if (c['close'] > p['close'] > pp['close']) and (c['close'] > c['open']) and (p['close'] > p['open']):
            patterns_found.append(("3_SOLDIERS_BULL", 65.0, "Three White Soldiers terdeteksi"))
        
        # 7. THREE BLACK CROWS
        if (c['close'] < p['close'] < pp['close']) and (c['close'] < c['open']) and (p['close'] < p['open']):
            patterns_found.append(("3_CROWS_BEAR", 65.0, "Three Black Crows terdeteksi"))
        
        # 8. MORNING STAR
        if (pp['close'] < pp['open']) and \
           (abs(p['close'] - p['open']) < (avg_body * 0.5)) and \
           (c['close'] > c['open']) and \
           (c['close'] > (pp['close'] + (abs(pp['open'] - pp['close']) * 0.5))):
            patterns_found.append(("MORNING_STAR_BULL", 70.0, "Morning Star bullish terdeteksi"))
        
        # 9. EVENING STAR
        if (pp['close'] > pp['open']) and \
           (abs(p['close'] - p['open']) < (avg_body * 0.5)) and \
           (c['close'] < c['open']) and \
           (c['close'] < (pp['close'] - (abs(pp['open'] - pp['close']) * 0.5))):
            patterns_found.append(("EVENING_STAR_BEAR", 70.0, "Evening Star bearish terdeteksi"))
        
        # 10. PIERCING LINE
        if (p['close'] < p['open']) and (c['close'] > c['open']) and \
           (c['open'] < p['close']) and \
           (c['close'] > (p['close'] + (abs(p['open'] - p['close']) * 0.5))) and \
           (c['close'] < p['open']):
            patterns_found.append(("PIERCING_BULL", 60.0, "Piercing Line bullish terdeteksi"))
        
        # 11. DARK CLOUD COVER
        if (p['close'] > p['open']) and (c['close'] < c['open']) and \
           (c['open'] > p['close']) and \
           (c['close'] < (p['close'] - (abs(p['open'] - p['close']) * 0.5))) and \
           (c['close'] > p['open']):
            patterns_found.append(("DARK_CLOUD_BEAR", 60.0, "Dark Cloud Cover bearish terdeteksi"))
        
        # 12. HARAMI BULL
        if (p['close'] < p['open']) and (c['close'] > c['open']) and \
           (c['high'] < p['open']) and (c['low'] > p['close']):
            patterns_found.append(("HARAMI_BULL", 40.0, "Bullish Harami terdeteksi"))
        
        # 13. HARAMI BEAR
        if (p['close'] > p['open']) and (c['close'] < c['open']) and \
           (c['high'] < p['close']) and (c['low'] > p['open']):
            patterns_found.append(("HARAMI_BEAR", 40.0, "Bearish Harami terdeteksi"))
        
        # 14. TWEEZER TOP
        if abs(c['high'] - p['high']) < (range_ * 0.05) and c['close'] < c['open'] and p['close'] > p['open']:
            patterns_found.append(("TWEEZER_TOP_BEAR", 55.0, "Tweezer Top bearish terdeteksi"))
        
        # 15. TWEEZER BOTTOM
        if abs(c['low'] - p['low']) < (range_ * 0.05) and c['close'] > c['open'] and p['close'] < p['open']:
            patterns_found.append(("TWEEZER_BOTTOM_BULL", 55.0, "Tweezer Bottom bullish terdeteksi"))
        
        if not patterns_found:
            patterns_found.append(("NONE", 0.0, "Tidak ada pola candle terdeteksi"))
        
        return patterns_found


# =============================================================================
# TECHNICAL INDICATORS CALCULATOR
# =============================================================================
class TechnicalEngine:
    @staticmethod
    def calculate_all(df):
        """Hitung semua indikator teknikal"""
        if len(df) < 5:
            return df
        
        df = df.copy()
        
        # Moving Averages
        df['sma20'] = df['close'].rolling(20).mean()
        df['sma50'] = df['close'].rolling(50).mean()
        df['sma200'] = df['close'].rolling(200).mean()
        df['ema9'] = df['close'].ewm(span=9, adjust=False).mean()
        df['ema21'] = df['close'].ewm(span=21, adjust=False).mean()
        df['ema50'] = df['close'].ewm(span=50, adjust=False).mean()
        
        # Distance from MAs
        if df['sma20'].iloc[-1] and df['sma20'].iloc[-1] != 0:
            df['dist_sma20'] = (df['close'] - df['sma20']) / df['sma20']
        else:
            df['dist_sma20'] = 0
        
        df['ema_slope'] = df['ema50'].diff()
        df['ema_slope_norm'] = df['ema_slope'] / df['close']
        
        # Bollinger Bands
        df['std20'] = df['close'].rolling(20).std()
        df['bb_upper'] = df['sma20'] + (2 * df['std20'])
        df['bb_lower'] = df['sma20'] - (2 * df['std20'])
        df['bb_width'] = (df['bb_upper'] - df['bb_lower']) / df['sma20'].replace(0, 0.0001)
        df['bb_pct'] = (df['close'] - df['bb_lower']) / (df['bb_upper'] - df['bb_lower']).replace(0, 0.0001)
        
        # ATR
        df['tr'] = np.maximum(
            (df['high'] - df['low']),
            np.maximum(
                abs(df['high'] - df['close'].shift(1)),
                abs(df['low'] - df['close'].shift(1))
            )
        )
        df['atr'] = df['tr'].rolling(14).mean()
        df['atr_pct'] = df['atr'] / df['close']
        
        # MACD
        exp12 = df['close'].ewm(span=12, adjust=False).mean()
        exp26 = df['close'].ewm(span=26, adjust=False).mean()
        df['macd'] = exp12 - exp26
        df['macd_signal'] = df['macd'].ewm(span=9, adjust=False).mean()
        df['macd_hist'] = df['macd'] - df['macd_signal']
        df['macd_norm'] = df['macd'] / df['close']
        
        # RSI
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain / loss.replace(0, 0.0001)
        df['rsi'] = 100 - (100 / (1 + rs))
        df['rsi_slope'] = df['rsi'].diff()
        
        # ADX (simplified)
        df['adx'] = (abs(df['high'] - df['low']) / df['atr'].replace(0, 0.0001)).rolling(14).mean() * 100
        df['adx_slope'] = df['adx'].diff()
        
        # Stochastic
        low_min = df['low'].rolling(14).min()
        high_max = df['high'].rolling(14).max()
        df['stoch_k'] = 100 * (df['close'] - low_min) / (high_max - low_min).replace(0, 0.0001)
        df['stoch_d'] = df['stoch_k'].rolling(3).mean()
        
        # CCI
        df['tp'] = (df['high'] + df['low'] + df['close']) / 3
        df['cci'] = (df['tp'] - df['tp'].rolling(20).mean()) / (0.015 * df['tp'].rolling(20).std().replace(0, 0.0001))
        
        # Williams %R
        df['williams'] = -100 * ((high_max - df['close']) / (high_max - low_min).replace(0, 0.0001))
        
        # ROC
        df['roc'] = df['close'].pct_change(periods=9) * 100
        
        # Volume indicators
        vol_col = 'volume' if 'volume' in df.columns else 'tick_volume'
        if vol_col in df.columns:
            df['tick_volume'] = df[vol_col]
            df['tick_volume_pct'] = df['tick_volume'] / df['tick_volume'].rolling(20).mean().replace(0, 1)
        else:
            df['tick_volume'] = 1
            df['tick_volume_pct'] = 1.0
        
        # VWAP
        if 'tick_volume' in df.columns:
            df['vwap'] = (df['tp'] * df['tick_volume']).cumsum() / df['tick_volume'].cumsum().replace(0, 1)
        
        # Choppiness Index
        try:
            high_range = df['high'].rolling(14).max() - df['low'].rolling(14).min()
            df['chop'] = 100 * np.log10(df['atr'].rolling(14).sum() / high_range.replace(0, 0.0001)) / np.log10(14)
        except:
            df['chop'] = 50
        
        # Hurst Lag
        std20 = df['close'].rolling(20).std()
        std10 = df['close'].rolling(10).std()
        df['hurst_lag'] = std20 / std10.replace(0, 0.0001)
        
        # Kaufman Efficiency Ratio
        direction = df['close'].diff(10).abs()
        volatility = df['close'].diff().abs().rolling(10).sum()
        df['ker'] = direction / volatility.replace(0, 0.0001)
        
        # Psychological Distance
        df['psych_dist'] = (df['close'] % 5.0) / 5.0
        
        # Wick Ratio
        df['upper_wick'] = df['high'] - np.maximum(df['open'], df['close'])
        df['lower_wick'] = np.minimum(df['open'], df['close']) - df['low']
        df['wick_ratio'] = (df['upper_wick'] - df['lower_wick']) / df['atr'].replace(0, 0.0001)
        
        # Volume Force
        df['volume_force'] = (df['close'].diff() / df['atr'].replace(0, 0.0001)) * df['tick_volume_pct']
        
        # Volatility Expansion
        df['vol_expansion'] = df['atr'] / df['atr'].rolling(50).mean().replace(0, 0.0001)
        
        # FVG (Fair Value Gap)
        df['fvg_bull'] = (df['low'].shift(2) > df['high']) & (df['close'].shift(1) > df['open'].shift(1))
        df['fvg_bear'] = (df['high'].shift(2) < df['low']) & (df['close'].shift(1) < df['open'].shift(1))
        df['fvg_strength'] = 0.0
        df.loc[df['fvg_bull'] == True, 'fvg_strength'] = 1.0
        df.loc[df['fvg_bear'] == True, 'fvg_strength'] = -1.0
        
        # Williams Fractal
        df['fractal_buy'] = (df['close'] > df['high'].rolling(10).max().shift(1)).astype(int)
        df['fractal_sell'] = (df['close'] < df['low'].rolling(10).min().shift(1)).astype(int)
        
        # RSI Divergence
        df['rsi_div'] = 0
        bull_div = (df['close'] < df['low'].rolling(20).min().shift(1)) & (df['rsi'] > df['rsi'].rolling(20).min().shift(1))
        bear_div = (df['close'] > df['high'].rolling(20).max().shift(1)) & (df['rsi'] < df['rsi'].rolling(20).max().shift(1))
        df.loc[bull_div, 'rsi_div'] = 1
        df.loc[bear_div, 'rsi_div'] = -1
        
        # Supertrend (simplified)
        hl2 = (df['high'] + df['low']) / 2
        df['supertrend_upper'] = hl2 + (df['atr'] * 3)
        df['supertrend_lower'] = hl2 - (df['atr'] * 3)
        
        # Ichimoku (simplified)
        nine_period_high = df['high'].rolling(9).max()
        nine_period_low = df['low'].rolling(9).min()
        df['tenkan_sen'] = (nine_period_high + nine_period_low) / 2
        twenty_six_high = df['high'].rolling(26).max()
        twenty_six_low = df['low'].rolling(26).min()
        df['kijun_sen'] = (twenty_six_high + twenty_six_low) / 2
        df['senkou_a'] = ((df['tenkan_sen'] + df['kijun_sen']) / 2).shift(26)
        fifty_two_high = df['high'].rolling(52).max()
        fifty_two_low = df['low'].rolling(52).min()
        df['senkou_b'] = ((fifty_two_high + fifty_two_low) / 2).shift(26)
        
        # Pivot Points
        df['pivot'] = (df['high'].shift(1) + df['low'].shift(1) + df['close'].shift(1)) / 3
        df['r1'] = 2 * df['pivot'] - df['low'].shift(1)
        df['s1'] = 2 * df['pivot'] - df['high'].shift(1)
        df['r2'] = df['pivot'] + (df['high'].shift(1) - df['low'].shift(1))
        df['s2'] = df['pivot'] - (df['high'].shift(1) - df['low'].shift(1))
        
        # Clean
        df = df.replace([np.inf, -np.inf], np.nan)
        df = df.ffill().bfill()
        
        return df


# =============================================================================
# QUANTUM PHYSICS ENGINE (Hurst + Entropy)
# =============================================================================
class QuantumEngine:
    @staticmethod
    def calculate_hurst(series):
        try:
            lags = range(2, 20)
            tau = [np.sqrt(np.std(np.subtract(series[lag:], series[:-lag]))) for lag in lags]
            poly = np.polyfit(np.log(list(lags)), np.log(tau), 1)
            hurst = poly[0] * 2.0
            return hurst if not np.isnan(hurst) else 0.5
        except:
            return 0.5

    @staticmethod
    def calculate_entropy(series):
        try:
            hist, _ = np.histogram(series, bins=20, density=False)
            total = np.sum(hist)
            if total == 0:
                return 0.0
            probs = hist / total
            probs = probs[probs > 0]
            entropy = -np.sum(probs * np.log(probs))
            return entropy if not (np.isnan(entropy) or np.isinf(entropy)) else 0.0
        except:
            return 0.0

    @staticmethod
    def analyze(df):
        if len(df) < 100:
            return {"hurst": 0.5, "entropy": 0.0, "state": "DATA_KURANG", "confidence": 0, "detail": ""}
        
        close = df['close'].values
        hurst = QuantumEngine.calculate_hurst(np.log(close + 0.000001))
        returns = df['close'].pct_change().dropna().values
        entropy = QuantumEngine.calculate_entropy(returns)
        
        ma50 = df['close'].rolling(50).mean().iloc[-1] if len(df) > 50 else close[-1]
        price = close[-1]
        
        conf = 0.0
        state = "CHAOS"
        detail = ""
        
        is_stable = entropy < 2.0 and hurst > 0.55
        
        if is_stable:
            if price > ma50:
                state = "QUANTUM_BUY"
                conf = min(90 + ((0.8 - entropy) * 10), 100)
                detail = f"Hurst tinggi ({hurst:.2f}), tren naik persisten"
            elif price < ma50:
                state = "QUANTUM_SELL"
                conf = min(90 + ((0.8 - entropy) * 10), 100)
                detail = f"Hurst tinggi ({hurst:.2f}), tren turun persisten"
            else:
                state = "TREN_TERATUR"
                conf = 60
        elif hurst > 0.65:
            state = "TREN_KUAT"
            conf = 65
            detail = f"Hurst sangat tinggi ({hurst:.2f})"
        elif hurst < 0.4:
            state = "MEAN_REVERSION"
            conf = min(50 + ((0.4 - hurst) * 100), 100)
            detail = f"Mean reversion terdeteksi ({hurst:.2f})"
        else:
            if entropy > 2.5:
                state = "NOISE_TINGGI"
                conf = 10
                detail = "Entropy tinggi, pasar acak"
            else:
                state = "RANDOM_WALK"
                conf = 30
        
        return {
            "hurst": round(float(hurst), 4),
            "entropy": round(float(entropy), 4),
            "state": state,
            "confidence": round(float(conf), 1),
            "detail": detail
        }


# =============================================================================
# SIGNAL GENERATOR - MULTI TIMEFRAME MULTI STYLE
# =============================================================================
class SignalGenerator:
    STYLES = {
        "scalping": {
            "min_confidence": 70,
            "atr_multiplier_sl": 1.5,
            "atr_multiplier_tp": 2.0,
            "lookback_bars": 50,
            "timeframes": ["1min", "5min", "15min"],
            "label": "Scalping"
        },
        "intraday": {
            "min_confidence": 65,
            "atr_multiplier_sl": 2.5,
            "atr_multiplier_tp": 4.0,
            "lookback_bars": 100,
            "timeframes": ["15min", "30min", "1h"],
            "label": "Intraday"
        },
        "swing": {
            "min_confidence": 60,
            "atr_multiplier_sl": 3.5,
            "atr_multiplier_tp": 7.0,
            "lookback_bars": 200,
            "timeframes": ["1h", "4h", "1day"],
            "label": "Swing"
        }
    }
    
    @staticmethod
    def get_session():
        hour = datetime.utcnow().hour
        if 13 <= hour <= 17:
            return "OVERLAP (Volume Tinggi)"
        elif 8 <= hour < 13:
            return "LONDON"
        elif 17 < hour <= 21:
            return "NEW YORK"
        else:
            return "ASIA"
    
    @staticmethod
    def generate(df, style="intraday", quantum_data=None, candle_patterns=None):
        """Generate trading signal dengan penalaran lengkap"""
        if df is None or len(df) < 50:
            return {
                "action": "HOLD",
                "confidence": 0,
                "reasoning": "Data tidak cukup untuk analisis",
                "details": {}
            }
        
        config = SignalGenerator.STYLES.get(style, SignalGenerator.STYLES["intraday"])
        curr = df.iloc[-1]
        score = 0
        reasons = []
        warnings_list = []
        
        # === 1. TREND ANALYSIS ===
        golden_cross = False
        death_cross = False
        if 'ema50' in df.columns and 'sma200' in df.columns:
            ema50_val = curr.get('ema50', 0)
            sma200_val = curr.get('sma200', 0)
            if ema50_val > 0 and sma200_val > 0:
                golden_cross = ema50_val > sma200_val
                death_cross = ema50_val < sma200_val
        
        if golden_cross:
            score += 20
            reasons.append("Golden Cross (EMA50 > SMA200) - Tren Bullish")
        elif death_cross:
            score -= 20
            reasons.append("Death Cross (EMA50 < SMA200) - Tren Bearish")
        
        # === 2. RSI ANALYSIS ===
        rsi = curr.get('rsi', 50)
        if rsi > 70:
            score -= 15
            reasons.append(f"RSI Overbought ({rsi:.1f}) - Potensi koreksi turun")
        elif rsi < 30:
            score += 15
            reasons.append(f"RSI Oversold ({rsi:.1f}) - Potensi rebound naik")
        elif rsi > 50:
            score += 5
            reasons.append(f"RSI Bullish Zone ({rsi:.1f})")
        else:
            score -= 5
            reasons.append(f"RSI Bearish Zone ({rsi:.1f})")
        
        # === 3. MACD ANALYSIS ===
        macd = curr.get('macd', 0)
        macd_hist = curr.get('macd_hist', 0)
        if macd > 0 and macd_hist > 0:
            score += 15
            reasons.append("MACD Bullish + Histogram Positif")
        elif macd < 0 and macd_hist < 0:
            score -= 15
            reasons.append("MACD Bearish + Histogram Negatif")
        elif macd_hist > 0:
            score += 5
            reasons.append("MACD Histogram mulai positif")
        elif macd_hist < 0:
            score -= 5
            reasons.append("MACD Histogram mulai negatif")
        
        # === 4. ADX + REGIME ===
        adx = curr.get('adx', 0)
        regime = "Range"
        bb_width = curr.get('bb_width', 0)
        vol_exp = curr.get('vol_expansion', 1)
        
        if bb_width < 0.002:
            regime = "Squeeze"
        elif vol_exp > 2.0:
            regime = "Volatilitas Tinggi"
        elif adx > 25:
            regime = "Trending"
        
        if regime == "Trending":
            score_mult = 1.3 if style == "swing" else 1.1
            if score > 0:
                score = int(score * score_mult)
            elif score < 0:
                score = int(score * score_mult)
            reasons.append(f"Regime: {regime} (ADX={adx:.1f}) - Sinyal diperkuat")
        elif regime == "Squeeze":
            reasons.append(f"Regime: {regime} - BB menyempit, breakout akan datang")
            warnings_list.append("Pasar dalam squeeze, tunggu breakout")
        
        # === 5. STOCHASTIC ===
        stoch_k = curr.get('stoch_k', 50)
        stoch_d = curr.get('stoch_d', 50)
        if stoch_k < 20 and stoch_d < 20:
            score += 10
            reasons.append(f"Stochastic Oversold ({stoch_k:.0f}/{stoch_d:.0f})")
        elif stoch_k > 80 and stoch_d > 80:
            score -= 10
            reasons.append(f"Stochastic Overbought ({stoch_k:.0f}/{stoch_d:.0f})")
        
        # === 6. CANDLESTICK PATTERNS ===
        if candle_patterns:
            for pat_name, pat_strength, pat_desc in candle_patterns:
                if pat_name == "NONE":
                    continue
                if "BULL" in pat_name or "SOLDIERS" in pat_name:
                    score += int(pat_strength * 0.8)
                    reasons.append(f"Pola Candle: {pat_name} (+{pat_strength:.0f})")
                elif "BEAR" in pat_name or "CROWS" in pat_name:
                    score -= int(pat_strength * 0.8)
                    reasons.append(f"Pola Candle: {pat_name} (-{pat_strength:.0f})")
                elif pat_name == "DOJI":
                    warnings_list.append("Doji terdeteksi - ketidakpastian pasar")
        
        # === 7. QUANTUM PHYSICS ===
        if quantum_data:
            q_state = quantum_data.get('state', '')
            if q_state == "QUANTUM_BUY":
                score += 30
                reasons.append(f"Quantum Buy Signal (Hurst={quantum_data['hurst']:.2f})")
            elif q_state == "QUANTUM_SELL":
                score -= 30
                reasons.append(f"Quantum Sell Signal (Hurst={quantum_data['hurst']:.2f})")
            elif q_state == "NOISE_TINGGI":
                score = int(score * 0.5)
                warnings_list.append("Quantum: Noise tinggi, sinyal dilemahkan")
            elif q_state == "TREN_KUAT":
                if score > 0:
                    score += 15
                else:
                    score -= 15
                reasons.append(f"Quantum: Tren kuat terdeteksi")
        
        # === 8. SUPPORT/RESISTANCE ===
        pivot = curr.get('pivot', 0)
        r1 = curr.get('r1', 0)
        s1 = curr.get('s1', 0)
        price = curr['close']
        
        if pivot > 0:
            if price > pivot and price < r1:
                reasons.append(f"Harga di atas Pivot ({pivot:.2f}), menuju R1 ({r1:.2f})")
            elif price < pivot and price > s1:
                reasons.append(f"Harga di bawah Pivot ({pivot:.2f}), menuju S1 ({s1:.2f})")
        
        # === 9. ICHIMOKU ===
        if 'senkou_a' in df.columns and not pd.isna(curr.get('senkou_a')):
            if price > curr['senkou_a'] and price > curr.get('senkou_b', 0):
                score += 10
                reasons.append("Di atas Ichimoku Cloud - Bullish")
            elif price < curr['senkou_a'] and price < curr.get('senkou_b', price):
                score -= 10
                reasons.append("Di bawah Ichimoku Cloud - Bearish")
        
        # === 10. RSI DIVERGENCE ===
        rsi_div = curr.get('rsi_div', 0)
        if rsi_div == 1:
            score += 25
            reasons.append("Bullish Divergence RSI terdeteksi - Pembalikan naik")
        elif rsi_div == -1:
            score -= 25
            reasons.append("Bearish Divergence RSI terdeteksi - Pembalikan turun")
        
        # === 11. FVG & FRACTAL ===
        fvg = curr.get('fvg_strength', 0)
        if fvg > 0:
            score += 10
            reasons.append("Fair Value Gap Bullish terdeteksi")
        elif fvg < 0:
            score -= 10
            reasons.append("Fair Value Gap Bearish terdeteksi")
        
        # === 12. EARLY REVERSAL DETECTION ===
        if curr.get('bb_upper') and price > curr['bb_upper'] and rsi > 70:
            if candle_patterns:
                bear_candle = any("BEAR" in p[0] or "SHOOTING" in p[0] for p in candle_patterns)
                if bear_candle:
                    score -= 40
                    reasons.append("PERINGATAN: Sinyal pembalikan bearish dini - BB pierce + RSI overbought + candle bearish")
                else:
                    score -= 15
                    warnings_list.append("Harga di atas BB Upper + RSI overbought - potensi fakeout")
        
        if curr.get('bb_lower') and price < curr['bb_lower'] and rsi < 30:
            if candle_patterns:
                bull_candle = any("BULL" in p[0] or "HAMMER" in p[0] for p in candle_patterns)
                if bull_candle:
                    score += 40
                    reasons.append("Sinyal pembalikan bullish dini - BB pierce + RSI oversold + candle bullish")
                else:
                    score += 15
                    reasons.append("Harga di bawah BB Lower + RSI oversold")
        
        # === FINAL DECISION ===
        confidence = min(abs(score), 100)
        action = "HOLD"
        
        if confidence >= config["min_confidence"]:
            if score > 0:
                action = "BUY"
            else:
                action = "SELL"
        
        # Calculate SL/TP
        atr = curr.get('atr', 0)
        sl = tp = rr = 0
        
        if action != "HOLD" and atr > 0:
            if action == "BUY":
                sl = price - (atr * config["atr_multiplier_sl"])
                tp = price + (atr * config["atr_multiplier_tp"])
            else:
                sl = price + (atr * config["atr_multiplier_sl"])
                tp = price - (atr * config["atr_multiplier_tp"])
            
            risk = abs(price - sl)
            reward = abs(tp - price)
            rr = reward / risk if risk > 0 else 0
        
        session = SignalGenerator.get_session()
        
        # Build reasoning text
        reasoning = f"📊 Analisis {config['label']} untuk harga {price:.2f}\n"
        reasoning += f"⏰ Sesi: {session}\n"
        reasoning += f"📈 Regime: {regime}\n\n"
        reasoning += "🔍 Alasan Signal:\n"
        for i, r in enumerate(reasons, 1):
            reasoning += f"  {i}. {r}\n"
        
        if warnings_list:
            reasoning += "\n⚠️ Peringatan:\n"
            for w in warnings_list:
                reasoning += f"  • {w}\n"
        
        reasoning += f"\n{'='*40}\n"
        reasoning += f"Skor Total: {score} | Kepercayaan: {confidence}%\n"
        reasoning += f"Aksi: {action}"
        
        if action != "HOLD":
            reasoning += f" | SL: {sl:.2f} | TP: {tp:.2f} | R:R = 1:{rr:.1f}"
        
        result = {
            "action": action,
            "confidence": round(confidence, 1),
            "score": score,
            "reasoning": reasoning,
            "reasons": reasons,
            "warnings": warnings_list,
            "regime": regime,
            "session": session,
            "style": style,
            "entry": round(float(price), 5),
            "sl": round(float(sl), 5) if sl else 0,
            "tp": round(float(tp), 5) if tp else 0,
            "rr": round(float(rr), 2) if rr else 0,
            "indicators": {
                "rsi": round(float(rsi), 1),
                "macd": round(float(macd), 5),
                "macd_hist": round(float(macd_hist), 5),
                "adx": round(float(adx), 1),
                "stoch_k": round(float(stoch_k), 1),
                "stoch_d": round(float(stoch_d), 1),
                "bb_width": round(float(bb_width), 5),
                "atr": round(float(atr), 5),
                "vol_expansion": round(float(vol_exp), 2),
                "ema50": round(float(curr.get('ema50', 0)), 5),
                "sma200": round(float(curr.get('sma200', 0)), 5),
            },
            "quantum": quantum_data or {},
            "candle_patterns": [{"name": str(p[0]), "strength": float(p[1]), "desc": str(p[2])} for p in (candle_patterns or [])],
            "golden_cross": bool(golden_cross),
            "death_cross": bool(death_cross),
            "details": {
                "pivot": round(float(pivot), 2),
                "r1": round(float(r1), 2),
                "s1": round(float(s1), 2),
            }
        }
        
        return to_native(result)
