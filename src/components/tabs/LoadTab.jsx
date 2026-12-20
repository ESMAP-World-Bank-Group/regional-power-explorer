import { dataPath } from '../../utils/paths';
import { fetchData } from '../../utils/dataCache';
import { useState, useEffect, useMemo, useRef } from 'react';
import { getT } from '../../constants';
import ChartCaption from '../ChartCaption';
import { latestPeak } from '../../utils/supplyPeak';
import {
  downloadBlob, GRANULARITIES, GRANULARITY_LABEL, AXIS_TITLE,
  dayOf, hourTimestampLabel, fmtValue, getPeriods, periodOptionLabel,
  defaultRange, rangeLabel, computeStats, getChartPoints,
} from './chartHelpers';
import { KpiCard, SeriesChart, ChartTooltip } from './MarketChartComponents';

// Useful external electricity-demand data sources; the last field marks a
// source that covers ENTSO-E countries only.
const DEMAND_LINKS = [
  ['Ember', 'https://ember-energy.org/data/', 'Electricity demand & generation by country, yearly'],
  ['Our World in Data', 'https://ourworldindata.org/electricity-mix', 'Electricity consumption, totals & per capita'],
  ['ENTSO-E Transparency', 'https://transparency.entsoe.eu', 'Hourly actual load & forecasts, Europe', true],
  ['IEA Electricity', 'https://www.iea.org/data-and-statistics', 'Global electricity statistics & demand'],
];

const ISO3_TO_ISO2 = {
  TUR:'TR', ROU:'RO', BGR:'BG', GEO:'GE', ARM:'AM', AZE:'AZ',
  SEN:'SN', GMB:'GM', GNB:'GW', GIN:'GN', SLE:'SL', LBR:'LR', CIV:'CI', GHA:'GH',
  TGO:'TG', BEN:'BJ', NGA:'NG', NER:'NE', MLI:'ML', BFA:'BF', MRT:'MR', CPV:'CV',
  CMR:'CM', CAF:'CF', TCD:'TD', COD:'CD', COG:'CG', GAB:'GA', GNQ:'GQ', STP:'ST',
  EGY:'EG', LBY:'LY', SDN:'SD', SSD:'SS', ETH:'ET', DJI:'DJ', KEN:'KE', TZA:'TZ',
  SOM:'SO', UGA:'UG', RWA:'RW', BDI:'BI',
  ZAF:'ZA', ZWE:'ZW', ZMB:'ZM', BWA:'BW', MOZ:'MZ', MWI:'MW', NAM:'NA', LSO:'LS',
  SWZ:'SZ', MDG:'MG', AGO:'AO',
  MAR:'MA', DZA:'DZ', TUN:'TN', JOR:'JO', LBN:'LB', SYR:'SY', IRQ:'IQ', SAU:'SA',
  YEM:'YE', OMN:'OM', ARE:'AE', QAT:'QA', BHR:'BH', KWT:'KW', PSE:'PS',
  ALB:'AL', BIH:'BA', MKD:'MK', MNE:'ME', SRB:'RS', KOS:'XK',
  IND:'IN', PAK:'PK', BGD:'BD', LKA:'LK', NPL:'NP', BTN:'BT', AFG:'AF', MDV:'MV',
  KAZ:'KZ', KGZ:'KG', TJK:'TJ', TKM:'TM', UZB:'UZ',
  // European Union
  AUT:'AT', BEL:'BE', HRV:'HR', CYP:'CY', CZE:'CZ', DNK:'DK', EST:'EE',
  FIN:'FI', FRA:'FR', DEU:'DE', GRC:'GR', HUN:'HU', IRL:'IE', ITA:'IT',
  LVA:'LV', LTU:'LT', LUX:'LU', MLT:'MT', NLD:'NL', POL:'PL', PRT:'PT',
  SVK:'SK', SVN:'SI', ESP:'ES', SWE:'SE',
  // SIEPAC
  GTM:'GT', HND:'HN', SLV:'SV', NIC:'NI', CRI:'CR', PAN:'PA',
  // ASEAN (fallback if supply JSON demand field is empty)
  BRN:'BN', KHM:'KH', IDN:'ID', LAO:'LA', MYS:'MY', MMR:'MM',
  PHL:'PH', SGP:'SG', THA:'TH', VNM:'VN',
};

// ENTSO-E countries: the 'entsoe' region of regions.json, plus Kosovo. They get
// the Transparency Platform link.
const ENTSOE_ISO3 = new Set([
  'ALB','AUT','BEL','BIH','BGR','HRV','CYP','CZE','DNK','EST','FIN','FRA','DEU',
  'GRC','HUN','ISL','IRL','ITA','LVA','LTU','LUX','MDA','MNE','NLD','MKD','NOR',
  'POL','PRT','ROU','SRB','SVK','SVN','ESP','SWE','CHE','TUR','UKR','GBR','KOS',
]);

// The daily load profile is the country's own, measured: `load_profile` in its
// supply file ({source, year, note, unit: 'MW', weekday: [24 hourly values]}).
// A country without one shows none. (Until December 2026 every ENTSO-E country,
// Türkiye included, showed one generic European shape.)


