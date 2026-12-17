"""Core of ARA 1338 Poetry Explorer: a weighted graph of poems linked by
shared themes and images, with centrality, shortest paths, clusters and
deterministic curiosities derived from the data."""
import math
from collections import Counter, deque

DATE = "2026-12-17"

def _norm(values):
    return sorted({str(v).strip().lower() for v in (values or []) if str(v).strip()})

def validate(poems):
    if not poems:
        raise ValueError("no poems")
    seen = set()
    for p in poems:
        title = str(p.get("title", "")).strip()
        if not title:
            raise ValueError("poem without title")
        if title in seen:
            raise ValueError(f"duplicate title: {title}")
        seen.add(title)
        if not _norm(p.get("themes")) and not _norm(p.get("images")):
            raise ValueError(f"poem without themes or images: {title}")

def build_graph(poems):
    """Adjacency {title: {neighbour: {weight, shared_themes, shared_images}}}.
    Weight = 2 per shared theme + 1 per shared image."""
    validate(poems)
    graph = {p["title"]: {} for p in poems}
    for i, a in enumerate(poems):
        for b in poems[i + 1:]:
            st = sorted(set(_norm(a.get("themes"))) & set(_norm(b.get("themes"))))
            si = sorted(set(_norm(a.get("images"))) & set(_norm(b.get("images"))))
            weight = 2 * len(st) + len(si)
            if weight:
                edge = {"weight": weight, "shared_themes": st, "shared_images": si}
                graph[a["title"]][b["title"]] = edge
                graph[b["title"]][a["title"]] = edge
    return graph

def strongest_neighbors(graph, title, limit=3):
    if title not in graph:
        raise ValueError(f"unknown poem: {title}")
    ranked = sorted(graph[title].items(), key=lambda kv: (-kv[1]["weight"], kv[0]))
    return [{"title": t, "weight": e["weight"], "shared_themes": e["shared_themes"],
             "shared_images": e["shared_images"]} for t, e in ranked[:limit]]

def centrality(graph):
    """Weighted degree, normalized by the strongest node (0..1)."""
    raw = {t: sum(e["weight"] for e in nbrs.values()) for t, nbrs in graph.items()}
    top = max(raw.values()) if raw else 0
    return {t: {"weighted_degree": raw[t], "degree": len(graph[t]),
                "centrality": round(raw[t] / top, 3) if top else 0.0}
            for t in sorted(graph)}

def shortest_path(graph, start, goal):
    """BFS shortest path (fewest hops); neighbours visited in weight order."""
    for t in (start, goal):
        if t not in graph:
            raise ValueError(f"unknown poem: {t}")
    if start == goal:
        return {"path": [start], "hops": 0, "total_weight": 0}
    prev = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        nbrs = sorted(graph[node], key=lambda t: (-graph[node][t]["weight"], t))
        for nxt in nbrs:
            if nxt not in prev:
                prev[nxt] = node
                if nxt == goal:
                    queue.clear(); break
                queue.append(nxt)
    if goal not in prev:
        return {"path": [], "hops": -1, "total_weight": 0}
    path, node = [], goal
    while node is not None:
        path.append(node); node = prev[node]
    path.reverse()
    total = sum(graph[path[i]][path[i + 1]]["weight"] for i in range(len(path) - 1))
    return {"path": path, "hops": len(path) - 1, "total_weight": total}

def communities(graph, min_weight=3):
    """Simple clusters: connected components using only edges >= min_weight."""
    seen, clusters = set(), []
    for title in sorted(graph):
        if title in seen:
            continue
        comp, queue = [], deque([title]); seen.add(title)
        while queue:
            node = queue.popleft(); comp.append(node)
            for nxt, e in sorted(graph[node].items()):
                if e["weight"] >= min_weight and nxt not in seen:
                    seen.add(nxt); queue.append(nxt)
        clusters.append(sorted(comp))
    return sorted(clusters, key=lambda c: (-len(c), c[0]))

def _betweenness(graph):
    """Unweighted betweenness (Brandes), deterministic."""
    cb = {t: 0.0 for t in graph}
    for s in sorted(graph):
        stack, pred = [], {t: [] for t in graph}
        sigma = {t: 0 for t in graph}; sigma[s] = 1
        dist = {t: -1 for t in graph}; dist[s] = 0
        queue = deque([s])
        while queue:
            v = queue.popleft(); stack.append(v)
            for w in sorted(graph[v]):
                if dist[w] < 0:
                    dist[w] = dist[v] + 1; queue.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]; pred[w].append(v)
        delta = {t: 0.0 for t in graph}
        while stack:
            w = stack.pop()
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s:
                cb[w] += delta[w]
    return {t: round(v / 2, 3) for t, v in cb.items()}

