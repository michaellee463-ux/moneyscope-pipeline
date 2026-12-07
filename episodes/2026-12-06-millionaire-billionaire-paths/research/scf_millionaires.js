// scf_millionaires.js
// Weighted statistics on U.S. millionaire households from the Federal Reserve's
// 2025 Survey of Consumer Finances, Summary Extract Public Data (released Oct 9, 2026):
//   https://www.federalreserve.gov/econres/files/scfp2025excel.zip  (SCFP2025.csv, 2025 dollars)
// How to run: open any page on https://www.federalreserve.gov in a browser, paste this whole
// file into the console (same-origin fetch), and read the returned JSON.
// WGT in the extract is already divided by 5 (five implicates per family), so summing WGT
// over all rows gives the number of U.S. families.
async function scfLoad() {
  if (window.__scfRows) return window.__scfRows;
  let text = window.__scfText;
  if (!text) {
    const resp = await fetch('https://www.federalreserve.gov/econres/files/scfp2025excel.zip');
    const buf = new Uint8Array(await resp.arrayBuffer());
    const dv = new DataView(buf.buffer);
    let eocd = -1;
    for (let i = buf.length - 22; i >= 0; i--) { if (dv.getUint32(i, true) === 0x06054b50) { eocd = i; break; } }
    const p = dv.getUint32(eocd + 16, true);                       // first central-directory entry
    const csize = dv.getUint32(p + 20, true), lho = dv.getUint32(p + 42, true);
    const start = lho + 30 + dv.getUint16(lho + 26, true) + dv.getUint16(lho + 28, true);
    const stream = new Blob([buf.subarray(start, start + csize)]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
    text = await new Response(stream).text();
    window.__scfText = text;
  }
  const lines = text.split('\n');
  const H = lines[0].replace(/\r/g, '').split(',').map(s => s.replace(/"/g, ''));
  const need = ['YY1', 'Y1', 'WGT', 'AGE', 'AGECL', 'EDCL', 'OCCAT1', 'INCOME', 'NETWORTH', 'ASSET', 'DEBT', 'HOUSES', 'HHOUSES',
    'HOMEEQ', 'ORESRE', 'NNRESRE', 'BUS', 'HBUS', 'RETQLIQ', 'HRETQLIQ', 'STOCKS', 'HSTOCKS', 'NMMF', 'HNMMF', 'EQUITY',
    'HEQUITY', 'FIN', 'NFIN', 'LIQ', 'CDS', 'BOND', 'SAVBND', 'CASHLI', 'OTHMA', 'OTHFIN', 'VEHIC', 'OTHNFIN', 'NWCAT'];
  const ix = need.map(n => H.indexOf(n));
  if (ix.some(i => i < 0)) throw new Error('missing column ' + need[ix.findIndex(i => i < 0)]);
  const rows = [];
  for (let k = 1; k < lines.length; k++) {
    if (!lines[k] || lines[k].length < 10) continue;
    const c = lines[k].split(',');
    const r = {};
    for (let j = 0; j < need.length; j++) r[need[j]] = parseFloat(c[ix[j]]);
    rows.push(r);
  }
  window.__scfRows = rows;
  return rows;
}

function W(rows) { let s = 0; for (const r of rows) s += r.WGT; return s; }
function wshare(rows, cond) { let a = 0, t = 0; for (const r of rows) { t += r.WGT; if (cond(r)) a += r.WGT; } return a / t; }
function wmean(rows, f) { let a = 0, t = 0; for (const r of rows) { t += r.WGT; a += r.WGT * f(r); } return a / t; }
function wq(rows, f, q) {
  const a = rows.map(r => [f(r), r.WGT]).sort((x, y) => x[0] - y[0]);
  const tot = a.reduce((s, x) => s + x[1], 0);
  let c = 0;
  for (const [v, w] of a) { c += w; if (c >= q * tot) return v; }
  return a[a.length - 1][0];
}
const R4 = x => Math.round(x * 10000) / 10000;
const CATS = {
  home: r => r.HOUSES,
  retirement_accounts: r => r.RETQLIQ,
  business: r => r.BUS,
  investments_outside_retirement: r => r.STOCKS + r.NMMF + r.BOND + r.SAVBND + r.OTHMA,
  other_real_estate: r => r.ORESRE + r.NNRESRE,
  cash: r => r.LIQ + r.CDS,
  other: r => r.CASHLI + r.OTHFIN + r.VEHIC + r.OTHNFIN,
};
function profile(rows) {
  const out = { rows: rows.length, families_in_sample_approx: Math.round(rows.length / 5), households: Math.round(W(rows)) };
  out.median_networth = wq(rows, r => r.NETWORTH, 0.5);
  out.mean_networth = Math.round(wmean(rows, r => r.NETWORTH));
  out.median_income = wq(rows, r => r.INCOME, 0.5);
  out.have = {
    home: R4(wshare(rows, r => r.HHOUSES === 1)),
    retirement_accounts: R4(wshare(rows, r => r.HRETQLIQ === 1)),
    business: R4(wshare(rows, r => r.HBUS === 1)),
    direct_stocks: R4(wshare(rows, r => r.HSTOCKS === 1)),
    direct_mutual_funds: R4(wshare(rows, r => r.HNMMF === 1)),
    any_stock_equity: R4(wshare(rows, r => r.HEQUITY === 1)),
    other_real_estate: R4(wshare(rows, r => (r.ORESRE + r.NNRESRE) > 0)),
    home_and_retirement_both: R4(wshare(rows, r => r.HHOUSES === 1 && r.HRETQLIQ === 1)),
    home_or_retirement: R4(wshare(rows, r => r.HHOUSES === 1 || r.HRETQLIQ === 1)),
  };
  const totA = wmean(rows, r => r.ASSET);
  out.aggregate_share_of_assets = {}; out.mean_household_share_of_assets = {}; out.largest_asset_is = {};
  let chk = 0;
  for (const [k, f] of Object.entries(CATS)) {
    out.aggregate_share_of_assets[k] = R4(wmean(rows, f) / totA);
    out.mean_household_share_of_assets[k] = R4(wmean(rows, r => r.ASSET > 0 ? f(r) / r.ASSET : 0));
    chk += wmean(rows, f);
  }
  out.category_sum_over_assets = R4(chk / totA);
  const big = r => { let bk = null, bv = -1; for (const [k, f] of Object.entries(CATS)) { const v = f(r); if (v > bv) { bv = v; bk = k; } } return bk; };
  for (const k of Object.keys(CATS)) out.largest_asset_is[k] = R4(wshare(rows, r => big(r) === k));
  out.home_plus_retirement_at_least_half_of_assets = R4(wshare(rows, r => (r.HOUSES + r.RETQLIQ) >= 0.5 * r.ASSET));
  out.business_at_least_half_of_assets = R4(wshare(rows, r => r.BUS >= 0.5 * r.ASSET));
  out.work_status = {
    works_for_someone_else: R4(wshare(rows, r => r.OCCAT1 === 1)),
    self_employed_or_partnership: R4(wshare(rows, r => r.OCCAT1 === 2)),
    retired_disabled_student_homemaker: R4(wshare(rows, r => r.OCCAT1 === 3)),
    other_not_working: R4(wshare(rows, r => r.OCCAT1 === 4)),
  };
  out.age = {
    median: wq(rows, r => r.AGE, 0.5), p25: wq(rows, r => r.AGE, 0.25), p75: wq(rows, r => r.AGE, 0.75),
    under_35: R4(wshare(rows, r => r.AGE < 35)), under_45: R4(wshare(rows, r => r.AGE < 45)),
    age_55_plus: R4(wshare(rows, r => r.AGE >= 55)), age_65_plus: R4(wshare(rows, r => r.AGE >= 65)),
  };
  out.college_degree = R4(wshare(rows, r => r.EDCL === 4));
  out.income_under_100k = R4(wshare(rows, r => r.INCOME < 100000));
  out.income_under_200k = R4(wshare(rows, r => r.INCOME < 200000));
  out.medians_among_holders = {
    home_value: wq(rows.filter(r => r.HHOUSES === 1), r => r.HOUSES, 0.5),
    home_equity: wq(rows.filter(r => r.HHOUSES === 1), r => r.HOMEEQ, 0.5),
    retirement_accounts: wq(rows.filter(r => r.HRETQLIQ === 1), r => r.RETQLIQ, 0.5),
    business: rows.some(r => r.HBUS === 1) ? wq(rows.filter(r => r.HBUS === 1), r => r.BUS, 0.5) : null,
  };
  return out;
}
async function scfAnalysis() {
  const rows = await scfLoad();
  const M = rows.filter(r => r.NETWORTH >= 1e6);
  const tier = (lo, hi) => rows.filter(r => r.NETWORTH >= lo && r.NETWORTH < hi);
  const res = { source: 'Federal Reserve Board, 2025 SCF Summary Extract Public Data (SCFP2025.csv)', rows_total: rows.length };
  res.validation_all_families = {
    households: Math.round(W(rows)),
    median_networth: wq(rows, r => r.NETWORTH, 0.5), mean_networth: Math.round(wmean(rows, r => r.NETWORTH)),
    median_income: wq(rows, r => r.INCOME, 0.5), mean_income: Math.round(wmean(rows, r => r.INCOME)),
    own_home: R4(wshare(rows, r => r.HHOUSES === 1)), have_retirement_accounts: R4(wshare(rows, r => r.HRETQLIQ === 1)),
    have_business: R4(wshare(rows, r => r.HBUS === 1)), have_direct_stocks: R4(wshare(rows, r => r.HSTOCKS === 1)),
    nwcat_75_90: { median: wq(rows.filter(r => r.NWCAT === 4), r => r.NETWORTH, 0.5), mean: Math.round(wmean(rows.filter(r => r.NWCAT === 4), r => r.NETWORTH)), min: Math.min(...rows.filter(r => r.NWCAT === 4).map(r => r.NETWORTH)) },
    nwcat_90_100: { median: wq(rows.filter(r => r.NWCAT === 5), r => r.NETWORTH, 0.5), mean: Math.round(wmean(rows.filter(r => r.NWCAT === 5), r => r.NETWORTH)), min: Math.min(...rows.filter(r => r.NWCAT === 5).map(r => r.NETWORTH)) },
    networth_percentiles: { p50: wq(rows, r => r.NETWORTH, 0.5), p75: wq(rows, r => r.NETWORTH, 0.75), p80: wq(rows, r => r.NETWORTH, 0.8), p90: wq(rows, r => r.NETWORTH, 0.9), p95: wq(rows, r => r.NETWORTH, 0.95), p99: wq(rows, r => r.NETWORTH, 0.99) },
  };
  const allW = W(rows), mW = W(M);
  res.millionaires = {
    definition: 'household net worth >= $1,000,000 (home equity included), 2025 dollars',
    households: Math.round(mW), share_of_all_households: R4(mW / allW), one_in: R4(allW / mW),
    without_home_equity: { households: Math.round(W(rows.filter(r => r.NETWORTH - r.HOMEEQ >= 1e6))), share_of_all_households: R4(W(rows.filter(r => r.NETWORTH - r.HOMEEQ >= 1e6)) / allW) },
    retirement_accounts_alone_1m_plus: { households: Math.round(W(M.filter(r => r.RETQLIQ >= 1e6))), share_of_millionaires: R4(W(M.filter(r => r.RETQLIQ >= 1e6)) / mW) },  // M = millionaire households only (fixed after the Dec 6 run, see scf_results.json _notes)
    tiers_share_of_millionaires: {
      '1m_to_2m': R4(W(tier(1e6, 2e6)) / mW), '2m_to_5m': R4(W(tier(2e6, 5e6)) / mW), '5m_to_10m': R4(W(tier(5e6, 1e7)) / mW),
      '10m_to_25m': R4(W(tier(1e7, 2.5e7)) / mW), '25m_plus': R4(W(tier(2.5e7, Infinity)) / mW),
    },
    share_of_each_age_group_that_is_millionaire: {
      under_35: R4(wshare(rows.filter(r => r.AGE < 35), r => r.NETWORTH >= 1e6)), '35_44': R4(wshare(rows.filter(r => r.AGE >= 35 && r.AGE < 45), r => r.NETWORTH >= 1e6)),
      '45_54': R4(wshare(rows.filter(r => r.AGE >= 45 && r.AGE < 55), r => r.NETWORTH >= 1e6)), '55_64': R4(wshare(rows.filter(r => r.AGE >= 55 && r.AGE < 65), r => r.NETWORTH >= 1e6)),
      '65_74': R4(wshare(rows.filter(r => r.AGE >= 65 && r.AGE < 75), r => r.NETWORTH >= 1e6)), '75_plus': R4(wshare(rows.filter(r => r.AGE >= 75), r => r.NETWORTH >= 1e6)),
    },
    share_of_work_status_group_that_is_millionaire: {
      works_for_someone_else: R4(wshare(rows.filter(r => r.OCCAT1 === 1), r => r.NETWORTH >= 1e6)),
      self_employed_or_partnership: R4(wshare(rows.filter(r => r.OCCAT1 === 2), r => r.NETWORTH >= 1e6)),
      retired_etc: R4(wshare(rows.filter(r => r.OCCAT1 === 3), r => r.NETWORTH >= 1e6)),
    },
    share_of_business_owners_that_is_millionaire: R4(wshare(rows.filter(r => r.HBUS === 1), r => r.NETWORTH >= 1e6)),
    share_of_non_business_owners_that_is_millionaire: R4(wshare(rows.filter(r => r.HBUS !== 1), r => r.NETWORTH >= 1e6)),
    profile_all_millionaires: profile(M),
    profile_1m_to_5m: profile(tier(1e6, 5e6)),
    profile_5m_to_10m: profile(tier(5e6, 1e7)),
    profile_10m_plus: profile(tier(1e7, Infinity)),
    profile_25m_plus: profile(tier(2.5e7, Infinity)),
  };
  res.non_millionaires_profile = profile(rows.filter(r => r.NETWORTH < 1e6));
  return res;
}
await scfAnalysis()