function linearFit(pts) {
  const n = pts.length;
  if (n < 2) return null;
  const sx  = pts.reduce((s, [x])    => s + x,     0);
  const sy  = pts.reduce((s, [, y])  => s + y,     0);
  const sxy = pts.reduce((s, [x, y]) => s + x * y, 0);
  const sxx = pts.reduce((s, [x])    => s + x * x, 0);
  const denom = n * sxx - sx * sx;
  if (!denom) return null;
  const m = (n * sxy - sx * sy) / denom;
  const b = (sy - m * sx) / n;
  return { m, b };
}

function fmtTWh(v) {
  if (v >= 1000) return `${(v / 1000).toFixed(1)}k`;
  if (v >= 10)   return v.toFixed(0);
  return v.toFixed(1);
}

// KPI cards: full figure ("2,083 TWh"); the axis keeps the short form.
function fmtKpiTWh(v) {
  return v >= 10 ? Math.round(v).toLocaleString('en-US') : v.toFixed(1);
}

// A fiscal year starting in July 2024 is labelled "2024-25"; its point sits on 2024.
const fyLabel = y => `${y}-${String(y + 1).slice(2)}`;

function TrendChart({ historical, projected, fiscal, t }) {
  if (!historical.length) return null;
  const all     = [...historical, ...projected];
  const years   = all.map(([y]) => y);
  const vals    = all.map(([, v]) => v);
  const minYear = Math.min(...years), maxYear = Math.max(...years);
  const maxVal  = Math.max(...vals) * 1.12;
  const W = 226, H = 72, pL = 34, pR = 6, pT = 6, pB = 18;
  const iW = W - pL - pR, iH = H - pT - pB;
  const toX = y => pL + ((y - minYear) / (maxYear - minYear || 1)) * iW;
  const toY = v => pT + iH - (v / maxVal) * iH;
  const histPts = historical.map(([y, v]) => `${toX(y).toFixed(1)},${toY(v).toFixed(1)}`).join(' ');
  const projStart = historical[historical.length - 1];
  const projPts = projected.length
    ? [`${toX(projStart[0]).toFixed(1)},${toY(projStart[1]).toFixed(1)}`,
       ...projected.map(([y, v]) => `${toX(y).toFixed(1)},${toY(v).toFixed(1)}`)].join(' ')
    : null;
  const tickVals = [0, +(maxVal * 0.5).toFixed(1), +maxVal.toFixed(1)];
  const midProjYear = projected.length ? projected[Math.floor(projected.length / 2)][0] : null;
  const midProjVal  = projected.length ? projected[Math.floor(projected.length / 2)][1] : null;

  return (
    <svg width="100%" viewBox={`0 0 ${W} ${H}`} style={{ display: 'block', overflow: 'visible' }}>
      {tickVals.map(v => {
        const y = toY(v);
        return (
          <g key={v}>
            <line x1={pL} y1={y} x2={pL + iW} y2={y}
              stroke={t.panelBorder} strokeWidth={0.26} strokeDasharray="2,2" />
            <text x={pL - 2} y={y + 3} textAnchor="end" fill={t.lblMuted} fontSize={4.2}>
              {fmtTWh(v)}
            </text>
          </g>
        );
      })}
      <text transform={`translate(8, ${pT + iH / 2}) rotate(-90)`}
        textAnchor="middle" fill={t.lblMuted} fontSize={3.9}>TWh/yr</text>
      <polyline points={histPts} fill="none" stroke="#3887C4"
        strokeWidth={0.8} strokeLinejoin="round" strokeLinecap="round" />
      {projPts && (
        <>
          <polyline points={projPts} fill="none" stroke="#3887C4"
            strokeWidth={0.75} strokeDasharray="4,3" strokeLinejoin="round"
            strokeLinecap="round" opacity={0.55} />
          {midProjVal != null && (
            <text x={toX(midProjYear)} y={toY(midProjVal) - 5}
              textAnchor="middle" fill={t.lblMuted} fontSize={3.9} fontStyle="italic">
              projected
            </text>
          )}
        </>
      )}
      {[minYear, Math.round((minYear + maxYear) / 2), maxYear].map(yr => (
        <text key={yr} x={toX(yr)} y={H - 2} textAnchor="middle" fill={t.lblMuted} fontSize={3.75}>
          {fiscal ? fyLabel(yr) : yr}
        </text>
      ))}
    </svg>
  );
}

