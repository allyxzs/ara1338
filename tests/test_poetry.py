import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from poetry_explorer.core import (analyze, build_graph, centrality, chart_svg,
                                  communities, curiosities, demo_poems,
                                  shortest_path, strongest_neighbors)
from poetry_explorer.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestPoetry(unittest.TestCase):
    def test_demo_graph(self):
        s = analyze(demo_poems())
        self.assertEqual(s["count"], 8)
        self.assertEqual(s["edge_count"], 9)
        self.assertEqual(len(s["clusters"]), 3)
        g = build_graph(demo_poems())
        # 1 shared theme (sea) + 1 shared image (moon) = 2 + 1
        self.assertEqual(g["Tide of Paper"]["Moon over the Harbor"]["weight"], 3)
        self.assertEqual(g["Tide of Paper"]["Moon over the Harbor"]["shared_themes"], ["sea"])
        self.assertEqual(g["Silent River"]["Tide of Paper"]["shared_images"], ["boat"])

    def test_neighbors_and_centrality(self):
        g = build_graph(demo_poems())
        top = strongest_neighbors(g, "Tide of Paper")
        self.assertEqual(top[0]["title"], "Moon over the Harbor")
        self.assertEqual(top[0]["weight"], 3)
        cent = centrality(g)
        self.assertEqual(cent["Ash and Stars"]["weighted_degree"], 6)
        self.assertEqual(cent["Ash and Stars"]["centrality"], 1.0)
        self.assertEqual(cent["Silent River"]["degree"], 2)
        with self.assertRaises(ValueError):
            strongest_neighbors(g, "Nope")

    def test_shortest_path_bfs(self):
        g = build_graph(demo_poems())
        p = shortest_path(g, "The Memory Garden", "Ash and Stars")
        self.assertEqual(p["path"], ["The Memory Garden", "Tide of Paper",
                                     "Moon over the Harbor", "Ash and Stars"])
        self.assertEqual(p["hops"], 3)
        self.assertEqual(shortest_path(g, "Tide of Paper", "Tide of Paper")["hops"], 0)
        lonely = build_graph(demo_poems() + [
            {"title": "Alone", "themes": ["void"], "images": ["stone"]}])
        self.assertEqual(shortest_path(lonely, "Alone", "Tide of Paper")["hops"], -1)
        with self.assertRaises(ValueError):
            shortest_path(g, "Tide of Paper", "Nope")

    def test_communities_and_curiosities(self):
        poems = demo_poems(); g = build_graph(poems)
        clusters = communities(g)
        self.assertIn(["Moon over the Harbor", "Tide of Paper"], clusters)
        self.assertIn(["Silent River"], clusters)
        c = curiosities(poems, g)
        self.assertEqual(c["bridge_poem"]["title"], "Ash and Stars")
        self.assertEqual(c["top_theme"]["poems"], 2)
        self.assertEqual(c["farthest_pair"]["hops"], 3)
        self.assertEqual(c["strongest_pair"]["weight"], 3)
        self.assertEqual(c["isolated"], [])

    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        with self.assertRaises(ValueError):
            analyze([{"title": "X", "themes": [], "images": []}])
        with self.assertRaises(ValueError):
            analyze([{"title": "X", "themes": ["a"]}, {"title": "X", "themes": ["b"]}])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_poems()), chart_svg(demo_poems()))
        self.assertIn("Silent River", chart_svg(demo_poems()))
        self.assertIn("#34d399", chart_svg(demo_poems()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1338-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang, nxt in [("en", "pt"), ("pt", "es"), ("es", None)]:
            start = PAGE.index(lang + ":{") + len(lang) + 2
            end = PAGE.index("\n" + nxt + ":{") if nxt else PAGE.index("}};", start)
            blocks[lang] = set(re.findall(r'(?<![A-Za-z])([a-z]+):"', PAGE[start:end]))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 25)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "13380"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/poemas.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["poems"], "Moon over the Harbor", "Rain on Zinc")
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["path"]["hops"], 4)

if __name__ == "__main__":
    unittest.main()
