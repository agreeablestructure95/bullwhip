const $ = (s) => document.querySelector(s), NS = "http://www.w3.org/2000/svg", el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k.filter((x) => x != null)); return e; }, sv = (t, a = {}, ...k) => { const e = document.createElementNS(NS, t); for (const [n, v] of Object.entries(a)) e.setAttribute(n, v); e.append(...k); return e; };
const R = await (await fetch("data/results.json")).json(), calm = matchMedia("(prefers-reduced-motion:reduce)").matches, SEATS = ["shop", "warehouse", "distributor", "factory"], COLOUR = { shop: "#ffc021", warehouse: "#ff6b35", distributor: "#2f7df6", factory: "#12b886" }, cache = {}, num = (x) => x.toLocaleString("en"), cap = (s) => s[0].toUpperCase() + s.slice(1);
const at = { team: 0, mode: Object.keys(R.modes)[0], item: 0, week: 20, ...(R.start ?? {}) }, load = (f) => (cache[f] ??= fetch(`data/${f}.json`).then((r) => { if (!r.ok) throw Error(r.status); return r.json(); })), rule = () => typeof at.team === "string"; let G;
const date = (w) => { const d = new Date(R.from + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + 7 * (8 + w)); return d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }); };
const team = (t) => (t.includes("+") ? "Three different models" : t);

/* The toy world. Blocks are drawn back to front in the usual isometric way, straight onto a canvas. */
const cv = $("#scene"), g = cv.getContext("2d"); let U, OX, OY, plots, d, tall, pile = {}, held = {}, stirring = false;
const shade = (hex, k) => { const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)); return `rgb(${c.map((v) => Math.round(k < 1 ? v * k : v + (255 - v) * (k - 1)))})`; }, P = (x, y, z) => [OX + (x - y) * U, OY + (x + y) * U * 0.5 - z * U * 1.02];
const poly = (pts, fill) => { g.fillStyle = fill; g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); g.fill(); };
function block(x, y, z, w, l, h, c, line) { poly([P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + l, z + h), P(x, y + l, z + h)], shade(c, 1.28)); poly([P(x, y + l, z), P(x + w, y + l, z), P(x + w, y + l, z + h), P(x, y + l, z + h)], c); poly([P(x + w, y, z), P(x + w, y + l, z), P(x + w, y + l, z + h), P(x + w, y, z + h)], shade(c, 0.76)); if (line) { g.strokeStyle = line; g.lineWidth = d; g.stroke(); } }
function wire(x, y, z, s) { g.strokeStyle = "#e5173f"; g.lineWidth = 1.7 * d; const e = [[P(x, y, z + s), P(x + s, y, z + s), P(x + s, y + s, z + s), P(x, y + s, z + s), P(x, y, z + s)], [P(x, y + s, z + s), P(x, y + s, z), P(x + s, y + s, z), P(x + s, y, z), P(x + s, y, z + s)], [P(x + s, y + s, z), P(x + s, y + s, z + s)]]; for (const l of e) { g.beginPath(); l.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.stroke(); } }
const HOUSE = {
  shop(x, y, c) { block(x, y, 0, 4.4, 2.6, 2.5, "#fff4dc"); block(x - 0.15, y + 2.4, 1.7, 4.7, 0.8, 0.35, c); for (let i = 0; i < 4; i++) block(x + 0.1 + i * 1.14, y + 2.55, 1.72, 0.5, 0.66, 0.36, "#ffffff"); block(x + 0.6, y + 2.61, 0, 1.2, 0.04, 1.5, "#7a4a2a"); block(x + 2.3, y + 2.61, 0.5, 1.6, 0.04, 0.95, "#9fdcff"); block(x, y, 2.5, 4.4, 2.6, 0.3, c); },
  warehouse(x, y, c) { block(x, y, 0, 4.6, 3, 2.1, c); for (let i = 0; i < 3; i++) block(x + 0.35 + i * 1.42, y + 3.01, 0, 1.1, 0.04, 1.45, "#fff4dc"); block(x - 0.1, y - 0.1, 2.1, 4.8, 3.2, 0.32, "#fff4dc"); block(x + 0.5, y + 0.5, 2.42, 1, 1, 0.45, shade(c, 0.9)); },
  distributor(x, y, c) { block(x, y, 0, 4.6, 2.8, 1.5, "#fff4dc"); block(x, y, 1.5, 2.9, 2.8, 1.6, c); block(x + 0.35, y + 2.81, 1.95, 2.1, 0.04, 0.7, "#cfeaff"); block(x + 3.2, y + 0.5, 1.5, 1, 1.6, 0.5, c); block(x + 0.5, y + 2.81, 0, 1.4, 0.04, 1.05, "#46526e"); },
  factory(x, y, c) { block(x, y, 0, 4.8, 2.8, 2, c); for (let i = 0; i < 3; i++) { block(x + i * 1.6, y, 2, 0.8, 2.8, 0.95, shade(c, 1.12)); } block(x + 4, y + 0.3, 2, 0.75, 0.75, 2.9, "#fff4dc"); block(x + 4, y + 0.3, 4.4, 0.75, 0.75, 0.28, "#ff6b35"); for (let i = 0; i < 3; i++) block(x + 0.4 + i * 1.5, y + 2.81, 0.5, 0.9, 0.04, 0.85, "#fff2a8"); } };
