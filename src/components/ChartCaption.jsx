// ── Shared chart source attribution ──────────────────────────────────────────
// Every chart that shows numbers a reader might quote says where they come from,
// in as few words as possible ("Ember", "Comtrade"). The full source names and
// any caveat live in the hover tooltip, not on screen.

// Reliability tiers:
//   high   : official statistics (national statistics, or the system operator's own)
//   medium : declared or modelled figures; right order of magnitude, not audited
//   low    : incomplete coverage; treat as indicative only
export function getSourceMeta(src) {
  if (!src) return { short: '', rel: null, note: '' };
  // Accents stripped so "TEİAŞ" matches "teias".
  const s = src.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  // Grid-operator data, but some cross-border flows are under-counted and annual
  // totals miss generators (docs/TRADE_AUDIT.md, public/data/methodology.md).
  if (s.includes('entso-e'))                      return { short: 'ENTSO-E',     rel: 'low',
    note: /capacity|generation/.test(s) ? 'Small and embedded plants may be missing' : 'Some cross-border flows are under-counted' };
  if (s.includes('eapp'))                         return { short: 'EAPP',        rel: 'high',   note: 'Official annual interconnection statistics' };
  if (s.includes('epias'))                        return { short: 'EPİAŞ',       rel: 'high',   note: 'Official Turkish market operator data' };
  if (s.includes('teias'))                        return { short: 'TEİAŞ',       rel: 'high',   note: 'Official Turkish TSO data' };
  // Georgia's capacity source names the World Bank repository: not WDI.
  if (s.startsWith('gse'))                        return { short: 'GSE',         rel: null,     note: '' };
  // OWID's strings also name Ember, so they are matched first. Shown as "OWID"
  // alone: "Ember · OWID/Ember" read as a duplicate; the hover has the full name.
  if (s.includes('owid') || s.includes('our world in data')) return { short: 'OWID',        rel: 'medium', note: 'Cross-validated estimates; small countries may be approximate' };
  if (s.includes('ember'))                        return { short: 'Ember',       rel: 'high',   note: 'National statistics compiled by Ember' };
  if (s.includes('siat'))                         return { short: 'SIAT',        rel: 'high',   note: 'National Statistics Committee of Uzbekistan' };
  if (s.includes('armstat'))                      return { short: 'IEA/Armstat', rel: null,     note: '' };
  if (s.includes('comtrade'))                     return { short: 'Comtrade',    rel: 'medium', note: 'Customs declarations, not metered flows; a year with no declaration reads as zero' };
  if (s.includes('wdi') || s.includes('world bank')) return { short: 'WDI',      rel: 'medium', note: 'Per-capita electricity use × population' };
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
 * the data are not official. When part of the chart has no data, the badge
 * reads "Incomplete" and the hover lists what is missing.
 *
 * @param source   single source string (country-level charts)
 * @param sources  array of source strings (region charts aggregate members)
 * @param missing  what the chart lacks: ISO codes or "Wind 2015-2016" (string or array)
 * @param extra    longer caveat, shown on hover only
 */
export default function ChartCaption({ source, sources, missing, extra, t }) {
  const list = (sources?.length ? sources : [source]).filter(Boolean);
  const gaps = [missing].flat().filter(Boolean);
  if (!list.length && !gaps.length) return null;

  const uniq = [...new Set(list)];
  const metas = uniq.map(getSourceMeta);
  const worst = gaps.length ? 'low' : weakest(metas)?.rel;
  // Two names at most on screen ("TEİAŞ · Ember +2"); the hover lists them all.
  const names = metas.map(m => m.short).filter((v, i, a) => v && a.indexOf(v) === i);
  const label = names.slice(0, 2).join(' · ') + (names.length > 2 ? ` +${names.length - 2}` : '');
  const notes = [...new Set(metas.filter(m => m.rel && m.rel !== 'high' && m.note).map(m => m.note))];
  const tip = [gaps.length && `No data: ${gaps.join(', ')}`, ...uniq, ...notes, extra].filter(Boolean).join('\n');

  return (
    <p title={tip} style={{ margin: '6px 0 0', fontSize: '0.5rem', color: t.lblMuted, lineHeight: 1.45, fontStyle: 'italic' }}>
      {label}
      {worst && worst !== 'high' && <RelFlag rel={worst} />}
    </p>
  );
}
