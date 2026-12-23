import { dataPath } from '../utils/paths';
import { fetchData } from '../utils/dataCache';
import { useState, useEffect } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useTheme } from '../App';
import { getT } from '../constants';


const SOURCES = [
  {
    category: 'Electricity demand',
    rows: [
      {
        layer:   'Annual demand, demand trend, peak demand',
        source:  'Country supply data files (national sources, Ember, OWID)',
        abbr:    'National / Ember / WDI',
        version: 'Per country',
        updated: '2022–2025',
        freq:    'Annual',
        coverage:'Most countries; source per country',
        quality: 'Variable. Official data where available, estimates elsewhere.',
        anchor:  '#method-demand',
        url:     'https://data.worldbank.org',
      },
    ],
  },
  {
    category: 'Generation and trade statistics',
    rows: [
      {
        layer:   'Generation mix, installed capacity, demand',
        source:  'Ember Yearly Electricity Data',
        abbr:    'Ember',
        version: 'Yearly release',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'Most countries',
        quality: 'Good. Harmonised national statistics; small islands approximate.',
        url:     'https://ember-energy.org/data/yearly-electricity-data/',
      },
      {
        layer:   'Generation, demand and trade by partner; retail prices (Europe)',
        source:  'Eurostat energy statistics',
        abbr:    'Eurostat',
        version: 'nrg_ti_eh, nrg_te_eh, nrg_bal_peh, nrg_inf_epc, nrg_pc_204/205',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'36 European and Black Sea countries (generation), 32 (trade), 37 (prices)',
        quality: 'Good. National statistics as each country reports them; the two sides of a border can differ.',
        url:     'https://ec.europa.eu/eurostat/web/energy/database',
      },
      {
        layer:   'Trade, generation and peak demand (Europe, by country)',
        source:  'National statistics, regulators and grid operators',
        abbr:    'National',
        version: 'Per country',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'Switzerland, United Kingdom, Germany, Moldova, Ukraine, Kosovo; peaks for 34 countries',
        quality: 'Good. Each figure cited in docs/data-review/LOT1_EUROPE.md.',
        url:     'https://github.com/ESMAP-World-Bank-Group/regional-power-explorer/blob/main/docs/data-review/LOT1_EUROPE.md',
      },
      {
        layer:   'Generation, demand, trade and peak demand (South Asia)',
        source:  'BPDB and PGCB, NEA, NSB and BPC, CEB, NSIA, URA, NEPRA and NTDC',
        abbr:    'National',
        version: 'Per country; fiscal years labelled',
        updated: '2024–2026',
        freq:    'Annual',
        coverage:'Bangladesh, Nepal, Bhutan, Sri Lanka, Afghanistan, Maldives; Pakistan beside Ember',
        quality: 'Good. Each figure cited in docs/data-review/LOT3_SOUTHASIA.md.',
        url:     'https://github.com/ESMAP-World-Bank-Group/regional-power-explorer/blob/main/docs/data-review/LOT3_SOUTHASIA.md',
      },
      {
        layer:   'Generation, demand, trade and peak demand (Central Asia)',
        source:  'BNS and KEGOC, NSC, TajStat, SIAT, UN Statistics Division, CDC Energiya',
        abbr:    'National',
        version: 'Per country; thermal plants not split by fuel',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan, Uzbekistan',
        quality: 'Good; Turkmenistan from UNSD only. Each figure cited in docs/data-review/LOT4_CENTRALASIA.md.',
        url:     'https://github.com/ESMAP-World-Bank-Group/regional-power-explorer/blob/main/docs/data-review/LOT4_CENTRALASIA.md',
      },
      {
        layer:   'Generation, demand, trade and peak demand (Eastern Africa)',
        source:  'EEHC, GECOL, KNBS and EPRA, ERA, RURA, REGIDESO, SNEL, JIRAMA and others; EAPP bulletins',
        abbr:    'National',
        version: 'Per country; Egypt and Ethiopia by fiscal year',
        updated: '2021–2026',
        freq:    'Annual',
        coverage:'13 EAPP members and Madagascar',
        quality: 'Good; Sudan to 2021, South Sudan and Somalia from UNSD. Each figure cited in docs/data-review/LOT5_EAPP.md.',
        url:     'https://github.com/ESMAP-World-Bank-Group/regional-power-explorer/blob/main/docs/data-review/LOT5_EAPP.md',
      },
      {
        layer:   'Generation, demand, trade and peak demand (Southern Africa)',
        source:  'Stats SA, Eskom and NTCSA, ERB, ZERA, MIREME and INE, Statistics Botswana, ECB and NSA, LHDA, ESERA and others',
        abbr:    'National',
        version: 'Per country; Eswatini by fiscal year',
        updated: '2019–2026',
        freq:    'Annual',
        coverage:'10 SAPP members',
        quality: 'Good; South Africa and Angola keep Ember, Malawi to 2020. Each figure cited in docs/data-review/LOT6_SAPP.md.',
        url:     'https://github.com/ESMAP-World-Bank-Group/regional-power-explorer/blob/main/docs/data-review/LOT6_SAPP.md',
      },
      {
        layer:   'Hourly load; fuel detail for the AI assistant',
        source:  'ENTSO-E Transparency Platform',
        abbr:    'ENTSO-E',
        version: 'A65 / A75 / A68',
        updated: '2024–2025',
        freq:    'Hourly / monthly',
        coverage:'European countries',
        quality: 'Good for load. Annual totals can miss whole fuels, so charts use Eurostat; the finer fuel split feeds the AI assistant.',
        url:     'https://transparency.entsoe.eu',
      },
      {
        layer:   'Generation mix, installed capacity, electricity trade (Turkiye)',
        source:  'Turkish Electricity Transmission Company',
        abbr:    'TEİAŞ',
        version: '—',
        updated: '2024',
        freq:    'Annual',
        coverage:'Turkiye',
        quality: 'Good. Official statistics (yearbook files 9, 26, 63).',
        url:     'https://www.teias.gov.tr',
      },
      {
        layer:   'Generation mix, installed capacity, demand (Azerbaijan, Armenia)',
        source:  'State Statistical Committee of Azerbaijan; ArmStat',
        abbr:    'SSC, ArmStat',
        version: 'Energy tables 5.3, 5.4, 3.1.18; yearbook energy chapter',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'Azerbaijan, Armenia',
        quality: 'Good. Official statistics; trade partners from the energy ministries.',
        url:     'https://stat.gov.az',
      },
      {
        layer:   'Trade by partner, 2025 generation, capacity, peak (Georgia)',
        source:  'GSE electricity balances, GNERC annual reports',
        abbr:    'GSE / GNERC',
        version: 'Actual yearly balances; annual reports',
        updated: '2024–2025',
        freq:    'Annual',
        coverage:'Georgia',
        quality: 'Good. Trade with transit equals Eurostat\'s totals.',
        url:     'https://gnerc.org',
      },
    ],
  },
  {
    category: 'Power plants',
    rows: [
      {
        layer:   'Plants, capacity',
        source:  'OpenStreetMap',
        abbr:    'OSM',
        version: '—',
        updated: 'Continuous',
        freq:    'Daily',
        coverage:'Global',
        quality: 'Variable. Dense in Europe and Asia, sparse in Sub-Saharan Africa; MW often missing.',
        url:     'https://www.openstreetmap.org',
      },
      {
        layer:   'Plants, capacity, fleet age',
        source:  'WRI Global Power Plant Database',
        abbr:    'GPPD v1.3',
        version: 'v1.3',
        updated: '2021',
        freq:    'Ad hoc',
        coverage:'Global (~35 k plants)',
        quality: 'Good coverage from ~1 MW. Frozen since 2021.',
        url:     'https://datasets.wri.org/dataset/globalpowerplantdatabase',
      },
      {
        layer:   'Plants, status (operating / construction / planned)',
        source:  'Global Energy Monitor, Global Integrated Power Tracker',
        abbr:    'GEM',
        version: '2026 release',
        updated: '2026',
        freq:    'Semi-annual',
        coverage:'Global',
        quality: 'Best for fossil fuels. Unit-level; the map sums units per plant.',
        url:     'https://globalenergymonitor.org',
      },
    ],
  },
  {
    category: 'Grid infrastructure',
    rows: [
      {
        layer:   'Transmission lines, substations',
        source:  'OpenStreetMap',
        abbr:    'OSM',
        version: '—',
        updated: 'Continuous',
        freq:    'Daily',
        coverage:'Global',
        quality: 'Best open source. Coverage varies by country.',
        url:     'https://www.openstreetmap.org',
      },
    ],
  },
  {
    category: 'Electricity access',
    rows: [
      {
        layer:   'Access rates (total, urban, rural)',
        source:  'World Bank / SE4All',
        abbr:    'WB / SE4All',
        version: '—',
        updated: '~2022–2023',
        freq:    'Annual',
        coverage:'Global',
        quality: 'Official statistics; some lag 1–3 years.',
        url:     'https://trackingsdg7.esmap.org',
      },
    ],
  },
  {
    category: 'Electricity tariffs',
    rows: [
      {
        layer:   'Residential, industrial tariffs',
        source:  'Various (IRENA, national utilities, ESMAP)',
        abbr:    'Mixed',
        version: '—',
        updated: '2022–2024',
        freq:    'Irregular',
        coverage:'Partial',
        quality: 'Compiled manually. Indicative only.',
        url:     'https://www.irena.org',
      },
    ],
  },
  {
    category: 'Renewable resources',
    rows: [
      {
        layer:   'Solar GHI, DNI, PVOUT, PV capacity factor',
        source:  'Global Solar Atlas',
        abbr:    'Solar Atlas',
        version: 'Country statistics',
        updated: '2020',
        freq:    'Ad hoc (tools/prepare_re.py)',
        coverage:'Global up to 60°N',
        quality: 'Good. Atlas country statistics (~250 m cells): mean, median, best 10%.',
        anchor:  '#method-solar',
        url:     'https://globalsolaratlas.info',
      },
      {
        layer:   'Wind speed, power density, capacity factor at 100 m',
        source:  'Global Wind Atlas (DTU / ESMAP)',
        abbr:    'Wind Atlas',
        version: 'v4',
        updated: '2025',
        freq:    'Ad hoc (tools/prepare_re.py)',
        coverage:'Global',
        quality: 'Good. 250 m model, area-weighted over the country.',
        anchor:  '#method-wind',
        url:     'https://globalwindatlas.info',
      },
      {
        layer:   'Monthly solar & wind profile',
        source:  'NASA POWER climatology',
        abbr:    'NASA POWER',
        version: 'Climatology',
        updated: '—',
        freq:    'Ad hoc (tools/prepare_re.py)',
        coverage:'Global',
        quality: 'Variable. Coarse cells (0.5–1°); only the seasonal shape is used.',
        anchor:  '#method-wind',
        url:     'https://power.larc.nasa.gov',
      },
      {
        layer:   'Electricity consumption per capita',
        source:  'World Bank WDI',
        abbr:    'WB WDI',
        version: '—',
        updated: '~2022',
        freq:    'Annual',
        coverage:'Global',
        quality: 'Good. Official statistics, some lag.',
        url:     'https://data.worldbank.org',
      },
    ],
  },
  {
    category: 'Geography',
    rows: [
      {
        layer:   'Country boundaries',
        source:  'World Bank Official Boundaries',
        abbr:    'WB Admin 0',
        version: '10m',
        updated: '2025',
        freq:    'Ad hoc',
        coverage:'Global',
        quality: 'World Bank approved Admin 0 boundaries, consistent with WB cartographic policy on disputed areas.',
        url:     'https://datacatalog.worldbank.org/search/dataset/0038272',
      },
      {
        layer:   'Non-determined status areas',
        source:  'World Bank Global Administrative Divisions',
        abbr:    'WB-GAD disputes',
        version: 'Medium res.',
        updated: '2025',
        freq:    'Ad hoc',
        coverage:'Global',
        quality: 'Areas the Bank attributes to no country. Drawn as land, with no country of their own.',
        url:     'https://datacatalog.worldbank.org/search/dataset/0038272',
      },
      {
        layer:   'Boundary line styles',
        source:  'World Bank Global Administrative Divisions',
        abbr:    'WB-GAD Admin 0 boundaries',
        version: 'Medium res.',
        updated: '2025',
        freq:    'Ad hoc',
        coverage:'Global',
        quality: "The Bank's own dashed, tightly dashed and dotted styles, traced onto the Admin 0 edges above.",
        url:     'https://datacatalog.worldbank.org/search/dataset/0038272',
      },
      {
        layer:   'Admin-1 boundaries',
        source:  'World Bank Global Administrative Divisions',
        abbr:    'WB-GAD ADM1',
        version: 'Medium res.',
        updated: '2025',
        freq:    'Ad hoc',
        coverage:'Balkans, Black Sea, Central Asia',
        quality: "The Bank's own level-1 divisions, consistent with the Admin 0 layer above.",
        url:     'https://datacatalog.worldbank.org/search/dataset/0038272',
      },
    ],
  },
];

