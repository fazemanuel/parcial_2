# Parcial 2 – Estructuras de datos

Examen práctico sobre **Trees**, **Balanced Trees** y **Heaps**. Los ejercicios se resolvieron en Python y se tomaron de HackerRank:

| # | Ejercicio | Tema | Enlace |
|---|-----------|------|--------|
| 1 | Swap Nodes [Algo] | Trees | https://www.hackerrank.com/challenges/swap-nodes-algo/problem?isFullScreen=true |
| 2 | Jesse and Cookies | Heaps | https://www.hackerrank.com/challenges/jesse-and-cookies/problem?isFullScreen=true |

## Contenido de la entrega

- **Código:** la solución de cada ejercicio está en este repositorio.
- **Informe:** cálculo de la complejidad computacional de los dos ejercicios (`Informe_complejidad.docx`).
- **Videos:** resolución de los ejercicios explicada paso a paso, grabada en Drive:
  https://drive.google.com/drive/folders/13ULmn95zzLid260ADKODBz4mAib_BVOT?usp=drive_link
- **Punto 1 del examen:** las soluciones están en Miro:
  https://miro.com/app/board/uXjVEGN3cOM=/?share_link_id=359014099742

## Cómo ejecutar el código

Cada solución se debe ejecutar en la página de HackerRank de su ejercicio, porque el código usa la plantilla de HackerRank (lee la entrada con `input()` y escribe la salida en la ruta de la variable de entorno `OUTPUT_PATH`).

1. Abrir el enlace del ejercicio:
   - Swap Nodes [Algo]: https://www.hackerrank.com/challenges/swap-nodes-algo/problem?isFullScreen=true
   - Jesse and Cookies: https://www.hackerrank.com/challenges/jesse-and-cookies/problem?isFullScreen=true
2. Elegir el lenguaje **Python 3** en el editor.
3. Borrar el código de ejemplo y pegar la solución de este repositorio.
4. Pulsar **Run Code** para probar con el caso de ejemplo y **Submit Code** para enviar.

### Casos de ejemplo

**Swap Nodes [Algo]**

Entrada:

```
3
2 3
-1 -1
-1 -1
2
1
1
```

Salida esperada:

```
3 1 2
2 1 3
```

**Jesse and Cookies**

Entrada:

```
6 7
1 2 3 9 10 12
```

Salida esperada:

```
2
```

### Ejecución local (opcional)

Si se quiere probar fuera de HackerRank, hay que definir la variable `OUTPUT_PATH` y pasar la entrada por la entrada estándar:

```bash
OUTPUT_PATH=salida.txt python3 <archivo>.py < entrada.txt
cat salida.txt
```

## Complejidad (resumen)

| Ejercicio | Tiempo | Espacio auxiliar |
|-----------|--------|------------------|
| Swap Nodes [Algo] | O(t · n) | O(n) |
| Jesse and Cookies | O(n log n) | O(1) |

El desarrollo paso a paso está en el informe.
