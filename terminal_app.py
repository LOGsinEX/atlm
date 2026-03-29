#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║         LOOPEXDUM ATLM v2.0 - Terminal Edition              ║
║         Advanced Trading Logic Machine                       ║
║         Signal Trading Forex - Versi Terminal               ║
╚══════════════════════════════════════════════════════════════╝

Jalankan: python3 terminal_app.py
"""
import os
import sys
import time
import json
from datetime import datetime

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from trading_engine import TechnicalEngine, CandlePatternEngine, QuantumEngine, SignalGenerator
from data_service import TwelveDataService, DeepSeekService, DemoDataService, TradingMemory

# =============================================================================
# COLORS
# =============================================================================
class C:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print(f"""{C.GREEN}{C.BOLD}
╔══════════════════════════════════════════════════════════════╗
║  {C.CYAN}██╗      ██████╗  ██████╗ ██████╗ ███████╗██╗  ██╗{C.GREEN}        ║
║  {C.CYAN}██║     ██╔═══██╗██╔═══██╗██╔══██╗██╔════╝╚██╗██╔╝{C.GREEN}        ║
║  {C.CYAN}██║     ██║   ██║██║   ██║██████╔╝█████╗   ╚███╔╝ {C.GREEN}        ║
║  {C.CYAN}██║     ██║   ██║██║   ██║██╔═══╝ ██╔══╝   ██╔██╗ {C.GREEN}        ║
║  {C.CYAN}███████╗╚██████╔╝╚██████╔╝██║     ███████╗██╔╝ ██╗{C.GREEN}        ║
║  {C.CYAN}╚══════╝ ╚═════╝  ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═╝{C.GREEN}       ║
║                                                              ║
║  {C.YELLOW}ATLM v2.0 - Advanced Trading Logic Machine{C.GREEN}               ║
║  {C.DIM}Signal Trading Forex - Terminal Edition{C.GREEN}{C.BOLD}                 ║
╚══════════════════════════════════════════════════════════════╝{C.RESET}
    """)

def print_separator(char='═', length=62):
    print(f"{C.DIM}{'':>2}{char * length}{C.RESET}")

def print_signal_box(symbol, signal_data, quantum_data, candle_patterns):
    action = signal_data.get('action', 'HOLD')
    conf = signal_data.get('confidence', 0)
    
    if action == 'BUY':
        color = C.GREEN
        icon = '▲'
        bg = C.BG_GREEN
        label = 'BELI / LONG'
    elif action == 'SELL':
        color = C.RED
        icon = '▼'
        bg = C.BG_RED
        label = 'JUAL / SHORT'
    else:
        color = C.YELLOW
        icon = '■'
        bg = C.BG_YELLOW
        label = 'TUNGGU / HOLD'
    
    entry = signal_data.get('entry', 0)
    sl = signal_data.get('sl', 0)
    tp = signal_data.get('tp', 0)
    rr = signal_data.get('rr', 0)
    
    print(f"""
{C.BOLD}{'─'*62}
│ {C.CYAN}SIMBOL:{C.WHITE} {symbol:<12}{C.CYAN}│ WAKTU:{C.WHITE} {datetime.now().strftime('%H:%M:%S'):<10}{C.CYAN}│ SESI:{C.WHITE} {signal_data.get('session', '-'):<10}
{'─'*62}{C.RESET}
{C.BOLD}│{C.RESET}
{C.BOLD}│  {bg} {icon} {label} {C.RESET}  {color}{C.BOLD}Kepercayaan: {conf}%{C.RESET}
{C.BOLD}│{C.RESET}
{C.BOLD}│  {C.CYAN}Regime:{C.WHITE} {signal_data.get('regime', '-'):<20}{C.CYAN}Gaya:{C.WHITE} {signal_data.get('style', '-')}{C.RESET}""")
    
    if action != 'HOLD':
        print(f"""{C.BOLD}│{C.RESET}
{C.BOLD}│  {C.WHITE}Entry: {entry:<15.5f}{C.RESET}
{C.BOLD}│  {C.RED}SL:    {sl:<15.5f}  {C.DIM}(Stop Loss){C.RESET}
{C.BOLD}│  {C.GREEN}TP:    {tp:<15.5f}  {C.DIM}(Take Profit){C.RESET}
{C.BOLD}│  {C.YELLOW}R:R:   1:{rr:<13.1f}  {C.DIM}(Risk:Reward){C.RESET}""")
    
    # Confidence bar
    bar_len = 40
    filled = int((conf / 100) * bar_len)
    bar = f"{'█' * filled}{'░' * (bar_len - filled)}"
    print(f"""{C.BOLD}│{C.RESET}
{C.BOLD}│  {C.DIM}Kepercayaan:{C.RESET} {color}{bar}{C.RESET} {color}{conf}%{C.RESET}""")
    
    print(f"{C.BOLD}│{C.RESET}")

def print_indicators(signal_data):
    ind = signal_data.get('indicators', {})
    print(f"""{C.BOLD}{'─'*62}
