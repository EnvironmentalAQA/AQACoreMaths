"""Download every public AQA Level 3 Certificate in Mathematical Studies (Core Maths, 1350) question paper, mark scheme and
examiners' report, plus the specimen papers, from aqa.org.uk into official-papers/.  The preliminary material (PM) for each
series is NOT copied: the site links to it on AQA's CDN (manifest.json keeps the URLs).

AQA's assessment-resources page embeds a JSON list of its files (originalFilename + CDN url); we keep the standard-format
documents (not the modified/enlarged MQP papers) and save them under clean names:

    AQA-1350-{1|2A|2B|2C}-{QP|MS|ER}-{JUN16..JUN25|NOV21|SPEC}.pdf   (DB = the data/formulae sheet printed with a paper)

Paper 1 (13501): Compulsory content; Paper 2 (13502A/B/C): 2A Statistical techniques, 2B Critical path and risk analysis,
2C Graphical techniques.  Each paper 60 marks, 1 hour 30 minutes.

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/mathematics/level-3-certificate/mathematical-studies-1350/assessment-resources"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    """-> (clean name, download?)  Preliminary material is recorded (linked) but not downloaded."""
    o = orig.upper()
    if "MQP" in o or "-CM-" in o or "MEA" in o:
        return None, False
    m = re.match(r"AQA-1350(1|2A|2B|2C)-(SQP|SMS|SPM|SQP-CR)\.PDF$", o)
    if m:
        k = {"SQP": "QP", "SQP-CR": "QP", "SMS": "MS", "SPM": "PM"}[m.group(2)]
        return f"AQA-1350-{m.group(1)}-{k}-SPEC.pdf", k != "PM"
    m = re.match(r"AQA-1350(1|2|2A|2B|2C)-(QP|MS|W-MS|WRE|PM|DB|INS)-((?:JUN|NOV)\d\d)\.PDF$", o)
    if m:
        kind = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER", "PM": "PM", "DB": "DB", "INS": "INS"}[m.group(2)]
        return f"AQA-1350-{m.group(1)}-{kind}-{m.group(3)}.pdf", kind not in ("PM",)
    return None, False


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name, dl = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2), "download": dl}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        if not r["download"]:
            continue
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
