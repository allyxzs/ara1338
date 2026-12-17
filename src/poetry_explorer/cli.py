import argparse, json, sys
from .core import analyze, chart_svg, demo_poems
from .server import serve

TITLES = {"en": "ARA 1338 — Poetry Explorer (demo, 2026-12-17)",
          "pt": "ARA 1338 — Explorador de Poesia (demo, 2026-12-17)",
          "es": "ARA 1338 — Explorador de Poesía (demo, 2026-12-17)"}
WORDS = {
    "en": ("poems", "links", "clusters", "bridge poem", "top theme", "farthest pair",
           "hops", "strongest link", "path"),
    "pt": ("poemas", "ligações", "clusters", "poema-ponte", "tema mais conectado",
           "par mais distante", "saltos", "ligação mais forte", "caminho"),
    "es": ("poemas", "enlaces", "clústeres", "poema puente", "tema más conectado",
           "par más distante", "saltos", "enlace más fuerte", "camino"),
}

def show(s, lang="en"):
    w = WORDS.get(lang, WORDS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for n in s["nodes"]:
        nbrs = ", ".join(f'{x["title"]} ({x["weight"]})' for x in n["neighbors"])
        print(f'- {n["title"]:<24} deg {n["weighted_degree"]:>2}  '
              f'centrality {n["centrality"]:.3f}  cluster {n["cluster"]}  -> {nbrs}')
    c = s["curiosities"]
    print(f'{s["count"]} {w[0]} · {s["edge_count"]} {w[1]} · {len(s["clusters"])} {w[2]}')
    print(f'{w[3]}: {c["bridge_poem"]["title"]} (betweenness {c["bridge_poem"]["betweenness"]})')
    if c["top_theme"]:
        print(f'{w[4]}: {c["top_theme"]["theme"]} ({c["top_theme"]["poems"]} {w[0]})')
    if c["farthest_pair"]:
        f = c["farthest_pair"]
        print(f'{w[5]}: {f["from"]} <> {f["to"]} ({f["hops"]} {w[6]})')
    if c["strongest_pair"]:
        sp = c["strongest_pair"]
        print(f'{w[7]}: {sp["from"]} <> {sp["to"]} (weight {sp["weight"]})')
    if "path" in s:
        print(f'{w[8]}: ' + (" -> ".join(s["path"]["path"]) or "—"))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1338 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1338")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "explore", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--from", dest="start")
    ap.add_argument("--to", dest="goal")
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_poems(), a.start, a.goal), a.lang); return 0
    if a.cmd == "explore":
        if not a.arg:
            print("usage: ara1338 explore exemplo/poemas.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        poems = data["poems"] if isinstance(data, dict) else data
        show(analyze(poems, a.start, a.goal), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_poems()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
