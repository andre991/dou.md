"""Sonda a API do Querido Diário (avaliação, não faz parte do pipeline)."""
import json, os, time, urllib.request, urllib.parse, collections

import ssl, sys
UA = {"User-Agent": "dou-md-avaliacao/0.1 (+https://github.com/andre991/dou.md)", "Accept": "application/json"}
def req(u): return urllib.request.Request(u, headers=UA)
CTX = ssl.create_default_context()
try:
    CTX.set_ciphers("DEFAULT:@SECLEVEL=1")
except Exception: pass
API = None
for cand in ["https://api.queridodiario.org.br", "https://api.queridodiario.ok.org.br"]:
    try:
        for rota in ["/health", "/cities?city_name=Salvador", "/gazettes?size=1&territory_ids=2927408"]:
            try:
                with urllib.request.urlopen(req(cand + rota), timeout=90, context=CTX) as r:
                    print("ok", cand + rota, r.status, r.read(300)); API = cand
            except Exception as e:
                print("falhou", cand + rota, e)
        if API: break
    except Exception as e:
        print("candidato falhou", cand, e)
print("API usada:", API)
if not API: sys.exit(0)
OUT = "saida"
os.makedirs(OUT, exist_ok=True)

def get(path, **params):
    url = API + path + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
    for i in range(2):
        try:
            with urllib.request.urlopen(req(url), timeout=90, context=CTX) as r:
                return json.load(r)
        except Exception as e:
            print("erro", url, e); time.sleep(3 * (i + 1))
    return None

def save(name, obj):
    with open(f"{OUT}/{name}", "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)

cities = get("/cities", levenshtein_distance=0)
save("cities.json", cities)
cs = (cities or {}).get("cities", [])
disp = [c for c in cs if c.get("availability_date")]
print("municipios listados:", len(cs), "com availability_date:", len(disp))
uf = collections.Counter(c.get("state_code") for c in disp)
print("por UF:", dict(sorted(uf.items())))
anos = collections.Counter((c.get("availability_date") or "")[:4] for c in disp)
print("inicio da cobertura por ano:", dict(sorted(anos.items())))
pops = [c for c in disp if c.get("territory_name") in ("São Paulo","Rio de Janeiro","Belo Horizonte","Salvador","Fortaleza","Manaus","Curitiba","Recife","Porto Alegre","Goiânia","Belém","Brasília","Campinas","Natal")]
print("capitais/grandes cobertas:", [(c["territory_name"], c["state_code"], c["availability_date"]) for c in pops])

tot = get("/gazettes", size=1)
save("gazettes_total.json", tot)
print("total de edições:", (tot or {}).get("total_gazettes"))
for ano in range(2015, 2027):
    r = get("/gazettes", published_since=f"{ano}-01-01", published_until=f"{ano}-12-31", size=1)
    print("ano", ano, (r or {}).get("total_gazettes")); time.sleep(1)
ult = get("/gazettes", published_since="2026-11-01", published_until="2026-11-30", size=1)
print("nov/2026:", (ult or {}).get("total_gazettes"))
ult = get("/gazettes", published_since="2026-12-01", size=5, sort_by="descending_date")
save("recentes.json", ult)

# amostra: 6 municípios variados, últimas edições, baixar texto
amostra = ["3550308", "3304557", "2927408", "4106902", "2700706", "3509502"]
for tid in amostra:
    r = get("/gazettes", territory_ids=tid, size=3, sort_by="descending_date")
    save(f"gazettes_{tid}.json", r)
    for g in (r or {}).get("gazettes", [])[:2]:
        print(tid, g.get("territory_name"), g.get("date"), g.get("edition"), g.get("is_extra_edition"), g.get("url"), g.get("txt_url"))
        t = g.get("txt_url")
        if t:
            try:
                with urllib.request.urlopen(req(t), timeout=120, context=CTX) as resp:
                    txt = resp.read()
                fn = f"{OUT}/txt_{tid}_{g.get('date')}_{g.get('edition') or 'x'}.txt"
                open(fn, "wb").write(txt)
                print("   txt bytes:", len(txt)); print("   ---INICIO---"); print(txt[:1500].decode("utf-8","replace")); print("   ---FIM---")
            except Exception as e:
                print("   txt erro", e)
    time.sleep(1)

# endpoints extras
for p in ["/docs", "/openapi.json", "/aggregates/SP", "/cities/3550308"]:
    r = None
    try:
        with urllib.request.urlopen(req(API + p), timeout=60, context=CTX) as resp:
            b = resp.read(); r = len(b)
            if p.endswith(".json"): open(f"{OUT}/openapi.json", "wb").write(b)
            if p.startswith("/aggregates") or p.startswith("/cities/"): open(f"{OUT}/{p.strip('/').replace('/','_')}.json", "wb").write(b)
    except Exception as e:
        r = str(e)
    print("endpoint", p, r)

try:
    spec = json.load(open(f"{OUT}/openapi.json"))
    for path, ops in spec.get("paths", {}).items():
        for m, op in ops.items():
            print("rota", m.upper(), path, [x.get("name") for x in op.get("parameters", [])])
except Exception as e:
    print("openapi erro", e)
try:
    g = json.load(open(f"{OUT}/gazettes_3550308.json"))["gazettes"][0]; print("exemplo campos:", json.dumps(g, ensure_ascii=False)[:1200])
except Exception as e: print("exemplo erro", e)
