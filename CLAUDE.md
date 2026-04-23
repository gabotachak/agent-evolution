# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Máquina de Estados — Especificación

### Código máquina
`011100111001011110110101`

### Codificación
Cada tríada de 3 bits: `[bb][o]`
- `bb` = estado destino: `00`=A, `01`=B, `10`=C, `11`=D
- `o` = bit que se escribe en consola (0 o 1)

### Orden de tríadas
- Tríadas 1,2 → Estado A (tríada 1: transición entrada=0, tríada 2: transición entrada=1)
- Tríadas 3,4 → Estado B
- Tríadas 5,6 → Estado C
- Tríadas 7,8 → Estado D

### Tabla de transiciones
| Estado origen | Entrada | Estado destino | Output |
|---------------|---------|----------------|--------|
| A             | 0       | B              | 1      |
| A             | 1       | C              | 0      |
| B             | 0       | D              | 1      |
| B             | 1       | A              | 1      |
| C             | 0       | B              | 1      |
| C             | 1       | D              | 0      |
| D             | 0       | D              | 0      |
| D             | 1       | C              | 1      |

### Reglas del diagrama
- 4 nodos: A, B, C, D
- Estado inicial: A
- Máx 2 transiciones salientes por nodo (0 y 1)
- Etiqueta de cada arista: `(input, output)`

## Reproducción de Globitos

`globito_a.reproduce(globito_b)` → `(hijo1, hijo2)`

### Proceso
1. **Crossover**: `crossover = random.randint(0, n)` donde `n = len(machine_code)`
   - `hijo1.code = A[:crossover] + B[crossover:]`
   - `hijo2.code = B[:crossover] + A[crossover:]`
2. **Mutación**: cada hijo recibe su propio `random.randint(0, n-1)` independiente
   - El bit en esa posición se invierte (`0→1`, `1→0`)
3. Ambos hijos tienen la misma longitud que los padres

### Invariantes
- `self.machine_code` almacena el código genético sanitizado (solo `0` y `1`, espacios removidos)
- Sanitización ocurre en `__init__` vía `_sanitize()`
- Reproducción siempre produce exactamente 2 hijos