// profile: 24 hourly values in MW (hour 0 = midnight to 1 am, local time); a
// missing hour is null and breaks the line. reference: optional second profile
// drawn dashed (the year's average weekday). Hovering an hour shows its value.
function ProfileChart({ profile, reference, color, t }) {
  const W = 226, H = 64, pL = 34, pR = 6, pT = 6, pB = 18;
  const iW = W - pL - pR, iH = H - pT - pB;
  const all = [...profile, ...(reference || [])].filter(v => v != null);
  const maxV = (all.length ? Math.max(...all) : 1) * 1.08;
  const toX = i => pL + (i / 23) * iW;
  const toY = v => pT + iH - (v / maxV) * iH;
  // Runs of consecutive non-null hours, each drawn as its own line.
  const runs = arr => arr.reduce((acc, v, i) => {
    if (v == null) return acc;
    if (i === 0 || arr[i - 1] == null) acc.push([]);
    acc[acc.length - 1].push([toX(i), toY(v)]);
    return acc;
  }, []);
  const line = pts => pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
  const gw = v => (v / 1000 >= 10 ? (v / 1000).toFixed(0) : (v / 1000).toFixed(1));
  return (
    <svg width="100%" viewBox={`0 0 ${W} ${H}`} style={{ display: 'block', overflow: 'visible' }}>
      {[0, maxV / 2, maxV].map(v => (
        <g key={v}>
          <line x1={pL} y1={toY(v)} x2={pL + iW} y2={toY(v)}
            stroke={t.panelBorder} strokeWidth={0.26} strokeDasharray="2,2" />
          <text x={pL - 2} y={toY(v) + 3} textAnchor="end" fill={t.lblMuted} fontSize={4.2}>{gw(v)}</text>
        </g>
      ))}
      <text transform={`translate(8, ${pT + iH / 2}) rotate(-90)`}
        textAnchor="middle" fill={t.lblMuted} fontSize={3.9}>GW</text>
      {reference && runs(reference).map((r, k) => (
        <polyline key={`r${k}`} points={line(r)} fill="none" stroke={t.lblMuted}
          strokeWidth={0.6} strokeDasharray="2,2" opacity={0.7} />
      ))}
      {runs(profile).map((r, k) => (
        <g key={`p${k}`}>
          <polygon points={[`${r[0][0].toFixed(1)},${pT + iH}`, line(r), `${r[r.length - 1][0].toFixed(1)},${pT + iH}`].join(' ')}
            fill={color} opacity={0.12} />
          <polyline points={line(r)} fill="none" stroke={color}
            strokeWidth={0.8} strokeLinejoin="round" strokeLinecap="round" />
        </g>
      ))}
      {[0, 6, 12, 18, 23].map(h => (
        <text key={h} x={toX(h)} y={H - 3} textAnchor="middle" fill={t.lblMuted} fontSize={3.75}>
          {h}h
        </text>
      ))}
      {profile.map((v, h) => (
        <rect key={h} x={toX(h) - iW / 46} y={pT} width={iW / 23} height={iH} fill="transparent">
          <title>{`${h}:00 to ${h + 1}:00  ${v == null ? 'no data' : `${gw(v)} GW`}`}</title>
        </rect>
      ))}
    </svg>
  );
}

// What "demand" means when the file does not say: the explorer's definition.
const DEMAND_DEFINITION = 'Generation plus net imports, calendar year.';

// "2026-05" -> "May 2026"; "2025-07-28 15:00" -> "28 Jul 2025, 15:00".
function fmtWhen(s) {
  if (!s) return '';
  const [d, time] = s.split(' ');
  const parts = d.split('-');
  const dt = new Date(Date.UTC(+parts[0], +parts[1] - 1, +(parts[2] || 1)));
  const opts = parts.length === 2 ? { month: 'long', year: 'numeric' } : { day: 'numeric', month: 'short', year: 'numeric' };
  return dt.toLocaleDateString('en-GB', { ...opts, timeZone: 'UTC' }) + (time ? `, ${time}` : '');
}

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
  'August', 'September', 'October', 'November', 'December'];
