"""Assemble SIGNAL-CATALOG-2026-11.md from the hand-written parts and the family tables in raw/ (cells copied as is)."""
import re
from pathlib import Path

H = Path(__file__).parent
RAW = H / "raw"
FAMILIES = [
    ("E", "Financial statements, structured (CVM DFP/ITR)", "family-E-statements.md", r"E\d+"),
    ("FRE", "Formulário de Referência items", "family-FRE-governance.md", r"FRE-\d+"),
    ("I", "IPE event documents", "family-I-ipe.md", r"I\d+"),
    ("K", "Group and graph joins (keranos-only)", "family-K-graph.md", r"G\d+"),
    ("R", "Sector regulators", "family-R-regulators.md", r"R\d+"),
    ("J", "Courts, labor and tax", "family-J-courts-tax.md", r"J\d+"),
    ("P", "Public money as distress", "family-P-public-money.md", r"P\d+"),
    ("S", "Physical and remote sensing", "family-S-physical.md", r"(A\d+|S\d+)"),
    ("U", "Behavioral and consumer", "family-U-consumer.md", r"(A9|U\d+)"),
    ("M", "Market data without B3 automation", "family-M-market.md", r"M\d+"),
]


def table(path, idpat):
    """Return the first markdown table whose body rows start with an id matching idpat (header + separator + rows)."""
    lines = Path(path).read_text().splitlines()
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            block = [l.strip() for l in lines[i:j]]
            body = [l for l in block[2:] if re.match(r"^\|\s*" + idpat + r"\s*\|", l)]
            if len(block) >= 3 and body:
                return block[:2] + body, len(body)
            i = j
        else:
            i += 1
    raise SystemExit(f"no table for {idpat} in {path}")


out, total = [], 0
out.append((H / "parts/01-summary-top15.md").read_text().rstrip())
out.append("\n## Catalog by family\n")
out.append("Rows are copied unchanged from the family reports in `raw/`. Columns are the 14 fields of the goal file. "
           "\"see family M\" in an instrument cell means the count is in the top 15 (for ranked rows) or not computed.\n")
counts = []
for code, name, fn, idpat in FAMILIES:
    rows, n = table(RAW / fn, idpat)
    if code == "K":
        rows = rows[:2] + [re.sub(r"^\|\s*G(\d+)\s*\|", r"| K\1 |", r) for r in rows[2:]]
    total += n
    counts.append((code, n))
    out.append(f"### {code}: {name} ({n} rows; raw report `raw/{fn}`)\n")
    out.append("\n".join(rows) + "\n")
labels, nl = table(RAW / "family-D-labels.md", r"D\d+")
out.append("## Ground-truth labels\n")
out.append(f"Label sources for a misstatement or distress model ({nl} rows; raw report `raw/family-D-labels.md`). "
           "Every label carries the date it became public, and most are right-censored: an act from 2024 can surface in "
           "2027, so a zero is inconclusive, not a refutation. The Brazilian literature builds the misstatement label from "
           "CVM sanction proceedings (PAS) plus CVM orders to restate (Medrado 2016, Nascimento 2020; scout "
           "`governance-tunneling-misstatement-labels`).\n")
out.append("\n".join(labels) + "\n")
out.append((H / "parts/02-operator-decisions.md").read_text().rstrip() + "\n")
out.append((H / "parts/03-excluded.md").read_text().rstrip() + "\n")
lit, nlit = table(RAW / "family-L-literature.md", r"\*\*[A-Z]+\*\*[^|]*")
out.append("## Literature map\n")
out.append("Per family: the metaxon synthesis if one exists, the primary papers (\"verified\" means a search result showed "
           "the title and the venue), the Brazilian evidence, and the gap. Raw report: `raw/family-L-literature.md`. "
           "Scout reports saved on 2026-11-09 in `~/projects/personal/metaxon/outputs/reports/`: "
           "`scout-2026-11-09-forensic-accounting-short-seller-method.md`, "
           "`scout-2026-11-09-governance-tunneling-misstatement-labels.md`, "
           "`scout-2026-11-09-crash-risk-options-lending.md`, "
           "`scout-2026-11-09-alt-data-satellite-consumer-complaints.md`, "
           "`scout-2026-11-09-litigation-regulatory-stress.md`. Correction: the U row below says consumidor.gov.br has "
           "company ids; it does not (Method notes, item 9).\n")
out.append("\n".join(lit) + "\n")
out.append((H / "parts/04-method-notes.md").read_text().rstrip() + "\n")
text = "\n".join(out)
text = re.sub(r"The catalog holds \d+ candidate rows in \d+ signal families plus \d+ ground-truth label sources",
              f"The catalog holds {total} candidate rows in {len(FAMILIES)} signal families plus {nl} ground-truth label sources", text)
(H.parent / "SIGNAL-CATALOG-2026-11.md").write_text(text)
print("rows", total, counts, "labels", nl, "literature rows", nlit)