function size() {
  d = Math.min(2, devicePixelRatio || 1); const W = cv.clientWidth, H = cv.clientHeight; tall = W < 760; cv.width = W * d; cv.height = H * d;
  if (tall) { U = Math.min(W / 15.5, H / 44) * d; OX = (W * d) / 2 + U * 0.3; OY = U * 5.4; plots = SEATS.map((_, i) => [i * 9.7, i * 9.7]); } else { U = Math.min(W / 57, H / 17) * d; OX = (W * d) / 2 - U * 21; OY = H * d * 0.36; plots = SEATS.map((_, i) => [i * 7.05, -i * 7.05]); }
  signs();
}
const SMALL = 0.92;
function paint() {
  g.clearRect(0, 0, cv.width, cv.height); const order = [...SEATS.keys()]; if (tall) order.sort((a, b) => a - b);
  for (const i of order) if (i < 3) { const [a, b] = plots[i], [e, f] = plots[i + 1]; if (tall) for (let k = 0; k < 4; k++) poly([P(a + 7 + k * 0.7, b + 7 + k * 0.7, 0), P(a + 7.4 + k * 0.7, b + 6.6 + k * 0.7, 0), P(a + 7.7 + k * 0.7, b + 6.9 + k * 0.7, 0), P(a + 7.3 + k * 0.7, b + 7.3 + k * 0.7, 0)], "rgba(255,255,255,.9)"); }
  for (const i of order) {
    const s = SEATS[i], [x, y] = plots[i], c = COLOUR[s]; block(x - 0.2, y - 0.2, -0.75, 7.2, 7.2, 0.75, "#ffffff"); poly([P(x + 0.1, y + 0.1, 0.01), P(x + 6.7, y + 0.1, 0.01), P(x + 6.7, y + 6.7, 0.01), P(x + 0.1, y + 6.7, 0.01)], shade(c, 1.72)); HOUSE[s](x + 0.5, y + 0.4, c);
    const n = Math.round(pile[s]), m = Math.round(held[s]); for (let k = 0; k < n; k++) { const q = k % 15, z = Math.floor(k / 15); block(x + 0.5 + (q % 5) * 1.0, y + 3.9 + Math.floor(q / 5) * 0.95, z * SMALL * 0.8, SMALL, SMALL * 0.94, SMALL * 0.76, c); }
    const base = Math.ceil(n / 15); for (let k = 0; k < m; k++) { const z = Math.floor(k / 3); wire(x + 5.75, y + 3.9 + (k % 3) * 0.95, z * 0.78, 0.76); }
  }
}
const want = () => { const unit = UNIT(); return Object.fromEntries(SEATS.map((s) => [s, [Math.min(180, G.seats[s].stock[at.week] / unit), Math.min(60, G.seats[s].owed[at.week] / unit)]])); }, UNIT = () => Math.max(1, Math.ceil(Math.max(...SEATS.flatMap((s) => [...G.seats[s].stock, ...G.seats[s].owed])) / 120 / 10) * 10);
function stir() { const w = want(); let moving = 0; for (const s of SEATS) { for (const [o, k] of [[pile, 0], [held, 1]]) { const gap = w[s][k] - (o[s] ?? 0); o[s] = calm || Math.abs(gap) < 0.6 ? w[s][k] : (o[s] ?? 0) + gap * 0.2; moving = Math.max(moving, Math.abs(gap)); } } paint(); if (moving > 0.6 && !calm) requestAnimationFrame(stir); else { stirring = false; paint(); } }
let open = null;
function signs() {      // the words stay real text, pinned to each plot
  if (!G) return; const W = cv.clientWidth, H = cv.clientHeight, w = at.week, unit = UNIT(); $("#signs").replaceChildren(...SEATS.map((s, i) => { const [x, y] = plots[i], at0 = tall ? P(x + 7.1, y + 0.2, 0) : P(x + 7, y + 7, 0), X = G.seats[s], b = el("button", { type: "button", className: "sign" + (open === s ? " on" : "") }, el("b", { textContent: cap(s) }), el("span", { textContent: `${num(X.stock[w])} in stock` }), X.owed[w] ? el("span", { className: "late", textContent: `${num(X.owed[w])} owed` }) : null, el("strong", { textContent: `${s === "factory" ? "Makes" : "Orders"} ${num(X.ordered[w])}` })); b.style.setProperty("--c", COLOUR[s]); b.style.left = (tall ? Math.min(at0[0] / d, W - 134) : at0[0] / d) + "px"; b.style.top = at0[1] / d + (tall ? 4 : 20) + "px"; b.setAttribute("aria-expanded", open === s); b.onclick = () => { open = open === s ? null : s; signs(); };
    if (open === s) { const why = X.why?.[w] ?? "This one follows a formula, so it has no reason to give.", said = X.notes?.[w]; b.append(el("em", { textContent: why + (said ? ` It told its neighbour: “${said}”` : "") })); } return b; }));
  $("#week").textContent = `Week ${w + 1} of ${G.demand.length}. Customers want ${num(G.demand[w])}. One box is ${unit} items; red outlines are owed.`;
}