const QUALITY_COLOR = {
  'Good': '#40C057',
  'Variable': '#FCC419',
  'Partial': '#F03E3E',
};

function qualityChip(text, t) {
  const key = Object.keys(QUALITY_COLOR).find(k => text.startsWith(k));
  const color = QUALITY_COLOR[key] || '#888';
  return (
    <span style={{
      display: 'inline-block', width: 6, height: 6, borderRadius: '50%',
      backgroundColor: color, marginRight: 5, flexShrink: 0,
      verticalAlign: 'middle', marginTop: -1,
    }} />
  );
}

// Styled formula card: accent rail + label chip + equation, with the
// variable legend visually separated below a divider.
function Formula({ t, label, eq, note }) {
  const eqLines = Array.isArray(eq) ? eq : [eq];
  return (
    <div style={{
      background: t.isDark ? 'rgba(255,255,255,0.04)' : 'rgba(0,0,0,0.025)',
      border: `1px solid ${t.panelBorder}`,
      borderLeft: '3px solid rgba(74,143,204,0.75)',
      borderRadius: 8, padding: '14px 18px', marginBottom: 20,
    }}>
      {label && (
        <span style={{
          display: 'inline-block', fontSize: '0.64rem', fontWeight: 600, color: 'rgba(74,143,204,0.85)',
          marginBottom: 12 }}>{label}</span>
      )}
      <div style={{
        fontFamily: "'DM Mono', monospace", fontSize: '0.74rem',
        color: t.text, lineHeight: 1.7, whiteSpace: 'pre',
      }}>
        {eqLines.map((l, i) => <div key={i}>{l}</div>)}
      </div>
      {note && note.length > 0 && (
        <div style={{
          marginTop: 12, paddingTop: 10, borderTop: `1px solid ${t.panelBorder}`,
          fontFamily: "'DM Mono', monospace", fontSize: '0.58rem',
          color: t.lblMuted, lineHeight: 1.9, whiteSpace: 'pre',
        }}>
          {note.map((l, i) => <div key={i}>{l}</div>)}
        </div>
      )}
    </div>
  );
}