const longDate = iso => new Date(`${iso}T00:00:00Z`).toLocaleDateString('en-GB',
  { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

// Mean of each hour over the given days, skipping missing hours.
function meanProfile(days) {
  return Array.from({ length: 24 }, (_, h) => {
    const v = days.map(d => d.vals[h]).filter(x => x != null);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  });
}

// ── Daily load profile. With a full year of hourly data (public/data/load/<ISO3>.json)
// the reader picks the day: average weekday or weekend day, the peak day, the
// lowest day, or any date, for the year or one month, and can download the hours.
// Without it, the supply file's average weekday is shown as is.
function DailyProfile({ iso, profile, t }) {
  const [load, setLoad]   = useState(undefined);   // undefined: loading; null: no file
  const [view, setView]   = useState('weekday');   // weekday | weekend | peak | low | day
  const [month, setMonth] = useState(0);           // 0 = whole year
  const [day, setDay]     = useState('');

  useEffect(() => {
    let off = false;
    fetchData(dataPath(`load/${iso}.json`))
      .then(d => { if (!off) setLoad(d); })
      .catch(() => { if (!off) setLoad(null); });
    return () => { off = true; };
  }, [iso]);

  const days = useMemo(() => {
    if (!load?.days) return null;
    const t0 = Date.parse(`${load.start}T00:00:00Z`);
    return load.days.map((vals, i) => {
      const dt = new Date(t0 + i * 86400000);
      return { date: dt.toISOString().slice(0, 10), dow: dt.getUTCDay(), month: dt.getUTCMonth() + 1, vals };
    });
  }, [load]);

  const sel = useMemo(() => {
    if (!days) return null;
    const pool = days.filter(d => !month || d.month === month);
    const complete = pool.filter(d => d.vals.filter(v => v != null).length >= 20);
    const period = month ? `${MONTHS[month - 1]} ${load.year}` : String(load.year);
    const pick = d => d && { values: d.vals, date: d.date };
    if (view === 'weekday') return { values: meanProfile(pool.filter(d => d.dow >= 1 && d.dow <= 5)), label: `Average weekday, ${period}` };
    if (view === 'weekend') return { values: meanProfile(pool.filter(d => d.dow === 0 || d.dow === 6)), label: `Average weekend day, ${period}` };
    if (view === 'peak') {
      const d = pool.reduce((b, x) => (Math.max(...x.vals.filter(v => v != null), -1) > Math.max(...(b?.vals.filter(v => v != null) ?? []), -1) ? x : b), null);
      return d && { ...pick(d), label: `Peak day, ${longDate(d.date)}` };
    }
    if (view === 'low') {
      const mean = x => x.vals.filter(v => v != null).reduce((a, b) => a + b, 0) / x.vals.filter(v => v != null).length;
      const d = complete.reduce((b, x) => (!b || mean(x) < mean(b) ? x : b), null);
      return d && { ...pick(d), label: `Lowest day, ${longDate(d.date)}` };
    }
    const d = days.find(x => x.date === day) || days.find(x => x.vals.some(v => v != null));
    return d && { ...pick(d), label: longDate(d.date) };
  }, [days, view, month, day, load]);

  const reference = useMemo(() => (days && (view !== 'weekday' || month)
    ? meanProfile(days.filter(d => d.dow >= 1 && d.dow <= 5)) : null), [days, view, month]);

  const download = () => {
    const rows = days.flatMap(d => d.vals.map((v, h) => `${d.date},${h},${v ?? ''}`));
    downloadBlob(['date,hour,demand_mw', ...rows].join('\n'), `hourly_load_${iso}_${load.year}.csv`, 'text/csv');
  };

  const select = {
    fontSize: '0.58rem', padding: '2px 5px', borderRadius: 4, fontFamily: 'inherit',
    border: `1px solid ${t.panelBorder}`, backgroundColor: t.panel, color: t.lbl, outline: 'none',
  };

  if (!days) {
    if (load === undefined) return null;
    return profile ? (
      <>
        <ProfileChart profile={profile.weekday} color="#74C0FC" t={t} />
        <p style={{ fontSize: '0.46rem', color: t.lblMuted, marginTop: 5, lineHeight: 1.5 }}>Average weekday, {profile.year}</p>
        <ChartCaption source={profile.source} extra={profile.note || undefined} t={t} />
      </>
    ) : <p style={{ fontSize: '0.62rem', color: t.muted, fontStyle: 'italic' }}>No data</p>;
  }

  return (
    <>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4, marginBottom: 6 }}>
        <select value={view} onChange={e => setView(e.target.value)} style={select} aria-label="Day shown">
          <option value="weekday">Average weekday</option>
          <option value="weekend">Average weekend day</option>
          <option value="peak">Peak day</option>
          <option value="low">Lowest day</option>
          <option value="day">Choose a day</option>
        </select>
        {view === 'day' ? (
          <input type="date" value={day || sel?.date || ''} min={days[0].date} max={days[days.length - 1].date}
            onChange={e => setDay(e.target.value)} style={select} aria-label="Date" />
        ) : (
          <select value={month} onChange={e => setMonth(+e.target.value)} style={select} aria-label="Period">
            <option value={0}>Whole year</option>
            {MONTHS.map((m, i) => <option key={m} value={i + 1}>{m}</option>)}
          </select>
        )}
      </div>
      {sel && <ProfileChart profile={sel.values} reference={reference} color="#74C0FC" t={t} />}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 5 }}>
        <span style={{ fontSize: '0.46rem', color: t.lblMuted }}>
          {sel?.label}{reference ? ', dashed: average weekday of the year' : ''}
        </span>
        <button title="Download hourly data (CSV)" onClick={download} style={{
          background: 'none', border: 'none', cursor: 'pointer', padding: '1px 3px', color: t.lblMuted,
          display: 'inline-flex', alignItems: 'center', opacity: 0.7,
        }}>
          <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>
          </svg>
        </button>
      </div>
      <ChartCaption source={load.source} extra={load.note || undefined} t={t} />
    </>
  );
}

