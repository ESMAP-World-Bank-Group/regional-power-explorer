// Peak demand from a supply file (public/data/supply/<ISO3>.json).
//
// The current place is the top-level `peak` block, with its own source:
//   { source, note, unit: 'MW', years: [...], values: [...], dates?: [...] }
// It sits outside the generation and capacity blocks because those can be
// replaced wholesale by a newer Ember release (tools/pipelines/reconcile_supply.py),
// and a peak from a grid operator must survive that.
// Older files keep the peak inside the capacity block (`capacity.peak_demand`,
// aligned with `capacity.years`, source in `capacity.source`); still read.
//
// There is no estimate: a country without a published peak has none.

/** {years, values, dates, source, note} or null. */
export function peakSeries(supply) {
  const p = supply?.peak;
  if (p?.years?.length && p.values?.some(v => v != null)) {
    // basis 'fiscal': one peak per fiscal year, labelled by period_labels ("2024-25").
    return { years: p.years, values: p.values, dates: p.dates || [], source: p.source, note: p.note,
      basis: p.basis, labels: p.period_labels };
  }
  const cap = supply?.capacity;
  if (cap?.peak_demand?.some(v => v != null)) {
    return { years: cap.years, values: cap.peak_demand, dates: [], source: cap.source, note: null };
  }
  return null;
}

/** Latest published peak: {year, mw, date, source, note} or null. */
export function latestPeak(supply) {
  const s = peakSeries(supply);
  if (!s) return null;
  for (let i = s.years.length - 1; i >= 0; i--) {
    if (s.values[i] != null) {
      return { year: s.years[i], mw: s.values[i], date: s.dates[i] || null, source: s.source, note: s.note,
        label: s.labels ? `FY ${s.labels[i]}` : String(s.years[i]) };
    }
  }
  return null;
}

/** The peak series laid on other years (e.g. the capacity block's), null where absent. */
export function peakOnYears(supply, years) {
  const s = peakSeries(supply);
  if (!s || s.basis === 'fiscal') return null;     // fiscal years do not lay on calendar years
  const byYear = new Map(s.years.map((y, i) => [y, s.values[i]]));
  const out = years.map(y => byYear.get(y) ?? null);
  return out.some(v => v != null) ? out : null;
}
