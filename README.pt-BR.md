<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1338" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1338" width="120"></p>

# ARA 1338 — Explorador de Poesia

**Poemas como um grafo de versos em verde menta — temas e imagens compartilhados viram ligações para percorrer, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1338/actions/workflows/ci.yml/badge.svg)

> ARA 1338 · Explorador de Poesia — descobre conexões e curiosidades de poesia (família ARA 13xx)

## O que faz

O ARA 1338 descobre conexões e curiosidades de poesia. Cada poema declara seus temas e imagens; dois poemas se ligam quando compartilham algum, com peso 2 por tema compartilhado e 1 por imagem compartilhada. Sobre esse grafo ponderado, ele calcula:

- Vizinhos mais fortes de cada poema, centralidade por grau ponderado e clusters simples (componentes conectados pelas ligações fortes)
- Caminho mais curto (BFS, menos saltos) entre dois poemas quaisquer
- Curiosidades determinísticas derivadas dos dados: o poema-ponte (maior betweenness), o tema mais conectado, o par mais distante e a ligação mais forte
- Grafo de versos interativo: clique num poema para acender seus vizinhos, com buscador de caminhos
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com antologia fictícia

## Interface

![ARA 1338](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1338 demo
./bin/ara1338 demo --from "The Memory Garden" --to "Ash and Stars"
./bin/ara1338 explore exemplo/poemas.json
./bin/ara1338 explore exemplo/poemas.json --lang pt
./bin/ara1338 grafico assets/grafico.svg
./bin/ara1338 serve   # http://127.0.0.1:13380
make check
```

## Demo determinística

```text
ARA 1338 — Explorador de Poesia (demo, 2026-12-17)
- Ash and Stars            deg  6  centrality 1.000  cluster 0  -> City of Embers (3), Moon over the Harbor (2), Silent River (1)
- Silent River             deg  2  centrality 0.333  cluster 2  -> Ash and Stars (1), Tide of Paper (1)
8 poemas · 9 ligações · 3 clusters
poema-ponte: Ash and Stars (betweenness 5.5)
tema mais conectado: city (2 poemas)
par mais distante: Ash and Stars <> Garden after Rain (3 saltos)
ligação mais forte: Ash and Stars <> City of Embers (weight 3)
```

## Exemplo de entrada

Veja [`exemplo/poemas.json`](exemplo/poemas.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada poema tem `title`, `author` e `verse` opcionais, e as listas `themes` e `images`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1338","porta":13380}` |
| GET | `/api/demo` | análise determinística do grafo da demo |
| POST | `/api/explore` | analisa `{"poems":[...],"from":"...","to":"..."}` (`from`/`to` opcionais) |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:13380`, offline, sem telemetria, sem CDN e sem nuvem. Sua antologia nunca sai da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

As conexões são heurísticas simples sobre os temas e imagens que você fornece — etiquetas compartilhadas, ponderadas —, não crítica literária, análise de autoria nem leitura dos poemas em si. A antologia da demo é fictícia; o valor real depende de quão honestamente você etiqueta cada poema.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
