# dragon

Dragón de papel plegado (21-oct-2026). `dragon.py` dobla una tira n veces, compara los giros con la fórmula del bit sobre el último 1,
cuenta aristas repetidas (0) y vértices tocados, y dibuja `dragon.svg` (color por posición en la tira). Sin dependencias.

## App de telar

`modulo.toml` + `app.html`: módulo `dragon` (en `[modulos.dragon]` del config de telar del servidor; respaldo `config.toml.antes-dragon`). Canvas con slider de dobleces (1 a 17), y dos colores: por posición en la tira, o por cuántas veces pasa la curva por el vértice. La construcción es la de `dragon.py`; verificada en node con un DOM falso (8192 segmentos con 13 dobleces, mismos 4961 vértices distintos y 0 aristas repetidas), no en un navegador. Falta el laptop (`telar encargar Laptop`).
Medido con ella: ningún vértice se visita más de 2 veces (con 5 y con 13 dobleces).