│ {C.YELLOW}📊 INDIKATOR TEKNIKAL{C.RESET}
{C.BOLD}{'─'*62}{C.RESET}""")
    
    rsi = ind.get('rsi', 0)
    rsi_color = C.GREEN if rsi < 30 else C.RED if rsi > 70 else C.WHITE
    
    adx = ind.get('adx', 0)
    adx_color = C.GREEN if adx > 25 else C.YELLOW
    
    print(f"""│  {C.CYAN}RSI:{rsi_color}     {rsi:<8.1f}  {C.DIM}{'Oversold' if rsi < 30 else 'Overbought' if rsi > 70 else 'Netral'}{C.RESET}
│  {C.CYAN}ADX:{adx_color}     {adx:<8.1f}  {C.DIM}{'Trending' if adx > 25 else 'Range'}{C.RESET}
│  {C.CYAN}MACD:{C.WHITE}    {ind.get('macd', 0):<10.5f} {C.DIM}Hist: {ind.get('macd_hist', 0):.5f}{C.RESET}
│  {C.CYAN}Stoch:{C.WHITE}   K={ind.get('stoch_k', 0):.1f} D={ind.get('stoch_d', 0):.1f}{C.RESET}
│  {C.CYAN}ATR:{C.WHITE}     {ind.get('atr', 0):<10.5f}{C.RESET}
│  {C.CYAN}BB W:{C.WHITE}    {ind.get('bb_width', 0):<10.5f}{C.RESET}
│  {C.CYAN}EMA50:{C.WHITE}   {ind.get('ema50', 0):<12.5f}{C.RESET}
│  {C.CYAN}SMA200:{C.WHITE}  {ind.get('sma200', 0):<12.5f}{C.RESET}
│  {C.CYAN}Vol:{C.WHITE}     {ind.get('vol_expansion', 0):.2f}x{C.RESET}""")
    
    gc = signal_data.get('golden_cross', False)
    dc = signal_data.get('death_cross', False)
    if gc:
        print(f"│  {C.GREEN}✨ GOLDEN CROSS aktif{C.RESET}")
    elif dc:
        print(f"│  {C.RED}💀 DEATH CROSS aktif{C.RESET}")

def print_quantum(quantum_data):
    print(f"""{C.BOLD}{'─'*62}
│ {C.MAGENTA}🔬 QUANTUM PHYSICS ENGINE{C.RESET}
{C.BOLD}{'─'*62}{C.RESET}""")
    
    state = quantum_data.get('state', 'N/A')
    state_color = C.GREEN if 'BUY' in state else C.RED if 'SELL' in state else C.YELLOW
    
    print(f"""│  {C.CYAN}State:{state_color}     {state}{C.RESET}
│  {C.CYAN}Hurst:{C.WHITE}     {quantum_data.get('hurst', 0):.4f}  {C.DIM}(Persistence){C.RESET}
│  {C.CYAN}Entropy:{C.WHITE}   {quantum_data.get('entropy', 0):.4f}  {C.DIM}(Chaos){C.RESET}
│  {C.CYAN}Konf:{C.WHITE}      {quantum_data.get('confidence', 0):.1f}%{C.RESET}""")
    
    if quantum_data.get('detail'):
        print(f"│  {C.DIM}{quantum_data['detail']}{C.RESET}")

def print_candle_patterns(patterns):
    print(f"""{C.BOLD}{'─'*62}
│ {C.YELLOW}🕯️ POLA CANDLESTICK{C.RESET}
{C.BOLD}{'─'*62}{C.RESET}""")
    
    for name, strength, desc in patterns:
        if name == 'NONE':
            print(f"│  {C.DIM}Tidak ada pola terdeteksi{C.RESET}")
            continue
        
        color = C.GREEN if 'BULL' in name else C.RED if 'BEAR' in name else C.YELLOW
        bar_len = 20
        filled = int((strength / 100) * bar_len)
        bar = f"{'█' * filled}{'░' * (bar_len - filled)}"
        print(f"│  {color}{name:<25} {bar} {strength:.0f}%{C.RESET}")
        print(f"│  {C.DIM}  └─ {desc}{C.RESET}")

def print_reasons(signal_data):
    print(f"""{C.BOLD}{'─'*62}