def curiosities(poems, graph):
    cent = centrality(graph)
    between = _betweenness(graph)
    bridge = max(sorted(between), key=lambda t: between[t]) if between else None
    theme_poems = Counter()
    for p in poems:
        theme_poems.update(_norm(p.get("themes")))
    theme_weight = Counter()
    for a, nbrs in graph.items():
        for b, e in nbrs.items():
            if a < b:
                for t in e["shared_themes"]:
                    theme_weight[t] += e["weight"]
    top_theme = None
    if theme_poems:
        name = max(sorted(theme_poems), key=lambda t: (theme_poems[t], theme_weight[t]))
        top_theme = {"theme": name, "poems": theme_poems[name],
                     "link_weight": theme_weight[name]}
    farthest, best = None, -1
    titles = sorted(graph)
    for i, a in enumerate(titles):
        for b in titles[i + 1:]:
            hops = shortest_path(graph, a, b)["hops"]
            if hops > best:
                best, farthest = hops, {"from": a, "to": b, "hops": hops}
    strongest = None
    for a in titles:
        for b, e in graph[a].items():
            if a < b and (strongest is None or e["weight"] > strongest["weight"]):
                strongest = {"from": a, "to": b, "weight": e["weight"],
                             "shared_themes": e["shared_themes"],
                             "shared_images": e["shared_images"]}
    isolated = [t for t in titles if not graph[t]]
    most_central = max(sorted(cent), key=lambda t: cent[t]["weighted_degree"]) if cent else None
    return {"bridge_poem": {"title": bridge, "betweenness": between.get(bridge, 0)},
            "most_central": most_central, "top_theme": top_theme,
            "farthest_pair": farthest, "strongest_pair": strongest,
            "isolated": isolated}

def analyze(poems, start=None, goal=None):
    graph = build_graph(poems)
    cent = centrality(graph)
    clusters = communities(graph)
    cluster_of = {t: i for i, c in enumerate(clusters) for t in c}
    edges = []
    for a in sorted(graph):
        for b, e in sorted(graph[a].items()):
            if a < b:
                edges.append({"from": a, "to": b, **e})
    edges.sort(key=lambda e: (-e["weight"], e["from"], e["to"]))
    nodes = []
    for p in poems:
        t = p["title"]
        nodes.append({"title": t, "author": p.get("author", ""),
                      "themes": _norm(p.get("themes")), "images": _norm(p.get("images")),
                      "verse": p.get("verse", ""), "cluster": cluster_of[t],
                      **cent[t], "neighbors": strongest_neighbors(graph, t)})
    nodes.sort(key=lambda n: (-n["weighted_degree"], n["title"]))
    result = {"agent": "ara1338", "date": DATE, "count": len(poems),
              "edge_count": len(edges), "edges": edges, "nodes": nodes,
              "clusters": clusters, "curiosities": curiosities(poems, graph)}
    if start and goal:
        result["path"] = shortest_path(graph, start, goal)
    return result

def demo_poems():
    """Fixed fictional anthology (offline demo, reference date 2026-12-17)."""
    return [
        {"title": "Tide of Paper", "author": "L. Maré", "themes": ["sea", "memory"],
         "images": ["moon", "boat"], "verse": "the tide folds letters no one sent"},
        {"title": "Moon over the Harbor", "author": "R. Farol", "themes": ["sea", "night"],
         "images": ["moon", "lighthouse"], "verse": "a lamp rehearses the moon"},
        {"title": "The Memory Garden", "author": "I. Semente", "themes": ["memory", "garden"],
         "images": ["rain", "seed"], "verse": "we bury names and they sprout"},
        {"title": "Rain on Zinc", "author": "T. Telhado", "themes": ["rain", "city"],
         "images": ["window", "street"], "verse": "the roof drums the city awake"},
        {"title": "Garden after Rain", "author": "I. Semente", "themes": ["garden", "rain"],
         "images": ["seed", "window"], "verse": "every seed keeps a small weather"},
        {"title": "City of Embers", "author": "V. Brasa", "themes": ["city", "fire"],
         "images": ["street", "ash"], "verse": "the avenue glows after midnight"},
        {"title": "Ash and Stars", "author": "V. Brasa", "themes": ["fire", "night"],
         "images": ["ash", "stars"], "verse": "what burned now points north"},
        {"title": "Silent River", "author": "L. Maré", "themes": ["river", "silence"],
         "images": ["boat", "stars"], "verse": "the river keeps its counsel"},
    ]

def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def chart_svg(poems):
    """Deterministic verse-graph chart: poems on a circle, mint links."""
    s = analyze(poems)
    nodes = sorted(s["nodes"], key=lambda n: n["title"])
    cx, cy, radius = 440, 250, 175
    pos = {}
    for i, n in enumerate(nodes):
        ang = -math.pi / 2 + 2 * math.pi * i / max(len(nodes), 1)
        pos[n["title"]] = (cx + radius * math.cos(ang), cy + radius * math.sin(ang))
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 500" role="img" aria-label="Poetry verse graph">',
           '<rect width="880" height="500" fill="#04150f"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#e6fff4">ARA 1338 — Verse graph (shared themes &amp; images)</text>']
    for e in s["edges"]:
        x1, y1 = pos[e["from"]]; x2, y2 = pos[e["to"]]
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                   f'stroke="#34d399" stroke-width="{1 + e["weight"]}" opacity="0.55"/>')
    for n in nodes:
        x, y = pos[n["title"]]
        r = 12 + n["weighted_degree"]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#6ee7b7" stroke="#ffffff" stroke-width="2"/>')
        anchor = "start" if x >= cx else "end"
        dx = r + 8 if x >= cx else -r - 8
        out.append(f'<text x="{x + dx:.1f}" y="{y + 4:.1f}" text-anchor="{anchor}" '
                   f'font-family="monospace" font-size="14" fill="#d1fae5">{_esc(n["title"])}</text>')
    bridge = s["curiosities"]["bridge_poem"]["title"]
    out.append(f'<text x="40" y="472" font-family="monospace" font-size="15" fill="#a7f3d0">'
               f'{s["count"]} poems · {s["edge_count"]} links · bridge poem: {_esc(bridge)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
