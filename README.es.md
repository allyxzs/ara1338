<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1338" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1338" width="120"></p>

# ARA 1338 — Explorador de Poesía

**Poemas como un grafo de versos en verde menta — los temas e imágenes compartidos se vuelven enlaces para recorrer, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1338/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1338 descubre conexiones y curiosidades de poesía. Cada poema declara sus temas e imágenes; dos poemas se enlazan cuando comparten alguno, con peso 2 por tema compartido y 1 por imagen compartida. Sobre ese grafo ponderado calcula:

- Vecinos más fuertes de cada poema, centralidad por grado ponderado y clústeres simples (componentes conectados por los enlaces fuertes)
- Camino más corto (BFS, menos saltos) entre dos poemas cualesquiera
- Curiosidades deterministas derivadas de los datos: el poema puente (mayor betweenness), el tema más conectado, el par más distante y el enlace más fuerte
- Grafo de versos interactivo: haz clic en un poema para encender sus vecinos, con buscador de caminos
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con antología ficticia

## Interfaz

![ARA 1338](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1338 demo
./bin/ara1338 demo --from "The Memory Garden" --to "Ash and Stars"
./bin/ara1338 explore exemplo/poemas.json
./bin/ara1338 explore exemplo/poemas.json --lang es
./bin/ara1338 grafico assets/grafico.svg
./bin/ara1338 serve   # http://127.0.0.1:13380
make check
```

## Demo determinista

```text
ARA 1338 — Explorador de Poesía (demo, 2026-12-17)
- Ash and Stars            deg  6  centrality 1.000  cluster 0  -> City of Embers (3), Moon over the Harbor (2), Silent River (1)
- Silent River             deg  2  centrality 0.333  cluster 2  -> Ash and Stars (1), Tide of Paper (1)
8 poemas · 9 enlaces · 3 clústeres
poema puente: Ash and Stars (betweenness 5.5)
tema más conectado: city (2 poemas)
par más distante: Ash and Stars <> Garden after Rain (3 saltos)
enlace más fuerte: Ash and Stars <> City of Embers (weight 3)
```

## Ejemplo de entrada

Mira [`exemplo/poemas.json`](exemplo/poemas.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada poema tiene `title`, `author` y `verse` opcionales, y las listas `themes` e `images`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1338","porta":13380}` |
| GET | `/api/demo` | análisis determinista del grafo de la demo |
| POST | `/api/explore` | analiza `{"poems":[...],"from":"...","to":"..."}` (`from`/`to` opcionales) |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:13380`, sin conexión, sin telemetría, sin CDN y sin nube. Tu antología nunca sale de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las conexiones son heurísticas simples sobre los temas e imágenes que aportas — etiquetas compartidas, ponderadas —, no crítica literaria, análisis de autoría ni lectura de los poemas en sí. La antología de la demo es ficticia; el valor real depende de lo honestamente que etiquetes cada poema.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
