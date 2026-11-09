"""Build the listed-group sets for R8 (ANEEL fine notices since 2023) and P7 (FIDC cedentes, 2026-09).

Inputs: /tmp/sigcat/aneel_auto_infracao.csv (ANEEL open data, fetched 2026-11-09, Last-Modified 2026-11-02) and
/tmp/sigcat/inf_mensal_fidc_202609.zip (CVM open data, fetched 2026-11-09, Last-Modified 2026-11-07).
Output: set_*.txt files in keranos/out/nowcast-spike/signal-catalog/, read by instrument_overlap.py.
"""
import csv, io, re, zipfile, collections
from pathlib import Path

NS = Path.home() / "projects/personal/keranos/out/nowcast-spike"
OUT = NS / "signal-catalog"


def digits(s):
    return re.sub(r"\D", "", s or "")


member2listed = collections.defaultdict(set)
for r in csv.DictReader(open(NS / "b2/group_map.csv")):
    lr, sr = r["listed_root"], r["sub_root"]
    member2listed[lr].add(lr)
    if sr and sr != "00000000" and len(set(sr)) > 1:
        member2listed[sr].add(lr)

raw = open("/tmp/sigcat/aneel_auto_infracao.csv", "rb").read()
txt = raw[3:].decode("utf-8") if raw[:3] == b"\xef\xbb\xbf" else raw.decode("utf-8")
rows = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
r8 = set()
for r in rows:
    c = digits(r["NumCPFCNPJAgenteFiscalizado"])
    if len(c) == 14 and (r["DatLavraturaAutoInfracao"] or "") >= "2023-01-01":
        r8 |= member2listed.get(c[:8], set())
(OUT / "set_R8_ANEEL_fine_notice_since_2023_over_the_group.txt").write_text("\n".join(sorted(r8)))
print("R8 rows", len(rows), "groups", len(r8))

Z = zipfile.ZipFile("/tmp/sigcat/inf_mensal_fidc_202609.zip")
tab1 = next(n for n in Z.namelist() if "tab_I_" in n)
tab2 = next(n for n in Z.namelist() if "tab_II_" in n)
pub_funds = set()
for r in csv.DictReader(io.TextIOWrapper(Z.open(tab2), encoding="latin1"), delimiter=";"):
    try:
        if float(r["TAB_II_I_VL_SETOR_PUBLICO"] or 0) > 0:
            pub_funds.add(r["CNPJ_FUNDO_CLASSE"])
    except ValueError:
        pass
ced, cedpub = set(), set()
for r in csv.DictReader(io.TextIOWrapper(Z.open(tab1), encoding="latin1"), delimiter=";"):
    try:
        recpub = float(r.get("TAB_I2A7_VL_CRED_RECEITA_PUBLICA") or 0) > 0
    except ValueError:
        recpub = False
    for i in range(1, 10):
        c = digits(r.get(f"TAB_I2A12_CPF_CNPJ_CEDENTE_{i}"))
        if len(c) == 14:
            groups = member2listed.get(c[:8], set())
            ced |= groups
            if recpub or r["CNPJ_FUNDO_CLASSE"] in pub_funds:
                cedpub |= groups
(OUT / "set_P7_FIDC_cedente_2026-09_over_the_group.txt").write_text("\n".join(sorted(ced)))
print("P7 groups named as cedente", len(ced), "in a fund with public receivables", len(cedpub))