// ── Annual demand — the Load tab's original (and still default) content:
// KPI cards, demand trend chart with the 2035 linear projection, and the
// country's measured daily load profile when its supply file has one.
function AnnualDemand({ iso, theme }) {
  const t = getT(theme);
  const [pts,     setPts]     = useState(null); // [[year, TWh]]
  const [peak,    setPeak]    = useState(null); // latest published peak, see utils/supplyPeak
  const [profile, setProfile] = useState(null); // supply file's load_profile
  // National grid demand on its own basis (India: CEA, fiscal year), shown beside
  // the annual demand and never merged into its series.
  const [gridDemand, setGridDemand] = useState(null);
  const [source,  setSource]  = useState(null); // data source label
  const [demandNote, setDemandNote] = useState(null); // what "demand" measures, on hover
  const [fiscal,  setFiscal]  = useState(false); // demand series by fiscal year (Bangladesh)
  const [loading, setLoading] = useState(false);
  const [error,   setError]   = useState(false);

  useEffect(() => {
    setLoading(true); setError(false); setPts(null); setPeak(null); setProfile(null); setGridDemand(null);
    setSource(null); setDemandNote(null); setFiscal(false);

    // Try supply JSON first (authoritative national source)
    fetchData(dataPath(`supply/${iso}.json`))
      .then(data => {
        // Peak and profile have their own sources and stand without the demand series.
        setPeak(latestPeak(data));
        if (data.load_profile?.weekday?.length === 24) setProfile(data.load_profile);
        const gd = data.grid_demand;
        if (gd?.values?.length) {
          const i = gd.values.length - 1;
          setGridDemand({
            twh: gd.values[i] / 1000,
            label: gd.basis === 'fiscal' ? `FY ${gd.period_labels?.[i] ?? gd.years[i]}` : String(gd.years[i]),
            tip: [gd.source, gd.note].filter(Boolean).join('\n'),
            source: gd.source,
            note: gd.note,
          });
        }
        const gen = data.generation;
        if (!gen?.demand || !gen?.years) throw new Error('no demand field');
        const merged = gen.years
          .map((yr, i) => gen.demand[i] != null ? [yr, +(gen.demand[i] / 1000).toFixed(3)] : null)
          .filter(Boolean);
        if (!merged.length) throw new Error('empty');
        setPts(merged);
        setFiscal(gen.basis === 'fiscal');
        setSource(gen.source || data.country);
        setDemandNote(gen.demand_note || DEMAND_DEFINITION);
        setLoading(false);
      })
      .catch(() => {
        // Fallback: WB WDI
        const iso2 = ISO3_TO_ISO2[iso];
        if (!iso2) { setError(true); setLoading(false); return; }

        const wdi = url => fetch(url).then(r => { if (!r.ok) throw new Error(); return r.json(); })
          .then(([, rows]) =>
            (rows || []).filter(r => r.value != null)
              .map(r => [parseInt(r.date), r.value])
              .sort(([a], [b]) => a - b)
          );

        const base = `https://api.worldbank.org/v2/country/${iso2}/indicator`;
        Promise.all([
          wdi(`${base}/EG.USE.ELEC.KH.PC?format=json&per_page=60&mrv=35`),
          wdi(`${base}/SP.POP.TOTL?format=json&per_page=60&mrv=35`),
        ])
          .then(([pc, pop]) => {
            const popMap = new Map(pop.map(([y, v]) => [y, v]));
            const merged = pc
              .filter(([y]) => popMap.has(y))
              .map(([y, kwh_cap]) => [y, +(kwh_cap * popMap.get(y) / 1e9).toFixed(3)]);
            setPts(merged);
            setSource('WB WDI');
            setLoading(false);
          })
          .catch(() => { setError(true); setLoading(false); });
      });
  }, [iso]);

  const historical = pts || [];
  let projected = [];
  let cagr = null;
  if (historical.length >= 3) {
    const fit = linearFit(historical);
    if (fit) {
      const lastYear = historical[historical.length - 1][0];
      projected = Array.from({ length: 11 }, (_, i) => {
        const yr = lastYear + i + 1;
        return [yr, Math.max(0, +(fit.m * yr + fit.b).toFixed(3))];
      });
    }
    const v0 = historical[0][1], v1 = historical[historical.length - 1][1];
    const n  = historical[historical.length - 1][0] - historical[0][0];
    if (v0 > 0 && n > 0) cagr = ((Math.pow(v1 / v0, 1 / n) - 1) * 100).toFixed(1);
  }

  const lastTWh  = historical.length ? historical[historical.length - 1][1] : null;
  const lastYear = historical.length ? historical[historical.length - 1][0] : null;
  // Peak: the published one only, with its own year. No estimate from a load
  // factor: that put India at ~432 GW against a measured 250 GW.
  const peakGW = peak ? (peak.mw / 1000).toFixed(1) : null;
  const peakTip = peak ? [peak.date && fmtWhen(peak.date), peak.source, peak.note].filter(Boolean).join('\n') : undefined;

  const hasEntsoe = ENTSOE_ISO3.has(iso);

  const sec = {
    fontSize: '0.62rem', fontWeight: 600,
    color: t.lblMuted, marginBottom: 6, display: 'block' };

  const legend = (color, dash, label) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 5 }}>
      <svg width={18} height={6}>
        <line x1={0} y1={3} x2={18} y2={3} stroke={color}
          strokeWidth={1.5} strokeDasharray={dash || undefined} opacity={dash ? 0.6 : 1} />
      </svg>
      <span style={{ fontSize: '0.46rem', color: t.lblMuted }}>{label}</span>
    </div>
  );

  return (
    <div>
      {/* ── Total demand ─────────────────────── */}
      <span style={sec}>Electricity demand</span>

      {loading && <p style={{ fontSize: '0.62rem', color: t.muted, fontStyle: 'italic' }}>Loading…</p>}
      {!loading && (error || historical.length === 0) && (
        <p style={{ fontSize: '0.62rem', color: t.muted, fontStyle: 'italic' }}>No data</p>
      )}

      {historical.length > 0 && (
        <>
          {/* KPI row */}
          <div style={{ display: 'grid', gridTemplateColumns: `repeat(${1 + !!gridDemand + !!peak}, 1fr)`, gap: 5, marginBottom: 8 }}>
            <div title={demandNote || undefined}
              style={{ padding: '6px 8px', borderRadius: 5, backgroundColor: t.cardBg, border: `1px solid ${t.cardBorder}` }}>
              <div style={{ fontSize: '0.62rem', color: t.lblMuted, marginBottom: 2 }}>
                Annual demand
              </div>
              <div style={{ fontSize: '0.88rem', fontWeight: 700, color: t.lbl }}>
                {lastTWh != null ? `${fmtKpiTWh(lastTWh)} TWh` : '—'}
              </div>
              <div style={{ fontSize: '0.42rem', color: t.lblMuted }}>{fiscal && lastYear != null ? `FY ${fyLabel(lastYear)}` : lastYear}</div>
            </div>
            {gridDemand && (
              <div title={gridDemand.tip}
                style={{ padding: '6px 8px', borderRadius: 5, backgroundColor: t.cardBg, border: `1px solid ${t.cardBorder}` }}>
                <div style={{ fontSize: '0.62rem', color: t.lblMuted, marginBottom: 2 }}>
                  Grid demand
                </div>
                <div style={{ fontSize: '0.88rem', fontWeight: 700, color: t.lbl }}>
                  {fmtKpiTWh(gridDemand.twh)} TWh
                </div>
                <div style={{ fontSize: '0.42rem', color: t.lblMuted }}>{gridDemand.label}</div>
              </div>
            )}
            {peak && (
              <div title={peakTip}
                style={{ padding: '6px 8px', borderRadius: 5, backgroundColor: t.cardBg, border: `1px solid ${t.cardBorder}` }}>
                <div style={{ fontSize: '0.62rem', color: t.lblMuted, marginBottom: 2 }}>
                  Peak demand
                </div>
                <div style={{ fontSize: '0.88rem', fontWeight: 700, color: t.lbl }}>
                  {peakGW} GW
                </div>
                <div style={{ fontSize: '0.42rem', color: t.lblMuted }}>{peak.label ?? peak.year}</div>
              </div>
            )}
          </div>

          <TrendChart historical={historical} projected={projected} fiscal={fiscal} t={t} />

          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 5 }}>
            <div style={{ display: 'flex', gap: 12 }}>
              {legend('#3887C4', null,  'Historical')}
              {legend('#3887C4', '4,3', 'Trend')}
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
              {cagr != null && (
                <div style={{
                  fontSize: '0.55rem', color: parseFloat(cagr) >= 0 ? '#4A9E6A' : '#B83838',
                  fontWeight: 700, letterSpacing: '0.3px',
                }}>
                  {parseFloat(cagr) >= 0 ? '+' : ''}{cagr}%
                  <span style={{ fontSize: '0.44rem', color: t.lblMuted, fontWeight: 400, marginLeft: 2 }}>
                    CAGR
                  </span>
                </div>
              )}
              <button
                title="Download CSV"
                onClick={() => {
                  const allRows = [
                    ...historical.map(([year, val]) => `${year},${val},historical`),
                    ...projected.map(([year, val]) => `${year},${val},projected`),
                  ];
                  downloadBlob(
                    ['year,twh,type', ...allRows].join('\n'),
                    `electricity_demand_${iso}.csv`,
                    'text/csv'
                  );
                }}
                style={{
                  background: 'none', border: 'none', cursor: 'pointer',
                  padding: '1px 3px', borderRadius: 3, color: t.lblMuted,
                  display: 'inline-flex', alignItems: 'center', opacity: 0.7,
                }}
              >
                <svg width="10" height="10" viewBox="0 0 24 24" fill="none"
                  stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
                  <polyline points="7 10 12 15 17 10"/>
                  <line x1="12" y1="15" x2="12" y2="3"/>
                </svg>
              </button>
            </div>
          </div>
          <div style={{ marginBottom: 14 }}>
            {/* One caption for the section: annual demand, then grid demand and peak, each with its own source. */}
            <ChartCaption t={t}
              sources={[source, gridDemand?.source, peak?.source].filter(Boolean)}
              extra={[
                demandNote && `Annual demand: ${demandNote}`,
                gridDemand?.note && `Grid demand: ${gridDemand.note}`,
                peak && `Peak: ${[peak.date && `${fmtWhen(peak.date)}.`, peak.note].filter(Boolean).join(' ')}`,
              ].filter(Boolean).join('\n') || undefined} />
          </div>
        </>
      )}

      {/* ── Daily load profile ────────────────── */}
      <div style={{ borderTop: `1px solid ${t.panelBorder}`, paddingTop: 10 }}>
        <span style={sec}>Daily load profile</span>
        <DailyProfile key={iso} iso={iso} profile={profile} t={t} />
      </div>

      {/* ── Explore further — demand data sources ────── */}
      <div style={{ borderTop: `1px solid ${t.panelBorder}`, paddingTop: 12, marginTop: 14 }}>
        <span style={sec}>Explore further</span>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
          {DEMAND_LINKS.filter(([, , , entsoeOnly]) => hasEntsoe || !entsoeOnly).map(([name, href, desc]) => (
            <a key={href} href={href} title={desc} target="_blank" rel="noopener noreferrer" style={{ textDecoration: 'none', display: 'block' }}>
              <span style={{ fontSize: '0.62rem', fontWeight: 600, color: 'rgba(74,143,204,0.9)' }}>
                {name} <span aria-hidden="true" style={{ fontWeight: 400 }}>↗</span>
              </span>
            </a>
          ))}
        </div>
      </div>
    </div>
  );
}