│ {C.CYAN}🔍 ALASAN SIGNAL{C.RESET}
{C.BOLD}{'─'*62}{C.RESET}""")
    
    for i, reason in enumerate(signal_data.get('reasons', []), 1):
        if 'Bullish' in reason or 'naik' in reason or 'Oversold' in reason:
            color = C.GREEN
        elif 'Bearish' in reason or 'turun' in reason or 'Overbought' in reason:
            color = C.RED
        else:
            color = C.WHITE
        print(f"│  {C.DIM}{i:2}.{C.RESET} {color}{reason}{C.RESET}")
    
    warnings = signal_data.get('warnings', [])
    if warnings:
        print(f"│")
        print(f"│  {C.YELLOW}⚠️ PERINGATAN:{C.RESET}")
        for w in warnings:
            print(f"│  {C.YELLOW}  • {w}{C.RESET}")

def print_mini_chart(prices, width=50, height=12):
    """Simple ASCII chart"""
    if len(prices) < 5:
        return
    
    recent = prices[-width:] if len(prices) > width else prices
    min_p = min(recent)
    max_p = max(recent)
    range_p = max_p - min_p
    if range_p == 0:
        range_p = 1
    
    print(f"""{C.BOLD}{'─'*62}
│ {C.CYAN}📈 GRAFIK HARGA (Terakhir {len(recent)} bar){C.RESET}
{C.BOLD}{'─'*62}{C.RESET}""")
    
    for row in range(height, -1, -1):
        threshold = min_p + (range_p * row / height)
        line = "│  "
        
        if row == height:
            line += f"{C.DIM}{max_p:>10.2f}{C.RESET} │"
        elif row == 0:
            line += f"{C.DIM}{min_p:>10.2f}{C.RESET} │"
        else:
            line += f"{'':>10} │"
        
        for i, p in enumerate(recent):
            normalized = (p - min_p) / range_p * height
            if abs(normalized - row) < 0.5:
                # Check if up or down
                if i > 0 and p >= recent[i-1]:
                    line += f"{C.GREEN}●{C.RESET}"
                else:
                    line += f"{C.RED}●{C.RESET}"
            elif normalized > row:
                line += f"{C.DIM}│{C.RESET}"
            else:
                line += " "
        
        print(line)
    
    print(f"│  {'':>10} └{'─' * len(recent)}")

def analyze_symbol(symbol, timeframe, style, twelve_data, memory):
    """Analisis satu simbol"""
    # Get data
    df = twelve_data.fetch_time_series(symbol, timeframe, 500)
    if df is None:
        df = DemoDataService.generate(symbol, timeframe, 500)
    
    if df is None or len(df) < 30:
        print(f"{C.RED}  Gagal mengambil data untuk {symbol}{C.RESET}")
        return None
    
    # Calculate indicators
    df = TechnicalEngine.calculate_all(df)
    
    # Candle patterns
    candle_patterns = CandlePatternEngine.identify_all(df)
    
    # Quantum analysis
    quantum = QuantumEngine.analyze(df)
    
    # Generate signal
    signal = SignalGenerator.generate(df, style, quantum, candle_patterns)
    signal['symbol'] = symbol
    
    # Record to memory
    memory.record_signal(symbol, signal['action'], signal['confidence'], signal.get('indicators', {}))
    
    # Print results
    print_signal_box(symbol, signal, quantum, candle_patterns)
    print_indicators(signal)
    print_quantum(quantum)
    print_candle_patterns(candle_patterns)
    print_reasons(signal)
    
    # Mini chart
    if len(df) > 10:
        prices = df['close'].tail(50).tolist()
        print_mini_chart(prices)
    
    print(f"{C.BOLD}{'═'*62}{C.RESET}")
    
    return signal

def main():
    clear()
    print_header()
    
    # Init services
    twelve_data = TwelveDataService()
    deepseek = DeepSeekService()
    memory = TradingMemory()
    
    symbols = ['XAUUSD', 'XAGUSD', 'BTCUSD', 'ETHUSD']
    timeframe = '1h'
    style = 'intraday'
    auto_refresh = False
    refresh_sec = 60
    
    while True:
        print(f"""
{C.BOLD}{C.CYAN}╔══════════════════════════════════════════════════════════╗
║                    MENU UTAMA                            ║
╠══════════════════════════════════════════════════════════╣{C.RESET}
{C.WHITE}  [1] Analisis Semua Simbol
  [2] Analisis Simbol Tertentu
  [3] Ubah Timeframe     ({C.YELLOW}{timeframe}{C.WHITE})
  [4] Ubah Gaya Trading  ({C.YELLOW}{style}{C.WHITE})
  [5] Ubah API Keys
  [6] Lihat Statistik Memori
  [7] Auto Refresh       ({C.GREEN if auto_refresh else C.RED}{'AKTIF ' + str(refresh_sec) + 's' if auto_refresh else 'NONAKTIF'}{C.WHITE})
  [8] Analisis AI DeepSeek
  [0] Keluar{C.RESET}
{C.BOLD}{C.CYAN}╚══════════════════════════════════════════════════════════╝{C.RESET}""")
        
        try:
            choice = input(f"\n{C.GREEN}Pilihan > {C.RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{C.YELLOW}Keluar...{C.RESET}")
            break
        
        if choice == '0':
            print(f"\n{C.YELLOW}Terima kasih menggunakan LOOPEXDUM ATLM!{C.RESET}")
            break
        
        elif choice == '1':
            clear()
            print_header()
            print(f"\n{C.CYAN}{C.BOLD}  📊 ANALISIS SEMUA SIMBOL - {timeframe.upper()} - {style.upper()}{C.RESET}")
            print(f"  {C.DIM}Waktu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{C.RESET}\n")
            
            for sym in symbols:
                analyze_symbol(sym, timeframe, style, twelve_data, memory)
                print()
            
            if auto_refresh:
                print(f"\n{C.YELLOW}  Auto refresh dalam {refresh_sec} detik... (Ctrl+C untuk batal){C.RESET}")
                try:
                    time.sleep(refresh_sec)
                    continue
                except KeyboardInterrupt:
                    auto_refresh = False
                    print(f"\n{C.RED}  Auto refresh dibatalkan.{C.RESET}")
        
        elif choice == '2':
            print(f"\n{C.CYAN}Pilih simbol:{C.RESET}")
            for i, sym in enumerate(symbols, 1):
                print(f"  [{i}] {sym}")
            try:
                idx = int(input(f"{C.GREEN}Pilihan > {C.RESET}").strip()) - 1
                if 0 <= idx < len(symbols):
                    clear()
                    print_header()
                    analyze_symbol(symbols[idx], timeframe, style, twelve_data, memory)
            except:
                print(f"{C.RED}Pilihan tidak valid{C.RESET}")
        
        elif choice == '3':
            print(f"\n{C.CYAN}Pilih timeframe:{C.RESET}")
            tfs = ['1min', '5min', '15min', '30min', '1h', '4h', '1day']
            for i, tf in enumerate(tfs, 1):
                marker = f"{C.GREEN}◄{C.RESET}" if tf == timeframe else ""
                print(f"  [{i}] {tf} {marker}")
            try:
                idx = int(input(f"{C.GREEN}Pilihan > {C.RESET}").strip()) - 1
                if 0 <= idx < len(tfs):
                    timeframe = tfs[idx]
                    print(f"{C.GREEN}  Timeframe diubah ke: {timeframe}{C.RESET}")
            except:
                pass
        
        elif choice == '4':
            print(f"\n{C.CYAN}Pilih gaya trading:{C.RESET}")
            styles = ['scalping', 'intraday', 'swing']
            for i, s in enumerate(styles, 1):
                marker = f"{C.GREEN}◄{C.RESET}" if s == style else ""
                desc = {'scalping': '⚡ Cepat, risiko rendah', 'intraday': '📊 Harian, seimbang', 'swing': '🌊 Beberapa hari, profit besar'}
                print(f"  [{i}] {s:<12} {desc.get(s, '')} {marker}")
            try:
                idx = int(input(f"{C.GREEN}Pilihan > {C.RESET}").strip()) - 1
                if 0 <= idx < len(styles):
                    style = styles[idx]
                    print(f"{C.GREEN}  Gaya diubah ke: {style}{C.RESET}")
            except:
                pass
        
        elif choice == '5':
            print(f"\n{C.CYAN}Pengaturan API Keys:{C.RESET}")
            print(f"  [1] TwelveData API Key {'('+C.GREEN+'Aktif'+C.RESET+')' if twelve_data.api_key and twelve_data.api_key != 'your_twelvedata_api_key_here' else '('+C.RED+'Belum diset'+C.RESET+')'}")
            print(f"  [2] DeepSeek API Key {'('+C.GREEN+'Aktif'+C.RESET+')' if deepseek.api_key and deepseek.api_key != 'your_deepseek_api_key_here' else '('+C.RED+'Belum diset'+C.RESET+')'}")
            try:
                sub = input(f"{C.GREEN}Pilihan > {C.RESET}").strip()
                if sub == '1':
                    key = input(f"  Masukkan TwelveData API Key: ").strip()
                    if key:
                        twelve_data.set_api_key(key)
                        status = twelve_data.check_api_status()
                        print(f"  {C.GREEN if status.get('valid') else C.RED}{status.get('message', 'Error')}{C.RESET}")
                elif sub == '2':
                    key = input(f"  Masukkan DeepSeek API Key: ").strip()
                    if key:
                        deepseek.set_api_key(key)
                        status = deepseek.check_api_status()
                        print(f"  {C.GREEN if status.get('valid') else C.RED}{status.get('message', 'Error')}{C.RESET}")
            except:
                pass
        
        elif choice == '6':
            stats = memory.get_stats()
            print(f"""
{C.BOLD}{C.CYAN}╔══════════════════════════════════════╗
║       STATISTIK MEMORI TRADING       ║
╠══════════════════════════════════════╣{C.RESET}
│  Total Signal:    {C.WHITE}{stats.get('total_signals', 0)}{C.RESET}
│  Kemenangan:      {C.GREEN}{stats.get('total_wins', 0)}{C.RESET}
│  Kekalahan:       {C.RED}{stats.get('total_losses', 0)}{C.RESET}
│  Win Rate:        {C.YELLOW}{stats.get('win_rate', 0)}%{C.RESET}
{C.BOLD}{C.CYAN}╚══════════════════════════════════════╝{C.RESET}""")
        
        elif choice == '7':
            auto_refresh = not auto_refresh
            if auto_refresh:
                try:
                    sec = input(f"  Interval refresh (detik, default 60): ").strip()
                    refresh_sec = int(sec) if sec else 60
                    print(f"{C.GREEN}  Auto refresh AKTIF setiap {refresh_sec} detik{C.RESET}")
                except:
                    refresh_sec = 60
            else:
                print(f"{C.RED}  Auto refresh NONAKTIF{C.RESET}")
        
        elif choice == '8':
            if not deepseek.api_key or deepseek.api_key == 'your_deepseek_api_key_here':
                print(f"\n{C.RED}  API DeepSeek belum dikonfigurasi! Gunakan menu [5] untuk mengatur.{C.RESET}")
                continue
            
            print(f"\n{C.CYAN}  Pilih simbol untuk analisis AI:{C.RESET}")
            for i, sym in enumerate(symbols, 1):
                print(f"  [{i}] {sym}")
            try:
                idx = int(input(f"{C.GREEN}Pilihan > {C.RESET}").strip()) - 1
                if 0 <= idx < len(symbols):
                    sym = symbols[idx]
                    print(f"\n{C.YELLOW}  ⏳ Menganalisis {sym} dengan AI DeepSeek...{C.RESET}")
                    
                    df = twelve_data.fetch_time_series(sym, timeframe, 500)
                    if df is None:
                        df = DemoDataService.generate(sym, timeframe, 500)
                    
                    df = TechnicalEngine.calculate_all(df)
                    candle_patterns = CandlePatternEngine.identify_all(df)
                    quantum = QuantumEngine.analyze(df)
                    signal = SignalGenerator.generate(df, style, quantum, candle_patterns)
                    
                    result = deepseek.analyze_market(sym, signal.get('indicators', {}), signal, signal.get('candle_patterns', []))
                    
                    print(f"""
{C.BOLD}{C.MAGENTA}╔══════════════════════════════════════════════════╗
║            ANALISIS AI DEEPSEEK                  ║
╠══════════════════════════════════════════════════╣{C.RESET}""")
                    
                    if isinstance(result.get('analysis'), str):
                        for line in result['analysis'].split('\n'):
                            print(f"│  {C.WHITE}{line}{C.RESET}")
                    
                    if result.get('sentiment'):
                        sent_color = C.GREEN if result['sentiment'] == 'BULLISH' else C.RED if result['sentiment'] == 'BEARISH' else C.YELLOW
                        print(f"│\n│  {C.CYAN}Sentimen:{sent_color} {result['sentiment']}{C.RESET}")
                    
                    if result.get('ai_confidence'):
                        print(f"│  {C.CYAN}Kepercayaan AI:{C.WHITE} {result['ai_confidence']}%{C.RESET}")
                    
                    print(f"{C.BOLD}{C.MAGENTA}╚══════════════════════════════════════════════════╝{C.RESET}")
            except Exception as e:
                print(f"{C.RED}  Error: {e}{C.RESET}")
        
        input(f"\n{C.DIM}  Tekan Enter untuk melanjutkan...{C.RESET}")

if __name__ == '__main__':
    main()
