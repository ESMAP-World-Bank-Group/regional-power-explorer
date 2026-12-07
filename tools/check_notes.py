"""
Check the country briefing notes against the template and the explorer's data.

The notes (public/data/notes/<ISO3>.html) were drafted with AI assistance and
are not fact-checked. Two checks:

- Template: every block docs/NOTES_TEMPLATE.md requires is there (outline,
  KPI row, charts, tables, trade box, actor map, key points, sources), and
  nothing it forbids is (Wikipedia, recommendations addressed to the World
  Bank, donors or governments, em dashes, stock phrases that read as AI
  prose), and the prose stays within the word budget.
- Figures: the headline figures (the "kpi" boxes) for generation, installed
  capacity and electricity access are compared with supply/<ISO3>.json and
  access.json for the same year where the note gives one, else the latest.

It never changes a note. Without arguments it checks every note and writes
docs/NOTES_QA.md. With country codes it checks those notes only, prints what
it finds and exits 1 if one misses the template:
    python tools/check_notes.py
    python tools/check_notes.py NPL CAF
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public" / "data"
REPORT = ROOT / "docs" / "NOTES_QA.md"
THRESHOLD = 0.15
KPI = re.compile(r'<div class="kpi-val">(.*?)</div>\s*<div class="kpi-lbl">(.*?)</div>', re.S)
# Labels that name something other than the national total: part of the
# population or the fleet, one fuel, another scope or a derated figure.
SKIP = ("rural", "urban", "target", "cooking", "pre-war", "with imports", "storage", "reservoir",
        "pipeline", "planned", "peak", "share", "export", "import", "demand", "per capita",
        "solar", "wind", "hydro", "coal", "gas", "geotherm", "nuclear", "renewable", "thermal",
        "effective", "available", "remaining", "firm", "dependable", "domestic", "grid-connected")


OUTLINE = ("1. Energy context", "2. The electricity system", "3. Sector organisation and actors",
           "4. Key issues and dynamics", "5. Key points")
DISCLOSURE = "It is recommended to double-check figures and sources before use."
# A recommendation addressed to a financier or a government, which the notes must not make.
ADVICE = re.compile(r"\b(World Bank|the Bank|IDA|IFC|ESMAP|MIGA|donors?|development partners|"
                    r"the government|governments)\b[^.;:]{0,120}?\b(should|must|ought to|needs? to)\b", re.I)
# Words of prose: tables, the actor map, captions, chart titles, KPIs, headings and
# sources are not counted.
WORDS = (650, 1250)
# Stock words and turns of phrase that make a note read as AI prose (docs/NOTES_TEMPLATE.md,
# "Plain style"). Headings are not searched, so "Key issues and dynamics" is allowed.
STOCK = re.compile(
    r"\b(landscapes?|pivotal|crucial(?:ly)?|vital|robust|significant(?:ly)?|notably|importantly|"
    r"underscor\w*|showcas\w*|leverag\w*|harness\w*|unlock\w*|foster\w*|bolster\w*|navigat\w*|"
    r"journey|paradox\w*|testament|cornerstone|linchpin|lifeline|game[- ]changer|double-edged|"
    r"crossroads|delv\w*|tapestry|seamless\w*|holistic|multifaceted|nuanced|remarkabl\w*|"
    r"strik(?:ing|ingly)|stark(?:ly)?|moreover|furthermore|in summary|in short|not only|"
    r"plays? an? (?:\w+ )?role|it is worth noting|worth noting)\b"
    r"|(?:^|[.!?]\s+)(?:Overall|Ultimately|In essence),", re.I)


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def prose(body):
    """Body text that counts toward the word budget and is searched for stock phrases."""
    b = re.sub(r"<svg.*?</svg>|<table.*?</table>|<h[1-6][^>]*>.*?</h[1-6]>", " ", body, flags=re.S)
    b = re.sub(r'<(div|p|span)[^>]*class="(?:sources|fig-caption|chart-title|chart-center-val|chart-center-lbl|'
               r'kpi-val|kpi-lbl|label|doc-title|doc-sub|trade-title)"[^>]*>.*?</\1>', " ", b, flags=re.S)
    b = re.sub(r'<div class="doc-footer">.*?</div>', " ", b, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", b))


def stock_phrases(body):
    """The stock phrases a note uses, as written."""
    return [m.group().strip(" .!?,") for m in STOCK.finditer(prose(body))]


def structure(page):
    """What a note lacks or contains against docs/NOTES_TEMPLATE.md, as short phrases."""
    head, body = page.split("<body", 1) if "<body" in page else ("", page)
    body = body.split("<script", 1)[0]
    plain = html.unescape(re.sub(r"<[^>]+>", " ", body))
    issues = []
    h2 = [text(h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)]
    if [h for h in h2 if h in OUTLINE] != list(OUTLINE):
        issues.append("outline")
    kpis = len(re.findall(r'class="kpi"', body))
    if kpis != 4:
        issues.append(f"{kpis} KPIs")
    elif any(not re.search(r"20\d\d", text(lbl)) for lbl in re.findall(r'<div class="kpi-lbl">(.*?)</div>', body, re.S)):
        issues.append("KPI without year")
    if DISCLOSURE not in plain:
        issues.append("disclosure line")
    charts = body.count("<canvas")
    if charts < 4:
        issues.append(f"{charts} charts")
    tables = body.count("<table")
    if tables < 2:
        issues.append(f"{tables} tables")
    if 'class="trade-box"' not in body:
        issues.append("trade box")
    m = re.search(r'class="actor-map-wrap".*?</svg>', body, re.S)
    if not (m and "<svg" in m.group()):
        issues.append("actor map")
    if 'class="five-pts"' not in body or len(re.findall(r'class="pt"', body)) != 5:
        issues.append("five key points")
    m = re.search(r'class="sources"[^>]*>(.*?)</div>', body, re.S)
    listed = html.unescape(re.sub(r"<strong>.*?</strong>", "", m.group(1), count=1, flags=re.S)) if m else ""
    entries = [e for e in re.split(r"·|<li|<br", listed) if text(e)]
    if len(entries) < 6:
        issues.append(f"{len(entries)} sources")
    if re.search(r"wikipedia|world factbook", body, re.I):
        issues.append("Wikipedia or Factbook")
    advice = ADVICE.findall(plain)
    if advice:
        issues.append(f"{len(advice)} recommendations")
    dashes = plain.count("—")
    if dashes:
        issues.append(f"{dashes} em dashes")
    stock = stock_phrases(body)
    if stock:
        issues.append(f"{len(stock)} stock phrases")
    words = len(prose(body).split())
    if not WORDS[0] <= words <= WORDS[1]:
        issues.append(f"{words} words of prose")
    return issues


def number(value):
    """The first number in a figure such as '~3.4 GW', '3 447 GWh' or '40,334 MW'."""
    v = re.sub(r"(?<=\d)[\s   ,](?=\d{3}\b)", "", value)
    m = re.search(r"\d+(?:\.\d+)?", v)
    return float(m.group()) if m else None


def series_total(block, year):
    """Total of a supply block for a year (pumped storage left out), or None."""
    if not block or year not in block["years"]:
        return None
    i = block["years"].index(year)
    vals = [s[i] for f, s in block["fuels"].items() if f != "Hydro Pumped Storage" and s[i] is not None]
    return sum(vals) if vals else None


def compare(iso, value, label, supply, access):
    """(measure, year, note figure, data figure, data source) or None."""
    low, unit = label.lower(), value.lower()
    if any(w in low for w in SKIP):
        return None
    x = number(value)
    if x is None:
        return None
    m = re.search(r"20\d\d", label)
    asked = int(m.group()) if m else None
    if "generation" in low and ("twh" in unit or "gwh" in unit):
        block, measure, scale = supply.get("generation"), "Generation (GWh)", 1000 if "twh" in unit else 1
    elif "capacity" in low and ("gw" in unit or "mw" in unit):
        block, measure, scale = supply.get("capacity"), "Installed capacity (MW)", 1000 if "gw" in unit else 1
    elif ("electrification" in low or "access" in low) and "%" in value:
        a = access.get(iso)
        return a and ("Electricity access (%)", a.get("year"), x, a["total"], "World Bank WDI / SE4All")
    else:
        return None
    if not block:
        return None
    year = asked if asked in block["years"] else block["years"][-1]
    total = series_total(block, year)
    return total and (measure, year, x * scale, round(total), block["source"].split("(")[0].strip())


def off(r):
    return abs(r[5] - r[6]) / r[6] if r[6] else 0


def main(only):
    access = json.loads((DATA / "access.json").read_text(encoding="utf-8"))["countries"]
    rows, checks = [], {}
    paths = [DATA / "notes" / f"{iso}.html" for iso in only] if only else sorted((DATA / "notes").glob("*.html"))
    for path in paths:
        iso = path.stem
        if not path.exists():
            sys.exit(f"{iso}: no note at {path.relative_to(ROOT)}")
        page = path.read_text(encoding="utf-8")
        checks[iso] = structure(page)
        sp = DATA / "supply" / f"{iso}.json"
        supply = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
        for value, label in KPI.findall(page):
            value, label = text(value), text(label)
            c = compare(iso, value, label, supply, access)
            if c:
                rows.append((iso, value, label, *c))

    flagged = sorted((r for r in rows if off(r) > THRESHOLD), key=lambda r: (r[3], -off(r)))
    if only:
        for iso, issues in checks.items():
            print(f"{iso}: {'meets the template' if not issues else 'misses the template: ' + ', '.join(issues)}")
            page = (DATA / "notes" / f"{iso}.html").read_text(encoding="utf-8")
            body = page.split("<body", 1)[-1].split("<script", 1)[0]
            print(f"  {len(prose(body).split())} words of prose (budget {WORDS[0]}-{WORDS[1]})")
            stock = stock_phrases(body)
            if stock:
                print(f"  stock phrases: {', '.join(stock)}")
        for r in rows:
            flag = "  DIFFERS" if off(r) > THRESHOLD else ""
            print(f"  {r[0]} {r[2]}: note {r[1]}, explorer {r[6]:,} ({r[4]}){flag}")
        sys.exit(1 if any(checks.values()) else 0)

    ok = sorted(iso for iso, issues in checks.items() if not issues)
    lines = [
        "# Briefing notes QA",
        "",
        "Written by `tools/check_notes.py`; do not edit by hand. The briefing notes were drafted",
        "with AI assistance and are not fact-checked. Each note is checked against the template",
        "in `docs/NOTES_TEMPLATE.md`, and its headline figures for generation, installed capacity",
        "and electricity access are compared with the explorer's data, for the year the note",
        "names, else the data's latest year.",
        "",
        "## Template",
        "",
        f"{len(ok)} of {len(checks)} notes meet the template"
        + (f": {', '.join(ok)}." if ok else "."),
        "",
        "| Country | What is missing or not allowed |",
        "|---|---|",
    ]
    lines += [f"| {iso} | {', '.join(issues)} |" for iso, issues in sorted(checks.items()) if issues]
    lines += [
        "",
        "## Headline figures",
        "",
        "Reasons a figure differs, and what to do:",
        "",
        "- **The note is wrong or out of date.** Correct the note.",
        "- **Different definition.** Notes often give grid-connection rates, while the explorer",
        "  uses World Bank WDI access, which counts off-grid solar. Say which in the note.",
        "- **Different scope or year** (pre-war, \"with imports\", a 2025 estimate). Name it in the",
        "  label; labels with such words are skipped here.",
        "",
        "| Measure | Compared | Within 15% | Differ by more |",
        "|---|---|---|---|",
    ]
    for measure in ("Generation (GWh)", "Installed capacity (MW)", "Electricity access (%)"):
        m = [r for r in rows if r[3] == measure]
        bad = sum(1 for r in m if off(r) > THRESHOLD)
        lines.append(f"| {measure} | {len(m)} | {len(m) - bad} | {bad} |")
    lines += ["", "### Figures that differ by more than 15%", "",
              "| Country | Note says | Note label | Measure | Year | Explorer data | Data source | Difference |",
              "|---|---|---|---|---|---|---|---|"]
    for r in flagged:
        lines.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[6]:,} | {r[7]} | {(r[5] - r[6]) / r[6]:+.0%} |")
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(ok)} of {len(checks)} notes meet the template; {len(rows)} figures compared, "
          f"{len(flagged)} differ by more than {THRESHOLD:.0%} -> {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main([a.upper() for a in sys.argv[1:]])
