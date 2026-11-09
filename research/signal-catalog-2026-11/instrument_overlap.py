"""Count, per catalog signal, the listed firms the signal covers and how many of them had a liquid put in 2025.

Inputs are files already on disk (CVM open data, the PGFN extract, the CDA sample, the local put-liquidity list).
Outputs go to keranos/out (data stays out of this repo). No signal is joined with returns.
"""
import csv, io, re, sys, zipfile, collections, os
from pathlib import Path

NS = Path.home() / "projects/personal/keranos/out/nowcast-spike"
OUT = NS / "signal-catalog"
REF = NS / "cvm-cache/cvmref"
EQ = re.compile(r"[A-Z]{4}(3|4|5|6|11)")


def digits(s):
    return re.sub(r"\D", "", s or "")


# listed CNPJ root -> ticker roots (Bolsa, equity tickers)
root2tick = collections.defaultdict(set)
for line in open(REF / "tickers.txt", encoding="utf-8", errors="replace"):
    p = line.rstrip("\n").split("|")
    if len(p) >= 4 and p[3] == "Bolsa" and EQ.fullmatch(p[2]):
        root2tick[digits(p[0])[:8]].add(p[2][:4])
LISTED = set(root2tick)

# put-liquid companies 2025: put trades on at least half of the 250 sessions
put = {}
for r in csv.DictReader(open(OUT / "put_liquidity_2025.csv"), delimiter=";"):
    put[r["root"]] = (r["kind"], int(r["put_days"]))
PUT_HALF = {k for k, (kind, d) in put.items() if kind == "company" and d >= 125}

# group map: listed root -> member roots (listed root itself + FRE subsidiaries), placeholder roots dropped
member2listed = collections.defaultdict(set)
for r in csv.DictReader(open(NS / "b2/group_map.csv")):
    lr, sr = r["listed_root"], r["sub_root"]
    member2listed[lr].add(lr)
    if sr and sr != "00000000" and len(set(sr)) > 1:
        member2listed[sr].add(lr)

signals = {}


def add(name, roots):
    signals[name] = {r for r in roots if r in LISTED}


# PGFN 2026 Q2 extract, rolled up to the listed group
def pgfn_groups(fname, pred=lambda r: True):
    g = set()
    for r in csv.DictReader(open(NS / "b2/extract/2026_trimestre_02" / fname, encoding="utf-8", errors="replace")):
        root = digits(r["CPF_CNPJ"])[:8]
        if len(digits(r["CPF_CNPJ"])) == 14 and pred(r):
            g |= member2listed.get(root, set())
    return g

add("J9 PGFN non-social-security stock, any row (2026Q2)", pgfn_groups("Dados_abertos_Nao_Previdenciario.zip.csv"))
add("J9b PGFN stock 'Em cobranca' (2026Q2)", pgfn_groups("Dados_abertos_Nao_Previdenciario.zip.csv", lambda r: "cobran" in r["TIPO_SITUACAO_INSCRICAO"].lower()))
add("J10 PGFN FGTS or social-security rows (2026Q2)", pgfn_groups("Dados_abertos_FGTS.zip.csv") | pgfn_groups("Dados_abertos_Previdenciario.zip.csv"))

# K1: groups with new PGFN registrations in at least one dump 2023Q1-2025Q3 (B2 events)
add("K1 PGFN new registrations over the group (B2 events)", {r["listed_root"] for r in csv.DictReader(open(NS / "b2/events_b2.csv")) if float(r["new"] or 0) > 0})

# M6: CDA fund short book, June 2026 (roots are ticker roots already)
short_roots = set()
for r in csv.DictReader(open("/tmp/mcda/cda_fi_BLC_4_202606.csv", encoding="latin1"), delimiter=";"):
    if "recebidos em empr" in r["TP_APLIC"].lower() and EQ.fullmatch(r["CD_ATIVO"] or ""):
        short_roots.add(r["CD_ATIVO"][:4])
tick2root = {t: r for r, ts in root2tick.items() for t in ts}
add("M6 CDA fund short book (2026-06)", {tick2root[t] for t in short_roots if t in tick2root})

# DFP 2025 (E rows)
Z = zipfile.ZipFile("/tmp/famE/dfp_cia_aberta_2025.zip")
def zrows(name):
    return csv.DictReader(io.TextIOWrapper(Z.open(name), encoding="latin1"), delimiter=";")