export default function AboutPage() {
  const { theme } = useTheme();
  const t = getT(theme);
  const [meta, setMeta] = useState(null);
  useEffect(() => {
    fetchData(dataPath('metadata.json')).catch(() => null).then(d => d && setMeta(d)).catch(() => {});
  }, []);

  // Scroll to a section when navigated to with a hash (e.g. /about#limitations).
  const location = useLocation();
  useEffect(() => {
    if (location.hash) {
      const el = document.getElementById(location.hash.slice(1));
      if (el) setTimeout(() => el.scrollIntoView({ behavior: 'smooth', block: 'start' }), 60);
    }
  }, [location]);

  const th = {
    fontSize: '0.64rem', fontWeight: 600,
    color: t.lblMuted, padding: '6px 10px', textAlign: 'left',
    borderBottom: `1px solid ${t.panelBorder}`,
    whiteSpace: 'nowrap' };

  const td = {
    fontSize: '0.62rem', color: t.muted,
    padding: '8px 10px',
    borderBottom: `1px solid ${t.panelBorder}`,
    verticalAlign: 'top',
  };

  const sec = {
    fontSize: '0.64rem', fontWeight: 600,
    color: t.lblMuted, marginBottom: 10, marginTop: 28, display: 'block' };

  return (
    <div style={{
      height: '100%', overflowY: 'auto',
      backgroundColor: t.bg, color: t.text,
    }}>
      <div style={{ maxWidth: 900, margin: '0 auto', padding: '40px 32px 80px' }}>

        {/* Header */}
        <div style={{ marginBottom: 32 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 6 }}>
            <Link to="/" style={{ fontSize: '0.65rem', color: t.muted }}>
              ← Back to map
            </Link>
          </div>
          <h1 style={{ fontSize: '1.4rem', fontWeight: 700, color: t.text, marginBottom: 8 }}>
            Data sources
          </h1>
          <p style={{ fontSize: '0.75rem', color: t.muted, maxWidth: 620, lineHeight: 1.65 }}>
            Open data from many sources. All figures are indicative.
          </p>
          {meta && (
            <div style={{
              display: 'inline-flex', alignItems: 'center', gap: 8, marginTop: 14,
              padding: '5px 12px', borderRadius: 20,
              backgroundColor: t.panel, border: `1px solid ${t.panelBorder}`,
              fontSize: '0.6rem', color: t.muted,
            }}>
              <span style={{ width: 6, height: 6, borderRadius: '50%', backgroundColor: '#40C057', flexShrink: 0, display: 'inline-block' }} />
              <span>
                Data last refreshed <strong style={{ color: t.lbl }}>
                  {new Date(meta.lastUpdated + '-01').toLocaleDateString('en-GB', { month: 'long', year: 'numeric' })}
                </strong>, updated twice a year
              </span>
            </div>
          )}
        </div>

        {/* Tables by category */}
        {SOURCES.map(({ category, rows }) => (
          <div key={category}>
            <span style={sec}>{category}</span>
            <div style={{
              borderRadius: 6, overflow: 'hidden',
              border: `1px solid ${t.panelBorder}`,
              marginBottom: 8,
            }}>
              <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                <thead>
                  <tr style={{ backgroundColor: t.panel }}>
                    <th style={th}>Layer</th>
                    <th style={th}>Source</th>
                    <th style={th}>Version</th>
                    <th style={th}>Last update</th>
                    <th style={th}>Frequency</th>
                    <th style={th}>Coverage</th>
                    <th style={{ ...th, whiteSpace: 'normal', minWidth: 200 }}>Notes</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((row, i) => (
                    <tr key={i} style={{
                      backgroundColor: i % 2 === 0 ? 'transparent' : (t.isDark ? 'rgba(255,255,255,0.02)' : 'rgba(0,0,0,0.015)'),
                    }}>
                      <td style={{ ...td, color: t.lbl, fontWeight: 500 }}>{row.layer}</td>
                      <td style={td}>
                        <a href={row.url} target="_blank" rel="noopener noreferrer"
                          style={{ color: 'rgba(74,143,204,0.85)', textDecoration: 'none' }}>
                          {row.abbr}
                        </a>
                        <div style={{ fontSize: '0.52rem', color: t.lblMuted, marginTop: 2 }}>
                          {row.source}
                        </div>
                      </td>
                      <td style={{ ...td, fontVariantNumeric: 'tabular-nums' }}>{row.version}</td>
                      <td style={{ ...td, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap' }}>{row.updated}</td>
                      <td style={{ ...td, whiteSpace: 'nowrap' }}>{row.freq}</td>
                      <td style={td}>{row.coverage}</td>
                      <td style={{ ...td, color: t.lblMuted, lineHeight: 1.5 }}>
                        {qualityChip(row.quality, t)}
                        {row.quality}
                        {row.anchor && (
                          <div style={{ marginTop: 5 }}>
                            <a href={row.anchor}
                              style={{ fontSize: '0.52rem', color: 'rgba(74,143,204,0.85)', textDecoration: 'none' }}>
                              ↗ See methodology
                            </a>
                          </div>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        ))}

        {/* Legend */}
        <div style={{
          marginTop: 32, padding: '14px 16px', borderRadius: 6,
          border: `1px solid ${t.panelBorder}`,
          backgroundColor: t.panel,
        }}>
          <span style={{ ...sec, marginTop: 0, marginBottom: 8 }}>Quality indicator</span>
          <div style={{ display: 'flex', gap: 20 }}>
            {Object.entries(QUALITY_COLOR).map(([label, color]) => (
              <div key={label} style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                <span style={{ width: 8, height: 8, borderRadius: '50%', backgroundColor: color, display: 'inline-block' }} />
                <span style={{ fontSize: '0.62rem', color: t.muted }}>{label}</span>
              </div>
            ))}
          </div>
        </div>

        {/* ── Methodology & Estimations ── */}
        <div style={{ marginTop: 48 }}>
          <h2 style={{ fontSize: '1.1rem', fontWeight: 700, color: t.text, marginBottom: 6 }}>
            Methodology &amp; Estimations
          </h2>
          <p style={{ fontSize: '0.72rem', color: t.muted, maxWidth: 660, lineHeight: 1.65, marginBottom: 32 }}>
            How derived and estimated figures are computed.
          </p>

          {/* §1 Electricity Demand */}
          <div id="method-demand" style={{ marginBottom: 40 }}>
            <h3 style={{ fontSize: '0.85rem', fontWeight: 700, color: t.text, marginBottom: 6 }}>
              Electricity Demand
            </h3>
            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              Annual demand (TWh) in the Load tab, in order of priority:
            </p>
            <ol style={{ paddingLeft: 18, margin: '0 0 16px', display: 'flex', flexDirection: 'column', gap: 6 }}>
              <li style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.65 }}>
                <strong style={{ color: t.lbl }}>National supply file</strong>: Ember, Eurostat for most of Europe, or national
                statistics for a few regions (TEİAŞ, ArmStat, SSC Azerbaijan, DESNZ, South and Central Asia, Eastern and Southern Africa). The Load tab shows
                an <em>Official</em> or <em>Estimated</em> badge.
              </li>
              <li style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.65 }}>
                <strong style={{ color: t.lbl }}>WDI fallback</strong>: with no supply file, demand comes
                from two World Bank WDI indicators:
              </li>
            </ol>
            <Formula t={t} label="National demand: WDI fallback"
              eq="E_national [TWh] = kWh_capita × Population / 1 000 000 000"
              note={[
                'kWh_capita = WDI indicator EG.USE.ELEC.KH.PC',
                'Population = WDI indicator SP.POP.TOTL',
              ]} />

            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              <strong style={{ color: t.lbl }}>Demand projection.</strong> With 3 or more years of data, a
              linear (OLS) trend is extended 11 years as a dashed line. A mechanical trend, not a forecast.
            </p>
            <Formula t={t} label="Demand projection: linear trend"
              eq="E(t) = m·t + b     (OLS fit on historical series)"
              note={[
                'm, b  estimated by minimising Σ(E_obs − E_fit)²',
                'projected for t = last_year + 1 … last_year + 11',
              ]} />

            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              <strong style={{ color: t.lbl }}>Peak demand and daily profile.</strong> Shown only where the
              grid operator publishes them: the highest demand of the year, and an average weekday built
              from a full year of hourly load. Neither is estimated from annual demand. A load factor
              varies too much between systems (India's 2024 peak was 250 GW; a typical 55% load factor
              would have given about 420 GW).
            </p>
          </div>

          {/* §2 Solar */}
          <div id="method-solar" style={{ marginBottom: 40 }}>
            <h3 style={{ fontSize: '0.85rem', fontWeight: 700, color: t.text, marginBottom: 6 }}>
              Solar Irradiance Resources
            </h3>
            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              The RE Resources tab shows{' '}
              <a href="https://globalsolaratlas.info" target="_blank" rel="noopener noreferrer"
                style={{ color: 'rgba(74,143,204,0.85)', textDecoration: 'none' }}>
                Global Solar Atlas
              </a>{' '}
              (ESMAP / World Bank) country statistics: mean, median and best 10% of all ~250 m cells, for
              GHI, DNI and PV output (PVOUT). Daily totals are shown as yearly ones:
            </p>
            <Formula t={t} label="Solar: annual totals and PV capacity factor"
              eq={[
                'GHI_annual [kWh/m²/yr] = GHI_daily × 365',
                'PV CF [%] = PVOUT_daily [kWh/kWp] × 365 / 8760 × 100',
              ]}
              note={[
                'Averages cover the whole country, not only land where a plant could be built.',
                'The atlas stops at 60°N, so Finland and Iceland have no solar figures.',
              ]} />
            <p style={{ fontSize: '0.62rem', color: t.lblMuted, fontStyle: 'italic', lineHeight: 1.6 }}>
              Monthly GHI: NASA POWER shape, scaled to the atlas average. For site assessment, use the atlas.
            </p>
          </div>

          {/* §3 Wind */}
          <div id="method-wind" style={{ marginBottom: 40 }}>
            <h3 style={{ fontSize: '0.85rem', fontWeight: 700, color: t.text, marginBottom: 6 }}>
              Wind Resource at 100 m
            </h3>
            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              From the{' '}
              <a href="https://globalwindatlas.info" target="_blank" rel="noopener noreferrer"
                style={{ color: 'rgba(74,143,204,0.85)', textDecoration: 'none' }}>
                Global Wind Atlas
              </a>{' '}
              v4 (DTU / ESMAP) at 100 m: mean speed, power density and the capacity factor of an IEC
              class 2 turbine. Rasters are read at 1–8 km, clipped to the country outline and
              weighted by cell area:
            </p>
            <Formula t={t} label="Wind: area-weighted country average"
              eq="mean = Σ (value × cos latitude) / Σ cos latitude   over cells inside the outline"
              note={[
                'Best 10% = the value the windiest tenth of the country reaches or exceeds.',
                'Capacity factor is modelled for one turbine type everywhere; real fleets usually run lower.',
              ]} />
            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, marginBottom: 14, maxWidth: 660 }}>
              <strong style={{ color: t.lbl }}>Monthly profiles.</strong> Seasonal shape from the{' '}
              <a href="https://power.larc.nasa.gov" target="_blank" rel="noopener noreferrer"
                style={{ color: 'rgba(74,143,204,0.85)', textDecoration: 'none' }}>
                NASA POWER
              </a>{' '}
              climatology (ALLSKY_SFC_SW_DWN, WS50M) at up to 12 points per country, scaled to the
              atlas average.
            </p>
            <p style={{ fontSize: '0.62rem', color: t.lblMuted, fontStyle: 'italic', lineHeight: 1.6 }}>
              Long-term averages, precomputed by tools/prepare_re.py.
            </p>
          </div>

          {/* §4 Load profile */}
          <div id="method-load-profile" style={{ marginBottom: 8 }}>
            <h3 style={{ fontSize: '0.85rem', fontWeight: 700, color: t.text, marginBottom: 6 }}>
              Daily Load Profile
            </h3>
            <p style={{ fontSize: '0.72rem', color: t.muted, lineHeight: 1.7, maxWidth: 660 }}>
              Measured hourly load of a full year, in local time, from the grid operator or ENTSO-E.
              Countries without such data have no profile.
            </p>
          </div>
        </div>

        {/* ── Limitations & Disclaimer ── */}
        <div id="limitations" style={{
          marginTop: 48,
          border: `1px solid ${t.panelBorder}`,
          borderLeft: '3px solid rgba(252,196,25,0.8)',
          borderRadius: 10,
          background: t.isDark ? 'rgba(252,196,25,0.045)' : 'rgba(252,196,25,0.05)',
          padding: '20px 24px',
        }}>
          <h2 style={{
            fontSize: '1.05rem', fontWeight: 700, color: t.text, marginBottom: 8,
            display: 'flex', alignItems: 'center', gap: 8,
          }}>
            Limitations and disclaimer
          </h2>
          <p style={{ fontSize: '0.72rem', color: t.muted, maxWidth: 640, lineHeight: 1.65, marginBottom: 18 }}>
            Third-party open data, for reference. Figures are indicative: check key ones against
            national sources before using them for planning or investment decisions.
          </p>
          <ul style={{ listStyle: 'none', paddingLeft: 0, margin: 0, display: 'flex', flexDirection: 'column', gap: 11 }}>
            {[
              'Figures reflect each source’s reference year and may be 1–3 years old.',
              'Coverage varies by country. Small island and fragile states have the most gaps.',
              'Plant databases (GPPD, GEM) usually omit plants under ~1 MW and may miss recent changes.',
              'OpenStreetMap grid layers are community-maintained; some areas are sparse or out of date.',
              'Tariffs (GlobalPetrolPrices.com) are indicative and may differ from current regulated rates. Licence terms are under review.',
              'Parts of this tool, notably the country notes, were drafted with AI assistance and are not fully fact-checked. They can contain wrong figures or mishandle sensitive topics. Do not cite them as a source.',
              'Country boundaries are sourced from the World Bank Official Boundaries dataset (Admin 0) and are shown for reference purposes only. Areas the Bank attributes to no country (Western Sahara, Abyei, Arunachal Pradesh, the Kashmir area north of the line of control, the Kuril Islands and the UN buffer zone in Cyprus) are drawn as land belonging to no country. Their land boundaries, and the national boundaries the Bank itself draws broken, carry the dashed, tightly dashed and dotted styles of the Bank’s own reference map. Boundaries, colours, denominations and any other information shown do not imply any judgement on the legal status of any territory, or any endorsement or acceptance of any boundary or territorial delimitation.',
              'The findings, interpretations, and conclusions expressed in this tool are those of the author(s) alone. They do not represent the views of any institution, its governing bodies, or the governments they represent, and carry no institutional endorsement.',
            ].map((item, i) => (
              <li key={i} style={{ position: 'relative', paddingLeft: 18, fontSize: '0.72rem', color: t.muted, lineHeight: 1.65 }}>
                <span style={{ position: 'absolute', left: 0, top: 7, width: 6, height: 6, borderRadius: '50%', backgroundColor: 'rgba(252,196,25,0.75)' }} />
                {item}
              </li>
            ))}
          </ul>
        </div>

        {/* Footer */}
        <p style={{ fontSize: '0.55rem', color: t.lblMuted, marginTop: 32, lineHeight: 1.7 }}>
          Regional Power Explorer. Pilot with indicative data, partly AI-generated, unofficial.{' '}
          Data licences: OSM (ODbL), GPPD (CC BY 4.0), GEM (CC BY 4.0), Global Solar Atlas (CC BY 4.0), Global Wind Atlas (CC BY 4.0), NASA POWER (free use, credit requested), World Bank Official Boundaries (CC BY 4.0)
        </p>
      </div>
    </div>
  );
}
