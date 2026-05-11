const API = 'http://localhost:5000/api';
let token = localStorage.getItem('forex_token') || '';

function show(id, data) {
  document.getElementById(id).textContent = JSON.stringify(data, null, 2);
}

function headers() {
  return {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  };
}

async function registerUser() {
  try {
    const res = await fetch(`${API}/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: document.getElementById('regUsername').value,
        email: document.getElementById('regEmail').value,
        password: document.getElementById('regPassword').value
      })
    });
    show('registerResult', await res.json());
  } catch (err) { show('registerResult', { error: err.message }); }
}

async function loginUser() {
  try {
    const res = await fetch(`${API}/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: document.getElementById('loginEmail').value,
        password: document.getElementById('loginPassword').value,
        mfa_code: document.getElementById('loginMfa').value
      })
    });
    const data = await res.json();
    if (data.token) {
      token = data.token;
      localStorage.setItem('forex_token', token);
    }
    show('loginResult', data);
  } catch (err) { show('loginResult', { error: err.message }); }
}

async function getProfile() {
  const res = await fetch(`${API}/me`, { headers: headers() });
  show('dashboardResult', await res.json());
}

async function getPrediction() {
  const res = await fetch(`${API}/prediction/EUR-USD`, { headers: headers() });
  show('dashboardResult', await res.json());
}

async function placeTrade() {
  const res = await fetch(`${API}/trade`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify({ currency_pair: 'EUR/USD', trade_type: 'buy', amount: 1000, price: 1.085 })
  });
  show('dashboardResult', await res.json());
}

async function getTrades() {
  const res = await fetch(`${API}/trades`, { headers: headers() });
  show('dashboardResult', await res.json());
}

async function getHealth() {
  const res = await fetch(`${API}/health`, { headers: headers() });
  show('dashboardResult', await res.json());
}