const RT_CONS_COLOR = '#2E8B7E';

// ── Real-time consumption — EPIAS "rt-cons", hourly system-level consumption
// published ~2 hours behind. Reuses the exact Yearly/Monthly/Daily/Hourly
// chart machinery MarketTab's Prices/Quantity sub-tabs use (shared via
// chartHelpers.jsx / MarketChartComponents.jsx), just with a single series
// and no currency toggle.
function RealTimeConsumption({ iso, theme, marketData }) {
  const t = getT(theme);
  const [granularity,  setGranularity] = useState('multiyear');
  const [periodStart,  setPeriodStart] = useState(null);
  const [periodEnd,    setPeriodEnd]   = useState(null);
  const [exportScope,  setExportScope] = useState('selected');
  const [tip,          setTip]         = useState(null);
  const chartRef = useRef(null);

  const block = marketData?.rt_cons ?? null;
  const unit  = block?.unit || 'MWh';

  const periods = useMemo(() => getPeriods(block, granularity), [block, granularity]);

  const prevGranularityRef = useRef(granularity);
  useEffect(() => {
    const [defStart, defEnd] = defaultRange(periods, granularity);
    if (prevGranularityRef.current !== granularity) {
      prevGranularityRef.current = granularity;
      setPeriodStart(defStart);
      setPeriodEnd(defEnd);
      return;
    }
    setPeriodStart(prev => (prev && periods.includes(prev)) ? prev : defStart);
    setPeriodEnd(prev => (prev && periods.includes(prev)) ? prev : defEnd);
  }, [periods, granularity]);

  const stats       = useMemo(() => computeStats(block, granularity, periodStart, periodEnd), [block, granularity, periodStart, periodEnd]);
  const chartPoints = useMemo(() => getChartPoints(block, granularity, periodStart, periodEnd), [block, granularity, periodStart, periodEnd]);
  const latestHourly = useMemo(() => {
    if (!block?.hourly) return null;
    const keys = Object.keys(block.hourly);
    if (!keys.length) return null;
    const latestKey = keys.reduce((a, b) => (a > b ? a : b));
    return { ts: latestKey, value: block.hourly[latestKey] };
  }, [block]);

  const toggleBtnStyle = active => ({
    fontSize: '0.64rem', padding: '3px 8px', borderRadius: 3, cursor: 'pointer', fontFamily: 'inherit',
    border: `1px solid ${active ? 'rgba(74,143,204,0.6)' : t.panelBorder}`,
    backgroundColor: active ? 'rgba(74,143,204,0.1)' : 'transparent',
    color: active ? t.lbl : t.lblMuted });

  const selectStyle = {
    flex: 1, fontSize: '0.6rem', padding: '3px 6px', borderRadius: 4, fontFamily: 'inherit',
    border: `1px solid ${t.panelBorder}`, backgroundColor: t.panel, color: t.lbl, outline: 'none',
  };

  const dlBtnStyle = {
    fontSize: '0.52rem', letterSpacing: '0.5px', padding: '4px 9px', borderRadius: 3,
    cursor: 'pointer', fontFamily: 'inherit', border: `1px solid ${t.panelBorder}`,
    backgroundColor: 'transparent', color: t.lblMuted,
  };

  const handleHover = (i, e) => {
    if (i === null) { setTip(null); return; }
    if (!chartRef.current) return;
    const r = chartRef.current.getBoundingClientRect();
    setTip({ i, x: e.clientX - r.left, y: e.clientY - r.top });
  };

  const handleDownload = () => {
    if (!block || !periods.length) return;
    const [fromKey, toKey] = exportScope === 'full'
      ? [periods[0], periods[periods.length - 1]]
      : [periodStart, periodEnd];
    if (!fromKey || !toKey) return;
    let header, keys, rows;
    if (granularity === 'multiyear') {
      keys = Object.keys(block.yearly.mean).filter(k => k >= fromKey && k <= toKey).sort();
      header = 'year,mean,min,max';
      rows = keys.map(k => [k, block.yearly.mean[k], block.yearly.min[k], block.yearly.max[k]].join(','));
    } else if (granularity === 'year') {
      keys = Object.keys(block.monthly.mean).filter(k => k >= fromKey && k <= toKey).sort();
      header = 'month,mean,min,max';
      rows = keys.map(k => [k, block.monthly.mean[k], block.monthly.min[k], block.monthly.max[k]].join(','));
    } else if (granularity === 'month') {
      keys = Object.keys(block.daily.mean).filter(k => k >= fromKey && k <= toKey).sort();
      header = 'date,mean,min,max';
      rows = keys.map(k => [k, block.daily.mean[k], block.daily.min[k], block.daily.max[k]].join(','));
    } else {
      keys = Object.keys(block.hourly).filter(k => {
        const day = dayOf(k);
        return day >= fromKey && day <= toKey;
      }).sort();
      header = 'timestamp,consumption';
      rows = keys.map(k => [k, block.hourly[k]].join(','));
    }
    downloadBlob([header, ...rows].join('\n'), `realtime_consumption_${granularity}_${exportScope}_${iso}.csv`, 'text/csv');
  };

  if (!block) return <p style={{ fontSize: '0.7rem', color: t.lblMuted, marginTop: 8, fontStyle: 'italic' }}>No data</p>;

  const kpi1Label = `Average, ${rangeLabel(granularity, periodStart, periodEnd)}`;

  return (
    <div>
      {/* Granularity toggle */}
      <div style={{ display: 'flex', gap: 4, marginBottom: 8 }}>
        {GRANULARITIES.map(([g, lbl]) => (
          <button key={g} onClick={() => { setGranularity(g); setTip(null); }}
            style={toggleBtnStyle(granularity === g)}>{lbl}</button>
        ))}
      </div>

      {/* Range nav — From/To, each constrained by the other's current value */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 10 }}>
        <span style={{ fontSize: '0.64rem', color: t.lblMuted }}>From</span>
        <select
          value={periodStart ?? ''}
          onChange={e => { setPeriodStart(e.target.value); setTip(null); }}
          style={selectStyle}
        >
          {periods.filter(p => !periodEnd || p <= periodEnd).map(p => (
            <option key={p} value={p}>{periodOptionLabel(granularity, p)}</option>
          ))}
        </select>
        <span style={{ fontSize: '0.64rem', color: t.lblMuted }}>To</span>
        <select
          value={periodEnd ?? ''}
          onChange={e => { setPeriodEnd(e.target.value); setTip(null); }}
          style={selectStyle}
        >
          {periods.filter(p => !periodStart || p >= periodStart).map(p => (
            <option key={p} value={p}>{periodOptionLabel(granularity, p)}</option>
          ))}
        </select>
      </div>

      {/* KPI cards */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 6, marginBottom: 14 }}>
        <KpiCard label={kpi1Label} value={fmtValue(stats?.avg)} unit={unit}
          sub={stats ? `Min ${fmtValue(stats.min)}, max ${fmtValue(stats.max)}` : 'No data'} t={t} />
        <KpiCard label="Latest consumption" value={fmtValue(latestHourly?.value)} unit={unit}
          sub={latestHourly ? hourTimestampLabel(latestHourly.ts) : 'No data'} t={t} />
      </div>

      {/* Chart */}
      {chartPoints.points.length ? (
        <div ref={chartRef} style={{ position: 'relative' }}>
          <SeriesChart mode={chartPoints.mode} points={chartPoints.points} color={RT_CONS_COLOR}
            unit={unit} t={t} hoveredI={tip?.i ?? null} onHover={handleHover} xAxisLabel={AXIS_TITLE[granularity]} />
          <ChartTooltip tip={tip} points={chartPoints.points} unit={unit} t={t} valueLabel="Consumption" />
        </div>
      ) : (
        <p style={{ fontSize: '0.62rem', color: t.lblMuted, fontStyle: 'italic', padding: '12px 0' }}>No data for this period.</p>
      )}

      <ChartCaption
        source={marketData.source}
        t={t}
        extra="Hourly consumption published by EPİAŞ about 2 hours behind; recent values may be revised. Not the same series as the annual TEİAŞ demand."
      />

      {/* CSV download */}
      <div style={{ marginTop: 16, borderTop: `1px solid ${t.panelBorder}`, paddingTop: 12 }}>
        <span style={{ fontSize: '0.62rem', fontWeight: 600, color: t.lblMuted, display: 'block', marginBottom: 7 }}>
          Export data
        </span>
        <div style={{ display: 'flex', gap: 4, marginBottom: 7 }}>
          <button onClick={() => setExportScope('selected')} style={toggleBtnStyle(exportScope === 'selected')}>Selected range</button>
          <button onClick={() => setExportScope('full')} style={toggleBtnStyle(exportScope === 'full')}>Full range</button>
        </div>
        <p style={{ fontSize: '0.46rem', color: t.lblMuted, margin: '0 0 7px' }}>
          {exportScope === 'full' && periods.length
            ? `Full range, ${periodOptionLabel(granularity, periods[0])} to ${periodOptionLabel(granularity, periods[periods.length - 1])}`
            : `Selected range, ${rangeLabel(granularity, periodStart, periodEnd)}`}
        </p>
        <button style={dlBtnStyle} onClick={handleDownload}>Real-time consumption, {GRANULARITY_LABEL[granularity]} CSV</button>
      </div>
    </div>
  );
}

