/* PayPilot AI static project showcase — 100% synthetic, generated in-browser.
   No payment processing, no network requests, no real AI or production ML. */
(() => {
  'use strict';
  const $ = (id) => document.getElementById(id);
  const money = (n, compact = false) => compact && Math.abs(n) >= 100000
    ? `₹${(n / 100000).toFixed(2)}L`
    : `₹${Math.round(n).toLocaleString('en-IN')}`;
  const pct = (n) => `${n.toFixed(1)}%`;
  const methods = ['UPI', 'Card', 'Netbanking', 'Wallet'];
  const colors = ['#c3f875', '#52d6b3', '#aa9bff', '#ffb97d'];
  const merchants = ['Aurora Supply', 'Bloom Retail', 'Circuit Mart', 'Harbor Goods', 'Nimbus Studio', 'Cedar House', 'Pulse Commerce', 'Willow Market', 'Nova Direct'];
  let seed = 240821;
  let allTransactions = [];
  let figures = {};
  let currentForecast = [];
  function rngFactory(initial) {
    let state = initial >>> 0;
    return () => {
      state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
      return state / 4294967296;
    };
  }
  function localDay(daysAgo) {
    const d = new Date();
    d.setHours(12, 0, 0, 0);
    d.setDate(d.getDate() - daysAgo);
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  }
  function generate() {
    const random = rngFactory(seed);
    const tx = [];
    for (let day = 29; day >= 0; day--) {
      const count = 11 + Math.floor(random() * 12);
      for (let j = 0; j < count; j++) {
        const statusRoll = random();
        const status = statusRoll < .875 ? 'captured' : statusRoll < .966 ? 'failed' : 'refunded';
        const methodRoll = random();
        const methodIndex = methodRoll < .55 ? 0 : methodRoll < .80 ? 1 : methodRoll < .93 ? 2 : 3;
        const amount = (250 + Math.floor(Math.pow(random(), 1.35) * 32000) + Math.floor(random() * 15000)) / 10 * 10;
        const stamp = `${localDay(day)} ${String(Math.floor(random() * 24)).padStart(2, '0')}:${String(Math.floor(random() * 60)).padStart(2, '0')}`;
        tx.push({
          id: `PP-${seed.toString(36).toUpperCase().slice(-3)}-${String(tx.length + 1).padStart(5, '0')}`,
          merchant: merchants[Math.floor(random() * merchants.length)],
          method: methods[methodIndex],
          amount: Math.round(amount), status, stamp, day: localDay(day)
        });
      }
    }
    return tx.reverse();
  }
  function analyze() {
    const captured = allTransactions.filter((t) => t.status === 'captured');
    const failed = allTransactions.filter((t) => t.status === 'failed');
    const refunded = allTransactions.filter((t) => t.status === 'refunded');
    const revenue = captured.reduce((sum, t) => sum + t.amount, 0);
    const failedAmount = failed.reduce((sum, t) => sum + t.amount, 0);
    const byDay = Array.from({ length: 30 }, (_, ix) => {
      const day = localDay(29 - ix);
      const dayItems = allTransactions.filter((t) => t.day === day);
      return { day, total: dayItems.length,
        revenue: dayItems.filter((t) => t.status === 'captured').reduce((sum, t) => sum + t.amount, 0),
        failed: dayItems.filter((t) => t.status === 'failed').length };
    });
    const byMethod = methods.map((method, index) => ({ method, color: colors[index], count: allTransactions.filter((t) => t.method === method).length }));
    figures = { revenue, captured, failed, refunded, failedAmount, successRate: captured.length / allTransactions.length * 100,
      avgTicket: captured.length ? revenue / captured.length : 0, byDay, byMethod };
    const mean = byDay.slice(-7).reduce((a, d) => a + d.revenue, 0) / 7;
    currentForecast = Array.from({ length: 7 }, (_, idx) => Math.max(0, Math.round(mean * (1 + .024 * Math.sin((idx + 1) * 1.7 + seed % 7)))));
  }
  function setText(id, value) { $(id).textContent = value; }
  function updateMetrics() {
    setText('metricRevenue', money(figures.revenue, true));
    setText('metricSuccess', pct(figures.successRate));
    setText('metricFailed', money(figures.failedAmount, true));
    setText('metricTicket', money(figures.avgTicket));
    setText('methodCount', String(allTransactions.length));
    setText('demoAsOf', `Generated on ${new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' })}`);
  }
  function renderRevenueChart() {
    const svg = $('revenueChart');
    const daily = figures.byDay.slice(-14);
    const peak = Math.max(...daily.map((v) => v.revenue), 1);
    const bw = 750 / daily.length;
    svg.innerHTML = daily.map((d, i) => {
      const h = d.revenue / peak * 177;
      const x = i * bw + 9;
      return `<rect x="${x.toFixed(2)}" y="${(199 - h).toFixed(2)}" width="${(bw - 17).toFixed(2)}" height="${h.toFixed(2)}" rx="4" fill="${i === daily.length - 1 ? '#d5ffa4' : '#5dba93'}" opacity="${(.49 + i / daily.length * .43).toFixed(2)}"><title>${d.day}: ${money(d.revenue)}</title></rect>`;
    }).join('');
  }
  function renderMethods() {
    let progress = 0;
    const stops = figures.byMethod.map((method) => {
      const start = progress;
      progress += method.count / allTransactions.length * 100;
      return `${method.color} ${start.toFixed(2)}% ${progress.toFixed(2)}%`;
    });
    $('methodDonut').style.background = `conic-gradient(${stops.join(',')})`;
    $('methodList').innerHTML = figures.byMethod.map((m) => `<div class="method-row"><span class="method-color" style="background:${m.color}"></span>${m.method}<strong>${pct(m.count / allTransactions.length * 100)}</strong></div>`).join('');
  }
  function renderTransactions() {
    const term = $('searchTransactions').value.trim().toLowerCase();
    const status = $('statusFilter').value;
    const filtered = allTransactions.filter((tx) => (status === 'all' || tx.status === status) && tx.merchant.toLowerCase().includes(term));
    const tbody = $('transactionRows');
    tbody.replaceChildren();
    if (!filtered.length) {
      const tr = document.createElement('tr');
      const td = document.createElement('td');
      td.colSpan = 6;
      td.textContent = 'No synthetic transactions match the selected filters.';
      tr.appendChild(td);
      tbody.appendChild(tr);
    } else {
      for (const t of filtered.slice(0, 12)) {
        const tr = document.createElement('tr');
        for (const value of [t.id, t.merchant, t.method, money(t.amount), t.stamp.slice(0, 10), t.status]) {
          const td = document.createElement('td');
          if (value === t.status) {
            const span = document.createElement('span');
            span.className = `status-tag status-${t.status}`;
            span.textContent = t.status[0].toUpperCase() + t.status.slice(1);
            td.appendChild(span);
          } else td.textContent = value;
          tr.appendChild(td);
        }
        tbody.appendChild(tr);
      }
    }
    setText('transactionCount', `Showing ${Math.min(filtered.length, 12)} of ${filtered.length} matching synthetic transactions`);
  }
  function alerts() {
    const last7 = figures.byDay.slice(-7);
    const peak = [...last7].sort((a, b) => b.failed / Math.max(b.total, 1) - a.failed / Math.max(a.total, 1))[0];
    const peakRate = peak.total ? peak.failed / peak.total * 100 : 0;
    const refundedSum = figures.refunded.reduce((s, t) => s + t.amount, 0);
    const ratio = figures.failed.length / allTransactions.length * 100;
    const arr = [
      { badge: 'PAYMENT FAILURES', icon: '!', title: `Sample failure rate: ${pct(ratio)}`, body: `${figures.failed.length} of ${allTransactions.length} synthetic payments were marked as failed. Review payment methods before drawing operational conclusions.` },
      { badge: 'PATTERN REVIEW', icon: '⌁', title: 'Highest recent daily failure rate', body: `In this generated sample, ${peak.day} shows ${peak.failed} failures out of ${peak.total} transactions (${pct(peakRate)}). This is not a statistical fraud detection result.` },
      { badge: 'REFUND WATCH', icon: '↶', title: `${figures.refunded.length} sample refunds`, body: `The simulated refunded amount totals ${money(refundedSum)}. No real money moved and no refund was initiated by this demo.` }
    ];
    const list = $('alertList');
    list.replaceChildren();
    for (const a of arr) {
      const card = document.createElement('article');
      card.className = 'alert-card';
      const top = document.createElement('div'); top.className = 'alert-top';
      const badge = document.createElement('span'); badge.className = 'alert-type'; badge.textContent = a.badge;
      const icon = document.createElement('span'); icon.className = 'alert-icon'; icon.textContent = a.icon;
      top.append(badge, icon);
      const title = document.createElement('h3'); title.textContent = a.title;
      const desc = document.createElement('p'); desc.textContent = a.body;
      card.append(top, title, desc);
      list.appendChild(card);
    }
  }
  function renderForecast() {
    const svg = $('forecastChart');
    const vals = currentForecast;
    const upper = Math.max(...vals) * 1.18;
    const lower = Math.min(...vals) * .70;
    const span = Math.max(1, upper - lower);
    const points = vals.map((v, i) => [22 + i * 103, 190 - (v - lower) / span * 164]);
    const d = points.map(([x, y], i) => `${i === 0 ? 'M' : 'L'} ${x.toFixed(2)} ${y.toFixed(2)}`).join(' ');
    const area = `${d} L ${points[points.length - 1][0]} 200 L ${points[0][0]} 200 Z`;
    svg.innerHTML = `<defs><linearGradient id="forecastFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c3f875" stop-opacity=".31"/><stop offset="1" stop-color="#c3f875" stop-opacity="0"/></linearGradient></defs><path d="${area}" fill="url(#forecastFill)"/><path d="${d}" fill="none" stroke="#c3f875" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>${points.map(([x, y], i) => `<circle cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="5" fill="#c3f875" stroke="#182721" stroke-width="3"><title>Day ${i + 1}: ${money(vals[i])}</title></circle>`).join('')}`;
    setText('projectedRevenue', money(vals.reduce((a, b) => a + b, 0), true));
  }
  function answer(question) {
    const q = question.toLowerCase();
    if (/revenue|sales|earn|income/.test(q)) return `In this generated sample, captured revenue over 30 days is ${money(figures.revenue)} from ${figures.captured.length} successful payments. These are fictional transactions generated in your browser.`;
    if (/fail|declin|risk|anomal|fraud/.test(q)) return `${figures.failed.length} synthetic transactions are marked failed, totaling ${money(figures.failedAmount)} (${pct(figures.failed.length / allTransactions.length * 100)} of payments). These sample flags do not represent a real fraud-detection model.`;
    if (/forecast|predict|cash|next/.test(q)) return `The illustrative next-7-day captured-revenue projection is ${money(currentForecast.reduce((a, b) => a + b, 0))}. It is calculated from a simple seven-day trailing average of generated activity, not a deployed ML model.`;
    if (/upi|card|wallet|netbank/.test(q)) {
      const found = figures.byMethod.find((x) => q.includes(x.method.toLowerCase())) || figures.byMethod[0];
      return `${found.method} accounts for ${found.count} of ${allTransactions.length} synthetic payments (${pct(found.count / allTransactions.length * 100)}). Open Payment methods for the full breakdown.`;
    }
    if (/hello|hi|hey/.test(q)) return 'Hi! Try “revenue”, “failed payments”, “UPI share”, or “forecast” to explore the current simulated dataset.';
    return 'This is a local rules-based demo, not a live LLM. I can answer questions about generated revenue, failed payments, payment methods and the 7-day outlook. Try one of those topics.';
  }
  function sendChat(text) {
    const log = $('chatHistory');
    for (const [who, message] of [['user', text], ['assistant', answer(text)]]) {
      const bubble = document.createElement('div'); bubble.className = `chat-message ${who}`;
      const tag = document.createElement('span'); tag.className = 'bubble-tag'; tag.textContent = who === 'user' ? 'YOU' : 'PAYPILOT';
      const para = document.createElement('p'); para.textContent = message;
      bubble.append(tag, para); log.appendChild(bubble);
    }
    log.scrollTop = log.scrollHeight;
  }
  function escapeCsv(value) { return `"${String(value).replaceAll('"', '""')}"`; }
  function exportCsv() {
    const cols = ['id', 'merchant', 'method', 'amount', 'stamp', 'status'];
    const rows = ['# SYNTHETIC DEMO TRANSACTIONS - NOT REAL PAYMENT RECORDS', cols.join(','), ...allTransactions.map((t) => cols.map((c) => escapeCsv(t[c])).join(','))];
    const blob = new Blob([rows.join('\r\n')], { type: 'text/csv;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url; a.download = 'paypilot-synthetic-transactions.csv'; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  function refresh() { allTransactions = generate(); analyze(); updateMetrics(); renderRevenueChart(); renderMethods(); renderTransactions(); alerts(); renderForecast(); }
  $('regenerate').addEventListener('click', () => { seed += 1291; refresh(); });
  $('searchTransactions').addEventListener('input', renderTransactions);
  $('statusFilter').addEventListener('change', renderTransactions);
  $('exportCsv').addEventListener('click', exportCsv);
  $('chatForm').addEventListener('submit', (e) => { e.preventDefault(); const v = $('chatInput').value.trim(); if (!v) return; sendChat(v); $('chatInput').value = ''; });
  document.querySelectorAll('[data-question]').forEach((btn) => btn.addEventListener('click', () => sendChat(btn.dataset.question)));
  const nav = Array.from(document.querySelectorAll('.nav-link[href^="#"]'));
  nav.forEach((a) => a.addEventListener('click', () => { nav.forEach((other) => other.classList.remove('active')); a.classList.add('active'); }));
  refresh();
})();
