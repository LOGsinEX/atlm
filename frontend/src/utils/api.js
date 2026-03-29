const API_BASE = '/api';

export async function fetchSignal(symbol, timeframe, style) {
  const res = await fetch(`${API_BASE}/signal?symbol=${symbol}&timeframe=${timeframe}&style=${style}`);
  return res.json();
}

export async function fetchAllSignals(timeframe, style) {
  const res = await fetch(`${API_BASE}/signals/all?timeframe=${timeframe}&style=${style}`);
  return res.json();
}

export async function fetchChart(symbol, timeframe, bars = 200) {
  const res = await fetch(`${API_BASE}/chart?symbol=${symbol}&timeframe=${timeframe}&bars=${bars}`);
  return res.json();
}

export async function fetchAiAnalysis(symbol, timeframe, style) {
  const res = await fetch(`${API_BASE}/ai-analysis`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ symbol, timeframe, style })
  });
  return res.json();
}

export async function fetchSettings() {
  const res = await fetch(`${API_BASE}/settings`);
  return res.json();
}

export async function updateApiKeys(twelvedata_key, deepseek_key) {
  const res = await fetch(`${API_BASE}/settings/api-keys`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ twelvedata_key, deepseek_key })
  });
  return res.json();
}

export async function fetchMemoryStats() {
  const res = await fetch(`${API_BASE}/memory/stats`);
  return res.json();
}

export async function fetchMemoryTrades(limit = 20) {
  const res = await fetch(`${API_BASE}/memory/trades?limit=${limit}`);
  return res.json();
}

export async function recordOutcome(symbol, correct) {
  const res = await fetch(`${API_BASE}/memory/outcome`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ symbol, correct })
  });
  return res.json();
}

export async function fetchNews() {
  const res = await fetch(`${API_BASE}/news`);
  return res.json();
}

export async function fetchInfo() {
  const res = await fetch(`${API_BASE}/info`);
  return res.json();
}