const LOAD_SUB_TABS = [['annual', 'Annual demand'], ['realtime', 'Real-time consumption']];

export default function LoadTab({ iso, theme }) {
  const t = getT(theme);
  const [loadSubTab, setLoadSubTab] = useState('annual');
  const [marketData, setMarketData] = useState(null);

  // Only used to decide whether the Real-time consumption sub-tab exists for
  // this country (same availability pattern as MarketTab: fetch and see
  // whether anything comes back) — reuses the same market/{iso}.json
  // MarketTab already fetches, rather than a new file, since rt_cons is just
  // one more series alongside the price/quantity ones already there.
  useEffect(() => {
    setLoadSubTab('annual');
    fetchData(dataPath(`market/${iso}.json`))
      .then(d => setMarketData(d))
      .catch(() => setMarketData(null));
  }, [iso]);

  const hasRtCons = !!Object.keys(marketData?.rt_cons?.hourly || {}).length;

  const subTabBtnStyle = active => ({
    fontSize: '0.66rem', fontWeight: active ? 700 : 400,
    padding: '0 2px 7px', cursor: 'pointer', fontFamily: 'inherit',
    background: 'none', border: 'none', borderBottom: `2px solid ${active ? 'rgba(74,143,204,0.9)' : 'transparent'}`,
    color: active ? t.lbl : t.lblMuted });

  return (
    <div>
      {hasRtCons && (
        <div style={{ display: 'flex', gap: 16, marginBottom: 14, borderBottom: `1px solid ${t.panelBorder}` }}>
          {LOAD_SUB_TABS.map(([id, lbl]) => (
            <button key={id} onClick={() => setLoadSubTab(id)} style={subTabBtnStyle(loadSubTab === id)}>{lbl}</button>
          ))}
        </div>
      )}
      {loadSubTab === 'annual' && <AnnualDemand iso={iso} theme={theme} />}
      {loadSubTab === 'realtime' && hasRtCons && <RealTimeConsumption iso={iso} theme={theme} marketData={marketData} />}
    </div>
  );
}
