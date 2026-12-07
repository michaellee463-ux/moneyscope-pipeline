// scf_inheritance.js
// Share of U.S. millionaire households that have ever received an inheritance, trust or
// substantial gift, from the Federal Reserve's 2025 Survey of Consumer Finances:
//   full public data set (Stata): https://www.federalreserve.gov/econres/files/scf2025s.zip (p25i6.dta)
//   joined on Y1 to the Summary Extract (SCFP2025.csv) for NETWORTH and WGT.
// X5801 = "have you (or your spouse/partner) ever received an inheritance, or been given
//          substantial assets in a trust or in some other form?"  1 = yes, 5 = no.
// X5804 / X5809 / X5814 = value of the 1st / 2nd / 3rd transfer when received; X5818 = all others.
// How to run: first run scf_millionaires.js in the same tab (it leaves window.__scfRows), then paste this file.
async function dtaLoad() {
  if (window.__dta) return window.__dta;
  const resp = await fetch('https://www.federalreserve.gov/econres/files/scf2025s.zip');
  const buf = new Uint8Array(await resp.arrayBuffer());
  const dv = new DataView(buf.buffer);
  let eocd = -1;
  for (let i = buf.length - 22; i >= 0; i--) { if (dv.getUint32(i, true) === 0x06054b50) { eocd = i; break; } }
  const p = dv.getUint32(eocd + 16, true);
  const csize = dv.getUint32(p + 20, true), lho = dv.getUint32(p + 42, true);
  const start = lho + 30 + dv.getUint16(lho + 26, true) + dv.getUint16(lho + 28, true);
  const stream = new Blob([buf.subarray(start, start + csize)]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
  window.__dta = new Uint8Array(await new Response(stream).arrayBuffer());
  return window.__dta;
}
function dtaColumns(dta, wanted) {
  const dv = new DataView(dta.buffer, dta.byteOffset, dta.byteLength);
  const td = new TextDecoder();
  const find = (tag, from = 0) => { const t = new TextEncoder().encode(tag); outer: for (let i = from; i < from + 4096; i++) { for (let j = 0; j < t.length; j++) if (dta[i + j] !== t[j]) continue outer; return i; } throw new Error('tag ' + tag); };
  const head = td.decode(dta.subarray(0, 120));
  if (!head.includes('<release>118</release>') || !head.includes('<byteorder>LSF</byteorder>')) throw new Error('unexpected dta header: ' + head);
  const kpos = find('<K>') + 3; const K = dv.getUint16(kpos, true);
  const npos = find('<N>') + 3; const N = Number(dv.getBigUint64(npos, true));
  const mpos = find('<map>') + 5; const map = [];
  for (let i = 0; i < 14; i++) map.push(Number(dv.getBigUint64(mpos + 8 * i, true)));
  const tpos = map[2] + '<variable_types>'.length, vpos = map[3] + '<varnames>'.length, dpos = map[9] + '<data>'.length;
  const types = [], names = [], offs = []; let width = 0;
  for (let k = 0; k < K; k++) {
    const t = dv.getUint16(tpos + 2 * k, true); types.push(t);
    const raw = dta.subarray(vpos + 129 * k, vpos + 129 * (k + 1)); const z = raw.indexOf(0);
    names.push(td.decode(raw.subarray(0, z < 0 ? 129 : z)));
    offs.push(width);
    width += t === 65530 ? 1 : t === 65529 ? 2 : t === 65528 ? 4 : t === 65527 ? 4 : t === 65526 ? 8 : t === 32768 ? 8 : t;
  }
  const lower = names.map(n => n.toLowerCase());
  const cols = {};
  for (const w of wanted) {
    const k = lower.indexOf(w.toLowerCase()); if (k < 0) throw new Error('no variable ' + w);
    const t = types[k], o = offs[k], a = new Float64Array(N);
    for (let i = 0; i < N; i++) {
      const q = dpos + i * width + o;
      a[i] = t === 65530 ? dv.getInt8(q) : t === 65529 ? dv.getInt16(q, true) : t === 65528 ? dv.getInt32(q, true) : t === 65527 ? dv.getFloat32(q, true) : t === 65526 ? dv.getFloat64(q, true) : NaN;
    }
    cols[w] = a;
  }
  return { K, N, width, expectedBytes: dpos + N * width, cols };
}
async function inheritanceAnalysis() {
  const rows = window.__scfRows; if (!rows) throw new Error('run scf_millionaires.js first');
  const dta = await dtaLoad();
  const d = dtaColumns(dta, ['y1', 'yy1', 'x42001', 'x5801', 'x5804', 'x5809', 'x5814', 'x5818']);
  const by = new Map(); for (let i = 0; i < d.N; i++) by.set(d.cols.y1[i], i);
  let joined = 0, wdiff = 0;
  for (const r of rows) {
    const i = by.get(r.Y1); if (i === undefined) continue; joined++;
    wdiff = Math.max(wdiff, Math.abs(r.WGT - d.cols.x42001[i] / 5));
    r.INH = d.cols.x5801[i] === 1 ? 1 : 0; r.X5801 = d.cols.x5801[i];
    r.INHAMT = Math.max(0, d.cols.x5804[i]) + Math.max(0, d.cols.x5809[i]) + Math.max(0, d.cols.x5814[i]) + Math.max(0, d.cols.x5818[i]);
  }
  const W = rs => rs.reduce((s, r) => s + r.WGT, 0);
  const sh = (rs, c) => Math.round(10000 * W(rs.filter(c)) / W(rs)) / 10000;
  const wq = (rs, f, q) => { const a = rs.map(r => [f(r), r.WGT]).sort((x, y) => x[0] - y[0]); const t = a.reduce((s, x) => s + x[1], 0); let c = 0; for (const [v, w] of a) { c += w; if (c >= q * t) return v; } return null; };
  const grp = rs => {
    const got = rs.filter(r => r.INH === 1);
    return {
      households: Math.round(W(rs)), ever_received_inheritance_trust_or_gift: sh(rs, r => r.INH === 1), never: sh(rs, r => r.INH !== 1),
      among_receivers_median_amount_as_received: got.length ? wq(got, r => r.INHAMT, 0.5) : null,
      among_receivers_median_amount_over_networth: got.length ? Math.round(1000 * wq(got.filter(r => r.NETWORTH > 0), r => r.INHAMT / r.NETWORTH, 0.5)) / 1000 : null,
      received_at_least_1m_as_received: sh(rs, r => r.INH === 1 && r.INHAMT >= 1e6),
      received_at_least_half_of_current_networth_as_received: sh(rs, r => r.INH === 1 && r.NETWORTH > 0 && r.INHAMT >= 0.5 * r.NETWORTH),
    };
  };
  const codes = {}; for (const r of rows) codes[r.X5801] = (codes[r.X5801] || 0) + 1;
  return {
    source: 'Federal Reserve Board, 2025 SCF full public data set (p25i6.dta), variable X5801; joined to SCFP2025.csv on Y1',
    dta: { K: d.K, N: d.N, width: d.width, bytes: dta.length, expectedBytesThroughData: d.expectedBytes }, joined, max_weight_diff: wdiff, x5801_codes_unweighted: codes,
    note: 'Amounts are nominal dollars as received (not adjusted for inflation or later growth), so the amount lines understate older inheritances.',
    all_households: grp(rows),
    non_millionaires: grp(rows.filter(r => r.NETWORTH < 1e6)),
    millionaires: grp(rows.filter(r => r.NETWORTH >= 1e6)),
    m_1_to_5: grp(rows.filter(r => r.NETWORTH >= 1e6 && r.NETWORTH < 5e6)),
    m_5_to_10: grp(rows.filter(r => r.NETWORTH >= 5e6 && r.NETWORTH < 1e7)),
    m_10_plus: grp(rows.filter(r => r.NETWORTH >= 1e7)),
    m_25_plus: grp(rows.filter(r => r.NETWORTH >= 2.5e7)),
  };
}
await inheritanceAnalysis()
