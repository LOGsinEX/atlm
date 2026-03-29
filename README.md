# 🚀 LOOPEXDUM ATLM v2.0

## Advanced Trading Logic Machine - Aplikasi Signal Trading Forex

<div align="center">

![Version](https://img.shields.io/badge/Versi-2.0.0-green)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![React](https://img.shields.io/badge/React-18-cyan)
![License](https://img.shields.io/badge/Lisensi-MIT-yellow)

**Aplikasi fullstack signal trading forex dengan analisis teknikal canggih, 
deteksi pola candlestick, Quantum Physics Engine, dan integrasi AI DeepSeek.**

</div>

---

## 📋 Daftar Isi

1. [Gambaran Umum](#-gambaran-umum)
2. [Fitur Lengkap](#-fitur-lengkap)
3. [Arsitektur Sistem](#-arsitektur-sistem)
4. [Cara Pemasangan](#-cara-pemasangan)
5. [Menjalankan Aplikasi](#-menjalankan-aplikasi)
6. [Panduan Penggunaan](#-panduan-penggunaan)
7. [Endpoint API](#-endpoint-api)
8. [Konfigurasi API](#-konfigurasi-api)
9. [Struktur Proyek](#-struktur-proyek)
10. [Keunggulan & Kekurangan](#-keunggulan--kekurangan)
11. [Hosting di Vercel & GitHub](#-hosting-di-vercel--github)
12. [FAQ](#-faq)

---

## 🎯 Gambaran Umum

LOOPEXDUM ATLM adalah aplikasi signal trading forex fullstack yang menggabungkan:
- **25+ indikator teknikal** (RSI, MACD, ADX, Bollinger Bands, Ichimoku, dll.)
- **17 pola candlestick** (Engulfing, Hammer, Morning Star, dll.)
- **Quantum Physics Engine** (Hurst Exponent + Shannon Entropy)
- **Integrasi AI DeepSeek** untuk konfirmasi signal
- **Data realtime via TwelveData API**
- **Sistem memori trading** yang belajar dari kesalahan

### Pair yang Didukung:
| Simbol | Nama | Tipe |
|--------|------|------|
| XAUUSD | Emas/Dolar | Komoditas |
| XAGUSD | Perak/Dolar | Komoditas |
| BTCUSD | Bitcoin/Dolar | Kripto |
| ETHUSD | Ethereum/Dolar | Kripto |

### Gaya Trading:
| Gaya | Timeframe | Deskripsi |
|------|-----------|-----------|
| ⚡ Scalping | 1M, 5M, 15M | Trade cepat, target kecil |
| 📊 Intraday | 15M, 30M, 1J | Buka-tutup dalam sehari |
| 🌊 Swing | 1J, 4J, 1H | Tahan beberapa hari |

---

## ✨ Fitur Lengkap

### 🔧 Mesin Trading
- ✅ 25+ indikator teknikal (RSI, MACD, ADX, Stochastic, Bollinger, Ichimoku, VWAP, CCI, Williams %R, dll.)
- ✅ 17 pola candlestick dengan deteksi otomatis
- ✅ Quantum Physics Engine (Hurst + Entropy)
- ✅ Kalkulasi SL/TP otomatis berdasarkan ATR
- ✅ Risk:Reward ratio otomatis
- ✅ Pivot Points (R1, S1)
- ✅ Golden Cross / Death Cross detection
- ✅ RSI Divergence detection
- ✅ Fair Value Gap (FVG) analysis
- ✅ Williams Fractal breakout
- ✅ Supertrend indicator
- ✅ Early reversal detection system

### 🌐 Aplikasi Web (React)
- ✅ Dashboard interaktif dengan 4 kartu signal
- ✅ Grafik chart candlestick realtime (TradingView Lightweight Charts)
- ✅ Overlay indikator di chart (SMA20, EMA50, Bollinger Bands)
- ✅ Panel alasan signal dengan penjelasan lengkap
- ✅ Panel indikator teknikal visual
- ✅ Quantum Physics state display
- ✅ Auto-refresh (10 detik - 1 jam, bisa diatur)
- ✅ Multi-timeframe selector (1M sampai 1H)
- ✅ Multi-style selector (Scalping/Intraday/Swing)
- ✅ Desain futuristik hijau-hitam-putih-merah
- ✅ Responsive design

### 🤖 AI & API
- ✅ Integrasi DeepSeek AI untuk analisis pasar
- ✅ Integrasi TwelveData untuk data realtime
- ✅ Fitur ubah API key kapan saja (saat habis)
- ✅ Status koneksi API realtime
- ✅ Mode demo tanpa API (data simulasi)

### 🧠 Memori Trading
- ✅ Riwayat semua signal yang dihasilkan
- ✅ Tandai signal benar/salah
- ✅ Win rate tracking
- ✅ Mistake Bank (hindari pola kesalahan)
- ✅ Victory reinforcement
- ✅ Data tersimpan persisten

### 🖥️ Versi Terminal (Python)
- ✅ Visual ASCII di terminal
- ✅ Menu interaktif
- ✅ Chart ASCII mini
- ✅ Semua fitur analisis yang sama
- ✅ Auto refresh di terminal

---

## 🏗️ Arsitektur Sistem

```
┌─────────────────────────────────────────────┐
│              FRONTEND (React)                │
│  ┌─────────┐ ┌────────┐ ┌───────────────┐  │
│  │Dashboard│ │ Chart  │ │  AI Analysis  │  │
│  │  Signal │ │ Panel  │ │    Panel      │  │
│  └────┬────┘ └───┬────┘ └──────┬────────┘  │
│       │          │              │            │
│  ┌────▼──────────▼──────────────▼────────┐  │
│  │         REST API Calls                │  │
│  └────────────────┬──────────────────────┘  │
└───────────────────┼─────────────────────────┘
                    │
┌───────────────────▼─────────────────────────┐
│             BACKEND (Flask/Python)            │
│  ┌──────────────┐ ┌──────────────────────┐  │
│  │Trading Engine│ │   Data Service       │  │
│  │  - Indicators│ │  - TwelveData API    │  │
│  │  - Candle    │ │  - DeepSeek AI       │  │
│  │  - Quantum   │ │  - Demo Data         │  │
│  │  - Signals   │ │  - Trading Memory    │  │
│  └──────────────┘ └──────────────────────┘  │
└─────────────────────────────────────────────┘
```

---

## 📦 Cara Pemasangan

### Prasyarat
- **Python 3.10+** - [Download](https://python.org)
- **Node.js 18+** - [Download](https://nodejs.org)
- **Git** - [Download](https://git-scm.com)

### Langkah Pemasangan

```bash
# 1. Clone repositori
git clone https://github.com/username/loopexdum-atlm.git
cd loopexdum-atlm

# 2. Pasang dependensi Python backend
cd backend
pip install -r requirements.txt
cd ..

# 3. Pasang dependensi React frontend
cd frontend
npm install
cd ..

# 4. Konfigurasi API (opsional, bisa diatur nanti di web)
cp backend/.env.example backend/.env
# Edit backend/.env dan masukkan API key Anda
```

### Konfigurasi .env

```env
# backend/.env
TWELVEDATA_API_KEY=api_key_twelvedata_anda
DEEPSEEK_API_KEY=api_key_deepseek_anda
FLASK_PORT=3000
FLASK_DEBUG=false
```

> 💡 **Tanpa API key**, aplikasi tetap berjalan menggunakan data demo simulasi.
> API key bisa diatur kapan saja melalui menu Pengaturan di web.

---

## 🚀 Menjalankan Aplikasi

### Metode 1: Web (npm run dev) - DIREKOMENDASIKAN

```bash
# Terminal 1 - Jalankan Backend (dari folder root)
cd backend
python3 app.py

# Terminal 2 - Jalankan Frontend development
cd frontend
npm run dev

# Buka browser: http://localhost:3000
```

### Metode 2: Web (Production Build)

```bash
# Build frontend
cd frontend
npm run build

# Jalankan server (melayani backend + frontend)
cd ../backend
python3 app.py

# Buka browser: http://localhost:3000
```

### Metode 3: Terminal Python

```bash
# Dari folder root
python3 terminal_app.py

# Ikuti menu interaktif di terminal
```

### Metode 4: Dengan PM2 (Production)

```bash
# Dari folder root
pm2 start ecosystem.config.cjs

# Cek status
pm2 list
pm2 logs atlm-server --nostream
```

---

## 📖 Panduan Penggunaan

### Web Dashboard

1. **Dashboard** - Lihat semua signal di 4 kartu (XAUUSD, XAGUSD, BTCUSD, ETHUSD)
2. **Klik kartu** untuk memilih simbol aktif
3. **Control Bar** - Atur timeframe (1M-1H), gaya trading (Scalping/Intraday/Swing)
4. **Auto Refresh** - Aktifkan untuk pembaruan otomatis (10dtk - 1jam)
5. **Tab Grafik** - Lihat chart candlestick dengan overlay indikator
6. **Tab AI DeepSeek** - Minta analisis AI untuk konfirmasi signal
7. **Tab Memori** - Lihat riwayat dan tandai signal benar/salah
8. **Tab Pengaturan** - Atur/ganti API key

### Membaca Signal

| Elemen | Penjelasan |
|--------|-----------|
| 📈 **BELI** (Hijau) | Signal untuk membuka posisi long/buy |
| 📉 **JUAL** (Merah) | Signal untuk membuka posisi short/sell |
| ⏸️ **TUNGGU** (Kuning) | Tidak ada signal valid, tunggu |
| **Kepercayaan %** | Tingkat keyakinan signal (0-100%) |
| **SL** | Stop Loss - batas kerugian |
| **TP** | Take Profit - target keuntungan |
| **R:R** | Risk:Reward ratio |

### Terminal Python

1. Jalankan `python3 terminal_app.py`
2. Pilih menu dengan angka (1-8)
3. Menu 1: Analisis semua simbol
4. Menu 3-4: Ubah timeframe & gaya
5. Menu 5: Atur API key
6. Menu 7: Aktifkan auto refresh
7. Menu 8: Analisis AI DeepSeek

---

## 🔌 Endpoint API

| Endpoint | Metode | Deskripsi |
|----------|--------|-----------|
| `/api/health` | GET | Cek status server |
| `/api/info` | GET | Info sistem dan fitur |
| `/api/signal?symbol=XAUUSD&timeframe=1h&style=intraday` | GET | Ambil signal trading |
| `/api/signals/all?timeframe=1h&style=intraday` | GET | Ambil semua signal |
| `/api/chart?symbol=XAUUSD&timeframe=1h&bars=200` | GET | Data chart OHLCV |
| `/api/ai-analysis` | POST | Analisis AI DeepSeek |
| `/api/settings` | GET | Status API |
| `/api/settings/api-keys` | POST | Ubah API key |
| `/api/memory/stats` | GET | Statistik memori |
| `/api/memory/trades` | GET | Riwayat signal |
| `/api/memory/outcome` | POST | Catat hasil signal |
| `/api/news` | GET | Berita pasar |

---

## 🔑 Konfigurasi API

### TwelveData (Data Pasar Realtime)
1. Daftar gratis di [twelvedata.com](https://twelvedata.com/apikey)
2. Dapatkan API key (gratis: 800 request/hari)
3. Masukkan di Pengaturan web atau file `.env`

### DeepSeek (Analisis AI)
1. Daftar di [platform.deepseek.com](https://platform.deepseek.com/api_keys)
2. Dapatkan API key
3. Masukkan di Pengaturan web atau file `.env`

> ⚠️ **API key bisa diganti kapan saja** saat limit habis atau expired.
> Gunakan menu Pengaturan di web untuk mengganti tanpa restart server.

---

## 📁 Struktur Proyek

```
loopexdum-atlm/
├── backend/
│   ├── app.py              # Server Flask utama
│   ├── trading_engine.py   # Mesin trading (indikator, pola, signal)
│   ├── data_service.py     # Layanan data (TwelveData, DeepSeek, Memori)
│   ├── requirements.txt    # Dependensi Python
│   ├── .env               # Konfigurasi API key
│   └── trading_memory/    # Data memori trading (otomatis)
├── frontend/
│   ├── src/
│   │   ├── App.jsx        # Komponen utama React
│   │   ├── main.jsx       # Entry point
│   │   ├── index.css      # Styling global
│   │   ├── components/    # Komponen UI
│   │   │   ├── Header.jsx
│   │   │   ├── SymbolBar.jsx
│   │   │   ├── SignalCard.jsx
│   │   │   ├── ChartPanel.jsx
│   │   │   ├── ControlBar.jsx
│   │   │   ├── ReasoningPanel.jsx
│   │   │   ├── IndicatorsPanel.jsx
│   │   │   ├── AiPanel.jsx
│   │   │   ├── MemoryPanel.jsx
│   │   │   └── SettingsPanel.jsx
│   │   ├── hooks/
│   │   │   └── useTrading.js
│   │   └── utils/
│   │       └── api.js
│   ├── public/
│   │   └── favicon.svg
│   ├── dist/              # Build production (otomatis)
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
├── terminal_app.py        # Versi terminal Python
├── ecosystem.config.cjs   # Konfigurasi PM2
└── README.md             # Dokumentasi ini
```

---

## ⚖️ Keunggulan & Kekurangan

### ✅ Keunggulan
1. **Analisis Komprehensif** - 25+ indikator + 17 pola candle + Quantum Physics
2. **Multi-Gaya** - Scalping, Intraday, Swing dalam satu aplikasi
3. **Integrasi AI** - DeepSeek untuk konfirmasi signal cerdas
4. **Data Realtime** - TwelveData API untuk harga pasar terkini
5. **Memori Trading** - Sistem belajar dari kesalahan dan kemenangan
6. **Auto Refresh** - Pembaruan otomatis tanpa refresh manual
7. **Dual Interface** - Web (React) + Terminal (Python)
8. **API Key Fleksibel** - Bisa diganti kapan saja tanpa restart
9. **Mode Demo** - Berfungsi tanpa API key dengan data simulasi
10. **Desain Modern** - Futuristik, gelap, mudah dibaca
11. **Open Source** - Bisa dimodifikasi sesuai kebutuhan
12. **Penalaran Signal** - Setiap signal disertai alasan detail

### ❌ Kekurangan
1. **Bukan Jaminan Profit** - Signal bersifat analisis, bukan rekomendasi investasi
2. **Butuh API Key** - Data realtime memerlukan API key TwelveData (gratis terbatas)
3. **Latency** - Ada delay beberapa detik dalam pengambilan data
4. **Tidak Ada Auto-Trade di Web** - Eksekusi otomatis hanya di versi Python (butuh MT5)
5. **Data Demo Acak** - Tanpa API, data tidak mencerminkan pasar sesungguhnya
6. **Limit API Gratis** - TwelveData gratis: 800 request/hari, DeepSeek: sesuai saldo
7. **Tanpa Backtesting Visual** - Belum ada fitur backtest visual di web
8. **Single Server** - Belum support multi-instance/cluster

---

## 🌐 Hosting di Vercel & GitHub

### Push ke GitHub

```bash
# Inisialisasi git
cd loopexdum-atlm
git init
git add .
git commit -m "Initial commit - LOOPEXDUM ATLM v2.0"

# Tambahkan remote dan push
git remote add origin https://github.com/username/loopexdum-atlm.git
git push -u origin main
```

### Deploy Frontend ke Vercel

1. Daftar di [vercel.com](https://vercel.com)
2. Hubungkan dengan repositori GitHub
3. Konfigurasi build:
   - **Framework**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

4. Tambahkan Environment Variables di Vercel:
   ```
   VITE_API_URL=https://your-backend-url.com
   ```

### Deploy Backend

Backend Python bisa di-deploy ke:
- **Railway.app** (gratis tier tersedia)
- **Render.com** (gratis tier tersedia)
- **Heroku** (berbayar)
- **VPS** (DigitalOcean, Linode, dll.)

Contoh deploy ke Railway:
```bash
# Buat Procfile
echo "web: cd backend && python app.py" > Procfile

# Deploy via GitHub integration di Railway
```

### Deploy Fullstack (Alternatif)

Untuk deploy satu paket (frontend + backend):
```bash
# Build frontend
cd frontend && npm run build && cd ..

# Backend akan melayani frontend dari folder dist
# Deploy folder root ke platform hosting
```

---

## ❓ FAQ

**Q: Apakah aplikasi ini bisa digunakan tanpa API key?**
A: Ya! Tanpa API key, aplikasi menggunakan data demo simulasi. Signal tetap bisa dilihat tapi data bukan realtime.

**Q: Bagaimana cara mengganti API key saat habis?**
A: Buka tab Pengaturan di web, masukkan API key baru, klik Simpan. Tidak perlu restart.

**Q: Apakah signal ini menjamin profit?**
A: TIDAK. Ini hanyalah alat analisis. Selalu gunakan manajemen risiko yang baik.

**Q: Berapa biaya API yang dibutuhkan?**
A: TwelveData gratis (800 request/hari). DeepSeek sesuai penggunaan (sangat murah).

**Q: Bisa tambah pair lain?**
A: Ya! Edit list `SUPPORTED_SYMBOLS` di `backend/app.py` dan sesuaikan mapping di `data_service.py`.

**Q: Bisa koneksi MT5?**
A: Versi terminal (`terminal_app.py`) bisa diperluas untuk MT5. Install `pip install MetaTrader5` dan gunakan kode dari file original `paldo_atlm_clean.py`.

---

## ⚠️ Disclaimer

> Aplikasi ini dibuat untuk tujuan edukasi dan analisis teknikal.
> Signal yang dihasilkan **BUKAN** rekomendasi investasi.
> Trading forex/kripto memiliki risiko tinggi.
> Selalu gunakan manajemen risiko yang baik dan jangan investasikan uang yang tidak siap hilang.

---

<div align="center">

**LOOPEXDUM ATLM v2.0** | Dibuat dengan ❤️ menggunakan Python + React

</div>
