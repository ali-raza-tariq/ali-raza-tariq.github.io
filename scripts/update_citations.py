"""Weekly citation refresh for index.html.

Reads citation counts from OpenAlex (free, no key) by DOI and updates the
numbers marked with data-cite="..." in index.html.

Counts only go UP: OpenAlex usually counts fewer citations than Google
Scholar, so the page keeps the higher of the current number and the new one.
To set Scholar numbers by hand, edit them in index.html; the script keeps them.
"""
import json, os, re, sys, time, urllib.request, datetime

MAILTO = os.environ.get("OPENALEX_MAILTO", "")  # optional; set as a repo secret
PAPERS = {
    "sequoia": "10.1145/3419111.3421306",
    "missit":  "10.1145/3313831.3376259",
    "wosc":    "10.1145/3429880.3430102",
    "noms":    "10.1109/noms59830.2024.10575188",
}

def openalex(doi):
    url = f"https://api.openalex.org/works/doi:{doi}?select=cited_by_count" + (f"&mailto={MAILTO}" if MAILTO else "")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return int(json.load(r)["cited_by_count"])
        except Exception as e:
            print(f"  {doi}: attempt {attempt+1} failed ({e})")
            time.sleep(5)
    return None

html = open("index.html", encoding="utf-8").read()
original = html

def current(key):
    m = re.search(rf'data-cite="{key}">(\d+)<', html)
    return int(m.group(1)) if m else 0

counts = {k: openalex(doi) for k, doi in PAPERS.items()}
print("OpenAlex:", counts)
if all(v is None for v in counts.values()):
    sys.exit("OpenAlex unreachable; leaving the page unchanged.")

def setnum(key, value):
    global html
    html = re.sub(rf'(data-cite="{key}">)\d+(<)', rf'\g<1>{value}\g<2>', html)

# Per-paper: only raise
seq_new = max(current("sequoia"), counts["sequoia"] or 0)
setnum("sequoia", seq_new)

# Total: only raise
oa_total = sum(v or 0 for v in counts.values())
total_new = max(current("total"), oa_total)
setnum("total", total_new)
html = re.sub(r'\d+\+ citations, 3 U\.S\. patents', f'{total_new}+ citations, 3 U.S. patents', html)

if html != original:
    html = re.sub(r'(<span data-updated>)[^<]*(<)',
                  rf'\g<1>{datetime.date.today():%b %Y}\g<2>', html)
    open("index.html", "w", encoding="utf-8").write(html)
    print(f"Updated: total={total_new}, sequoia={seq_new}")
else:
    print("No change.")