let cursor, W;
function waves() {
  W = innerWidth < 620 ? 400 : 1100; const rows = [["Customers want", G.demand, "#3a2145"], ...SEATS.map((s) => [cap(s) + (s === "factory" ? " makes" : " orders"), G.seats[s].ordered, COLOUR[s]])], small = innerWidth < 620, top = Math.max(...rows.flatMap((r) => r[1]), 1), n = G.demand.length, H = small ? 74 : 120, head = 30, dx = W / n, svg = sv("svg", { viewBox: `0 0 ${W} ${rows.length * (H + head) + 6}`, "aria-hidden": "true" });
  cursor = sv("rect", { y: 0, width: dx, height: rows.length * (H + head), rx: 6, fill: "#fff" }); svg.append(cursor);
  rows.forEach(([name, xs, c], i) => { const y0 = (i + 1) * (H + head); xs.forEach((v, k) => { const h = Math.max(3, (v / top) * H); svg.append(sv("rect", { x: k * dx + 1.5, y: y0 - h, width: dx - 3, height: h, rx: Math.min(5, h / 2), fill: c })); }); const t = sv("text", { x: 2, y: y0 - H - 8, class: "n" }); t.textContent = name; const v = sv("text", { x: W - 2, y: y0 - H - 8, "text-anchor": "end", "data-v": i }); svg.append(t, v); });
  $("#waves").replaceChildren(svg); $("#waves").setAttribute("aria-valuemax", n); svg.rows = rows;
}
function week() {
  const w = at.week; cursor.setAttribute("x", (w * W) / G.demand.length); $("#waves svg").rows.forEach(([, xs], i) => ($(`[data-v="${i}"]`).textContent = num(xs[w]))); $("#waves").setAttribute("aria-valuenow", w + 1); $("#waves").setAttribute("aria-valuetext", `Week ${w + 1}, ${date(w)}`); signs(); if (!stirring) { stirring = true; stir(); }
  history.replaceState(null, "", "#" + [at.team, at.mode, R.items[at.item].code, w + 1].join("/"));
}
const group = (id, list, now, go) => $(id).replaceChildren(...list.map(([v, t, off]) => { const b = el("button", { type: "button", textContent: t, disabled: !!off, onclick: () => go(v) }); b.setAttribute("aria-pressed", v === now); return b; }));
async function show() {
  if (!rule()) { const has = R.table[R.teams[at.team]]; if (!has[at.mode]) at.mode = Object.keys(has)[0]; }
  group("#team", [...R.teams.map((t, i) => [i, team(t)]), ...Object.entries(R.rules).map(([k, x]) => ["rule-" + k, x.title + " (no AI)"])], at.team, (v) => { at.team = v; show(); }); group("#mode", Object.entries(R.modes).map(([m, t]) => [m, t, rule() || !R.table[R.teams[at.team]][m]]), at.mode, (v) => { at.mode = v; show(); }); group("#item", R.items.map((x, i) => [i, x.name]), at.item, (v) => { at.item = v; show(); });
  try { G = (await load(rule() ? at.team : `${at.team}-${at.mode}`))[at.item]; } catch { G = null; } if (!G) { halt(); $("#score").textContent = "That game didn't load. Check your connection and pick it again."; return; }
  at.week = Math.min(at.week, G.demand.length - 1); $("#score").textContent = `${R.items[at.item].name}: ${G.cost_per_unit.toFixed(2)} in costs per item, and ${Math.round(100 * G.on_time)}% delivered on time. The factory's output swings ${G.swing < 10 ? G.swing.toFixed(1) : num(Math.round(G.swing))} times as much as what customers want. Slide along the weeks.`; size(); waves(); week();
}
let timer = null; const halt = () => { clearInterval(timer); timer = null; $("#play").textContent = "Play the weeks"; }; $("#play").onclick = () => { if (timer) return halt(); if (at.week >= G.demand.length - 1) at.week = 0; $("#play").textContent = "Stop"; timer = setInterval(() => { at.week++; week(); if (at.week >= G.demand.length - 1) halt(); }, 620); }; $("#step").onclick = () => { halt(); at.week = (at.week + 1) % G.demand.length; week(); };
const pick = (e) => { const r = $("#waves").getBoundingClientRect(), w = Math.max(0, Math.min(G.demand.length - 1, Math.floor(((e.clientX - r.left) / r.width) * G.demand.length))); if (w !== at.week) { halt(); at.week = w; week(); } }; $("#waves").onpointerdown = (e) => { $("#waves").setPointerCapture(e.pointerId); pick(e); }; $("#waves").onpointermove = (e) => { if (e.buttons || e.pointerType === "mouse") pick(e); };
$("#waves").onkeydown = (e) => { const k = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (!k) return; e.preventDefault(); halt(); at.week = Math.max(0, Math.min(G.demand.length - 1, at.week + k)); week(); };