idx = [r for r in zrows("dfp_cia_aberta_2025.csv") if r["DT_REFER"] == "2025-12-31"]
add("E1 DFP FY2025 filed (accruals universe)", {digits(r["CNPJ_CIA"])[:8] for r in idx})
add("E14 DFP FY2025 re-presented (VERSAO>=2)", {digits(r["CNPJ_CIA"])[:8] for r in idx if r["VERSAO"] != "1"})
par = list(zrows("dfp_cia_aberta_parecer_2025.csv"))
add("E12 auditor opinion not clean (FY2025)", {digits(r["CNPJ_CIA"])[:8] for r in par if r["DT_REFER"] == "2025-12-31" and r["TP_RELAT_AUD"] in ("Com Ressalva", "Negativa de Opinião", "Adverso")})
gc = re.compile(r"incerteza (relevante|significativa) relacionada (com|à) a? ?continuidade operacional", re.I)
add("E13 going-concern paragraph (FY2025, strict)", {digits(r["CNPJ_CIA"])[:8] for r in par if r["DT_REFER"] == "2025-12-31" and gc.search(r.get("TXT_PARECER_DECL") or "")})
sf = re.compile(r"risco sacado|sacado|forfait|confirming|fornecedor(es)?\s*(-|–)?\s*conv[eê]nio|reverse factoring", re.I)
sfneg = re.compile(r"cooperação|empreiteiro", re.I)
sfirms = set()
for nm in ("dfp_cia_aberta_BPP_con_2025.csv", "dfp_cia_aberta_BPP_ind_2025.csv"):
    for r in zrows(nm):
        if r["DT_REFER"] == "2025-12-31" and r["ORDEM_EXERC"].startswith("ÚLT") and sf.search(r["DS_CONTA"]) and not sfneg.search(r["DS_CONTA"]):
            try:
                if float(r["VL_CONTA"]) != 0:
                    sfirms.add(digits(r["CNPJ_CIA"])[:8])
            except ValueError:
                pass
add("E11 supplier-finance line on the balance sheet (FY2025)", sfirms)

# FRE-11: FRE 2025 re-presentation count
ver = collections.Counter()
for r in csv.DictReader(open(REF / "fre_cia_aberta_2025.csv", encoding="latin1"), delimiter=";"):
    ver[digits(r["CNPJ_CIA"])[:8]] += 1
add("FRE-11 FRE 2025 filed (universe)", set(ver))
add("FRE-11b FRE 2025 with >= 10 versions", {k for k, v in ver.items() if v >= 10})

# FRE-1: related-party transactions with a non-zero amount (FRE 2025 item table, last version only)
rp = set()
for r in csv.DictReader(open(REF / "fre_cia_aberta_transacao_parte_relacionada_2025.csv", encoding="latin1"), delimiter=";"):
    try:
        if float((r.get("Montante_Envolvido") or "0").replace(",", ".")) > 0 and "Controlada" not in (r.get("Relacao_Emissor") or ""):
            rp.add(digits(r["CNPJ_Companhia"])[:8])
    except ValueError:
        pass
add("FRE-1 related-party transactions with an amount > 0 (FRE 2025, non-subsidiary counterparties)", rp)

# IPE 2024-2025 (I rows)
ipe = []
for y in (2024, 2025):
    ipe += list(csv.DictReader(open(NS / f"cvm-cache/ipe/ipe_cia_aberta_{y}.csv", encoding="latin1"), delimiter=";"))
add("I12 blockholder sell-down declaration art. 12 (2024-25)", {digits(r["CNPJ_Companhia"])[:8] for r in ipe if r["Especie"].startswith("Declaração de Alienação de Participação Acionária Relevante")})
add("I1 debenture-holder meeting call (AGDEB edital, 2024-25)", {digits(r["CNPJ_Companhia"])[:8] for r in ipe if r["Tipo"] == "AGDEB" and r["Especie"].startswith("Edital de Convoca")})
late = set()
for r in ipe:
    if r["Tipo"] == "Demonstrações Financeiras Anuais Completas" and r["Versao"] == "1" and r["Data_Referencia"].endswith("-12-31"):
        y = int(r["Data_Referencia"][:4])
        if r["Data_Entrega"] > f"{y + 1}-03-31":
            late.add(digits(r["CNPJ_Companhia"])[:8])
add("I6 annual DF delivered after 31 March (files 2024-25)", late)

# optional external sets written by fetch steps (R8 ANEEL fines, P7 FIDC cedentes)
for extra in sorted(OUT.glob("set_*.txt")):
    nm = extra.stem[4:].replace("_", " ")
    add(nm, {l.strip() for l in open(extra) if l.strip()})

rows = []
for name, s in signals.items():
    ticks = set().union(*(root2tick[r] for r in s)) if s else set()
    rows.append((name, len(s), len(ticks & PUT_HALF)))
w = csv.writer(sys.stdout)
w.writerow(["signal", "listed_firms", "with_liquid_put_2025"])
for r in rows:
    w.writerow(r)
with open(OUT / "instrument_overlap.csv", "w") as f:
    cw = csv.writer(f); cw.writerow(["signal", "listed_firms", "with_liquid_put_2025"]); cw.writerows(rows)
print(f"# listed roots {len(LISTED)}, put-liquid company roots {len(PUT_HALF)}, mapped listed roots with liquid put {len({r for r in LISTED if root2tick[r] & PUT_HALF})}", file=sys.stderr)
