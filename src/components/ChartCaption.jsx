import { useState } from 'react';

// ── Shared chart source attribution ──────────────────────────────────────────
// Every chart that shows numbers a reader might quote says where they come from,
// in as few words as possible ("Ember", "Comtrade"). Clicking the name unfolds
// the full source names, with links, and any caveat.

// Reliability tiers:
//   high   : official statistics (national statistics, or the system operator's own)
//   medium : declared or modelled figures; right order of magnitude, not audited
//   low    : incomplete coverage; treat as indicative only
export function getSourceMeta(src) {
  if (!src) return { short: '', rel: null, note: '' };
  // Accents stripped so "TEİAŞ" matches "teias".
  const s = src.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  // Hourly load as reported by each system operator.
  if (s.includes('entso-e') && s.includes('total load')) return { short: 'ENTSO-E', rel: 'high', note: '', url: 'https://transparency.entsoe.eu' };
  // Norway's peaks (equal to Statnett's published records) and Ukraine's scheduled
  // exchanges (equal to the regulator's totals): not the physical-flow files below.
  if (s.includes('entso-e') && s.includes('power statistics')) return { short: 'ENTSO-E', rel: 'high', note: '', url: 'https://www.entsoe.eu/data/power-stats/' };
  if (s.includes('entso-e') && s.includes('scheduled')) return { short: 'ENTSO-E', rel: 'high', note: '', url: 'https://transparency.entsoe.eu' };
  // Grid-operator data, but some cross-border flows are under-counted and annual
  // totals miss generators (docs/TRADE_AUDIT.md, public/data/methodology.md).
  if (s.includes('entso-e'))                    return { short: 'ENTSO-E',     rel: 'low',     url: 'https://transparency.entsoe.eu',
    note: /capacity|generation/.test(s) ? 'Small and embedded plants may be missing' : 'Some cross-border flows are under-counted' };
  // The pool's bulletins and member returns; national sources that use them for partners
  // ("KNBS; EAPP bulletins by partner") keep their own name.
  if (/^eapp\b/.test(s))                          return { short: 'EAPP',        rel: 'high',   note: 'Eastern Africa Power Pool', url: 'https://eappool.org' };
  if (s.includes('epias'))                        return { short: 'EPİAŞ',       rel: 'high',   note: 'Official Turkish market operator data', url: 'https://seffaflik.epias.com.tr' };
  if (s.includes('teias'))                        return { short: 'TEİAŞ',       rel: 'high',   note: 'Official Turkish TSO data', url: 'https://www.teias.gov.tr/turkiye-elektrik-uretim-iletim-istatistikleri' };
  if (s.includes('grid-india'))                   return { short: 'Grid-India',  rel: 'high',   note: '', url: 'https://grid-india.in' };
  if (/\bcerc\b/.test(s))                         return { short: 'CERC',        rel: 'high',   note: 'Indian regulator, from Grid-India monthly reports', url: 'https://cercind.gov.in' };
  if (/\bcea\b/.test(s))                          return { short: 'CEA',         rel: 'high',   note: 'Central Electricity Authority of India', url: 'https://cea.nic.in' };
  if (s.includes('eia-930'))                      return { short: 'EIA',         rel: 'high',   note: '', url: 'https://www.eia.gov/electricity/gridmonitor/' };
  if (/^neso\b/.test(s))                          return { short: 'NESO',        rel: 'high',   note: '', url: 'https://www.neso.energy/data-portal/historic-demand-data' };
  // Only sources that are Eurostat's: others cite it as a route (Destatis via Comext).
  if (/^eurostat\b/.test(s))                      return { short: 'Eurostat',    rel: 'high',   note: '',
    url: `https://ec.europa.eu/eurostat/databrowser/view/${s.match(/nrg_[a-z0-9_]+/)?.[0] ?? 'nrg_pc_204'}/default/table` };
  // The older tariff table: several sources, not checked country by country.
  if (s.includes('globalpetrolprices'))           return { short: 'Approximate', rel: 'medium', note: 'Approximate figures from several sources, being replaced country by country' };
  // Georgia's grid operator (balances, trade by partner).
  if (s.startsWith('gse'))                        return { short: 'GSE',         rel: 'high',   note: '', url: 'https://www.gse.com.ge' };
  // OWID's strings also name Ember, so they are matched first. Shown as "OWID"
  // alone: "Ember · OWID/Ember" read as a duplicate; the hover has the full name.
  if (s.includes('owid') || s.includes('our world in data')) return { short: 'OWID',        rel: 'medium', note: 'Cross-validated estimates; small countries may be approximate', url: 'https://ourworldindata.org/energy' };
  if (s.includes('ember'))                        return { short: 'Ember',       rel: 'high',   note: 'National statistics compiled by Ember', url: 'https://ember-energy.org/data/yearly-electricity-data/' };
  if (s.includes('siat'))                         return { short: 'SIAT',        rel: 'high',   note: 'Statistics Agency of Uzbekistan', url: 'https://stat.uz' };
  if (s.includes('armstat'))                      return { short: 'ArmStat',     rel: 'high',   note: '', url: 'https://armstat.am/en/?nid=586' };
  if (s.includes('state statistical committee of azerbaijan') || /^ssc\b/.test(s))
                                                  return { short: 'SSC',         rel: 'high',   note: '', url: 'https://stat.gov.az/source/balance_fuel/' };
  if (s.includes('comtrade'))                     return { short: 'Comtrade',    rel: 'medium', note: 'Customs declarations, not metered flows; a year with no declaration reads as zero', url: 'https://comtradeplus.un.org' };
  if (s.includes('wdi') || s.includes('world bank')) return { short: 'WDI',      rel: 'medium', note: 'Per-capita electricity use × population', url: 'https://data.worldbank.org' };
  if (s.includes('grid review') || s.includes('status review') || s.includes('system review')) return { short: 'Grid review', rel: 'low', note: 'Desk review of national grid documentation; no bilateral time series' };
  // Unknown source: assume a named official/national source, shown as its first
  // three words with no reliability flag.
  const head = src.split(/—|\(|·|,|;|:/)[0].trim();
  return { short: head.split(/\s+/).slice(0, 3).join(' '), rel: null, note: '' };
}

const _REL_STYLE = {
  high:   { color: '#1A9060', label: 'Official'   },
  medium: { color: '#B87820', label: 'Estimated'  },
  low:    { color: '#B84040', label: 'Incomplete' },
};

/** Reliability badge ("Estimated", "Incomplete"); details go in `title`. */
export function RelFlag({ rel, title }) {
  const s = _REL_STYLE[rel];
  if (!s) return null;
  return (
    <span title={title} style={{
      marginLeft: 6, display: 'inline-flex', alignItems: 'center', gap: 2, fontStyle: 'normal',
      fontSize: '0.4rem', padding: '1px 5px', borderRadius: 3,
      background: `${s.color}18`, color: s.color, fontWeight: 700, letterSpacing: '0.3px',
    }}>
      <span style={{ fontSize: '0.46rem', lineHeight: 1 }}>●</span>{s.label}
    </span>
  );
}

const _RANK = { high: 0, medium: 1, low: 2 };

// Worst reliability wins: a chart mixing metered ENTSO-E data with Comtrade
// customs declarations is only as trustworthy as its weakest input, so the
// badge must not advertise the best one.
function weakest(metas) {
  let worst = null;
  for (const m of metas) {
    if (!m.rel) continue;
    if (!worst || _RANK[m.rel] > _RANK[worst.rel]) worst = m;
  }
  return worst;
}

/**
 * Source caption for a chart: short source name(s) and a reliability badge when
 * the data are not official. Clicking the names unfolds the full sources (with
 * links), what is missing and any caveat. When part of the chart has no data,
 * the badge reads "Incomplete".
 *
 * @param source   single source string (country-level charts)
 * @param sources  array of source strings (region charts aggregate members)
 * @param missing  what the chart lacks: ISO codes or "Wind 2015-2016" (string or array)
 * @param extra    longer caveat, shown when unfolded (line breaks kept)
 * @param label    text to show instead of the short source names
 */
export default function ChartCaption({ source, sources, missing, extra, label, t }) {
  const [open, setOpen] = useState(false);
  const list = (sources?.length ? sources : [source]).filter(Boolean);
  const gaps = [missing].flat().filter(Boolean);
  if (!list.length && !gaps.length) return null;

  const uniq = [...new Set(list)];
  const metas = uniq.map(getSourceMeta);
  const worst = gaps.length ? 'low' : weakest(metas)?.rel;
  // Two names at most on screen ("TEİAŞ, Ember +2"); the details list them all.
  const names = metas.map(m => m.short).filter((v, i, a) => v && a.indexOf(v) === i);
  const shown = label || (names.slice(0, 2).join(', ') + (names.length > 2 ? ` +${names.length - 2}` : '')) || 'Sources';
  const notes = [...new Set(metas.filter(m => m.rel && m.rel !== 'high' && m.note).map(m => m.note))];

  return (
    <div style={{ margin: '6px 0 0' }}>
      <button type="button" onClick={() => setOpen(o => !o)} aria-expanded={open}
        style={{
          display: 'inline-flex', alignItems: 'center', gap: 3, padding: 0, border: 'none', background: 'none',
          cursor: 'pointer', fontFamily: 'inherit', fontSize: '0.5rem', lineHeight: 1.45, fontStyle: 'italic',
          color: t.lblMuted, textAlign: 'left',
        }}>
        <span style={{ textDecoration: 'underline', textDecorationStyle: 'dotted', textUnderlineOffset: 2 }}>{shown}</span>
        <span aria-hidden="true" style={{ fontStyle: 'normal', fontSize: '0.45rem' }}>{open ? '▾' : '▸'}</span>
        {worst && worst !== 'high' && <RelFlag rel={worst} />}
      </button>
      {open && (
        <div style={{
          marginTop: 4, padding: '4px 0 4px 8px', borderLeft: `2px solid ${t.panelBorder}`,
          fontSize: '0.52rem', lineHeight: 1.5, color: t.lblMuted, display: 'flex', flexDirection: 'column', gap: 3,
        }}>
          {gaps.length > 0 && <div>No data: {gaps.join(', ')}</div>}
          {uniq.map((src, i) => {
            // Some source strings in the data files carry a long dash ("Ember — Yearly ..."): shown as a comma.
            const text = src.replace(/\s+—\s+/g, ', ');
            return (
              <div key={src}>
                {metas[i].url
                  ? <a href={metas[i].url} target="_blank" rel="noopener noreferrer"
                      style={{ color: 'rgba(74,143,204,0.9)', textDecoration: 'none' }}>{text} <span aria-hidden="true">↗</span></a>
                  : <span style={{ color: t.lbl }}>{text}</span>}
              </div>
            );
          })}
          {notes.map(n => <div key={n}>{n}</div>)}
          {extra && <div style={{ whiteSpace: 'pre-line' }}>{extra}</div>}
        </div>
      )}
    </div>
  );
}