/* Price tags, cheapest first. The size of a tag follows its cost. */
const all = [...Object.values(R.rules).map((x) => [x.title, "No AI", x, 1]), ...Object.entries(R.table).flatMap(([t, by]) => Object.entries(by).map(([m, x]) => [team(t), R.modes[m], x]))].sort((a, b) => a[2].cost_per_unit - b[2].cost_per_unit), most = all.at(-1)[2].cost_per_unit;
$("#n-items").textContent = R.items.length; $("#tags").append(...all.map(([t, m, x, r]) => { const b = el("div", { className: "tag" + (r ? " free" : "") }, el("b", { textContent: x.cost_per_unit.toFixed(2) }), el("span", { textContent: t }), el("small", { textContent: `${m}. ${Math.round(100 * x.on_time)}% on time` })); b.style.setProperty("--s", Math.sqrt(x.cost_per_unit / most).toFixed(3)); return b; }));
$("#findings").append(...(R.findings ?? []).map(([h, p]) => el("article", {}, el("h3", { textContent: h }), el("p", { textContent: p })))); $("#how").append(...(R.how ?? []).map((p) => el("p", { textContent: p }))); $("#headline").textContent = R.headline ?? "";
const [a, b, c, e0] = location.hash.slice(1).split("/"), it = R.items.findIndex((x) => x.code === c); if (it >= 0 && (R.teams[a] || R.rules[a?.slice(5)]) && R.modes[b]) Object.assign(at, { team: R.teams[a] ? +a : a, mode: b, item: it, week: Math.max(0, (parseInt(e0) || 21) - 1) });
let wide = innerWidth; addEventListener("resize", () => { if (innerWidth !== wide) { wide = innerWidth; size(); waves(); week(); paint(); } }); await show();
