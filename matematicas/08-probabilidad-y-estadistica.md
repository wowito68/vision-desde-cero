---
title: "08 · Probabilidad y estadística"
layout: default
nav_order: 8
permalink: /matematicas/probabilidad-y-estadistica/
parent: "01 · Matemáticas"
---
# 08 · Probabilidad y estadística: datos, ruido e incertidumbre

**Duración sugerida:** 90–110 minutos.

**Requisitos previos:** clases 01 y 04; funciones, sumas y matrices.

**Herramientas:** papel y calculadora; Python opcional.

## Qué aprenderás

- Resumir un conjunto de datos con media, varianza y desviación estándar.
- Construir e interpretar el histograma de una imagen.
- Usar la probabilidad como frecuencia relativa y como medida de incertidumbre.
- Describir el ruido de un sensor con una distribución normal.
- Explicar por qué promediar varias tomas reduce el ruido y en qué proporción.

## 1. Medir lo mismo varias veces

Si fotografías una pared gris cinco veces sin mover la cámara, el mismo píxel no siempre tendrá la misma intensidad. Por ejemplo:

```text
[100, 102, 98, 101, 99]
```

La pared no cambió: el sensor añade **ruido**. La estadística nos ayuda a resumir esas mediciones y la probabilidad nos ayuda a razonar sobre lo que todavía no hemos medido.

## 2. Media, varianza y desviación estándar

La **media** es la suma dividida entre la cantidad de datos:

$$
\text{media} = \frac{100 + 102 + 98 + 101 + 99}{5} = \frac{500}{5} = 100
$$

La media dice dónde está el centro, pero no cuánto se dispersan los datos. Para eso calculamos cuánto se aleja cada dato de la media, elevamos al cuadrado y promediamos. Esa es la **varianza**:

$$
\begin{aligned}
\text{desviaciones} &: \quad 0,\ 2,\ -2,\ 1,\ -1 \\
\text{cuadrados} &: \quad 0,\ 4,\ 4,\ 1,\ 1 \qquad \text{suma} = 10 \\[4pt]
\text{varianza} &= \frac{10}{5} = 2
\end{aligned}
$$

La **desviación estándar** es la raíz cuadrada de la varianza: √2 ≈ 1.41. Tiene las mismas unidades que los datos, así que podemos leerla directamente: estas mediciones suelen alejarse alrededor de 1.4 niveles de intensidad de su centro.

**Dos convenciones.** Si los cinco valores son **todos** los datos que nos interesan, dividimos entre n = 5 (varianza poblacional). Si son una **muestra** para estimar la variabilidad de un proceso más amplio, se divide entre n − 1 = 4, y la varianza muestral es 2.5. La diferencia es importante con pocos datos y casi desaparece con muchos. En Python, `statistics.pvariance` usa n y `statistics.variance` usa n − 1; en NumPy, `np.var` usa n salvo que indiques `ddof=1`.

## 3. El histograma de una imagen

Un **histograma** cuenta cuántas veces aparece cada valor. Para esta imagen de 2 × 4:

```text
[[0,   0, 255, 255],
 [0, 128, 255, 255]]
```

el histograma es: 0 aparece 3 veces, 128 una vez y 255 cuatro veces. Si dividimos cada conteo entre el total de píxeles, 8, obtenemos **frecuencias relativas**: 3/8, 1/8 y 4/8. Suman 1.

El histograma descarta las posiciones: dos imágenes muy distintas pueden tener el mismo histograma. Aun así es útil para detectar imágenes subexpuestas (conteos acumulados cerca de 0), sobreexpuestas (cerca de 255) o con poco contraste (todo concentrado en un rango estrecho).

## 4. Probabilidad

Una **probabilidad** es un número entre 0 y 1 que mide qué tan posible es un evento: 0 significa imposible y 1, seguro. Una forma de interpretarla es como frecuencia relativa a largo plazo: si eliges un píxel al azar de la imagen anterior, la probabilidad de que valga 255 es 4/8 = 0.5.

Tres reglas básicas:

- La probabilidad de que **no** ocurra A es 1 − P(A).
- Si A y B no pueden ocurrir a la vez, P(A o B) = P(A) + P(B).
- Si A y B son **independientes**, P(A y B) = P(A) · P(B).

La independencia es una suposición fuerte. El ruido de dos píxeles vecinos suele estar correlacionado por cómo se procesa la imagen dentro de la cámara, y las fotos de un mismo conjunto de datos pueden compartir iluminación o fondo. Suponer independencia cuando no la hay es una fuente común de conclusiones demasiado optimistas.

## 5. Ruido como variable aleatoria

Modelamos cada medición como el valor real más un error aleatorio:

$$
\text{medición} = \text{valor real} + \text{ruido}
$$

Un modelo muy usado para el ruido es la **distribución normal** o gaussiana, con media 0 y desviación estándar σ. Su gráfica es la conocida campana. Para una normal, aproximadamente:

- el 68 % de los valores cae a menos de 1σ de la media;
- el 95 %, a menos de 2σ;
- el 99.7 %, a menos de 3σ.

Si un sensor tiene ruido normal con σ = 10, una lectura que se aleja 35 niveles del valor esperado es rara: está a 3.5σ. Eso puede indicar un píxel defectuoso o algo real en la escena.

El ruido real no siempre es normal. Con poca luz domina el ruido de disparo, que sigue otra distribución, y la saturación en 255 recorta los valores altos. La normal es un buen primer modelo, no una ley.

## 6. Promediar reduce el ruido

Si tomamos N mediciones **independientes** con la misma desviación estándar σ y las promediamos, la desviación estándar del promedio es:

$$
\sigma_{\text{promedio}} = \frac{\sigma}{\sqrt{N}}
$$

Con 4 tomas el ruido se reduce a la mitad; con 100, a la décima parte. Cada mejora cuesta más: para reducir el ruido a la mitad otra vez, de 4 tomas hay que pasar a 16. Esta idea explica el modo nocturno de muchos teléfonos, que combina varias exposiciones, y también por qué un modelo evaluado en más imágenes da una estimación de exactitud más estable.

## 7. Ejemplo con Python

```python
import random
import statistics

datos = [100, 102, 98, 101, 99]
print(statistics.mean(datos))       # 100
print(statistics.pvariance(datos))  # 2
print(statistics.variance(datos))   # 2.5

random.seed(7)
real, sigma = 120, 10

def tomar():
    return real + random.gauss(0, sigma)

una_toma = [tomar() for _ in range(10_000)]
promedio_de_4 = [statistics.mean(tomar() for _ in range(4)) for _ in range(10_000)]

print(round(statistics.pstdev(una_toma), 1))       # aprox. 10
print(round(statistics.pstdev(promedio_de_4), 1))  # aprox. 5
```

`random.seed(7)` fija la secuencia de números aleatorios para que el experimento sea reproducible. Con otra semilla los resultados cambian ligeramente, pero se mantienen cerca de 10 y de 5. Simulamos 10 000 casos porque con pocos, la desviación estimada también sería ruidosa. Aquí cada ruido es independiente por construcción; con imágenes reales eso debe comprobarse.

## 8. Ejercicios

1. Calcula la media de [4, 8, 6, 2].
2. Calcula la varianza poblacional y la desviación estándar de [4, 8, 6, 2].
3. Una imagen de 10 × 10 tiene 30 píxeles con valor 0. Si eliges un píxel al azar, ¿cuál es la probabilidad de que no valga 0?
4. Un sensor tiene ruido normal con σ = 8. ¿Entre qué valores esperas que caiga cerca del 95 % de las lecturas de un píxel cuyo valor real es 100?
5. Con ese sensor, ¿cuántas tomas independientes debes promediar para obtener σ = 2?
6. Dos imágenes tienen exactamente el mismo histograma. ¿Muestran necesariamente la misma escena? Explica.

## 9. Respuestas razonadas

1. 20 / 4 = 5.
2. Desviaciones: −1, 3, 1, −3; cuadrados: 1, 9, 1, 9; varianza = 20 / 4 = 5; desviación estándar = √5 ≈ 2.24.
3. 70 / 100 = 0.7, que es 1 − 0.3.
4. Entre 84 y 116, es decir, 100 ± 2 · 8.
5. 8 / √N = 2 implica √N = 4, así que N = 16.
6. No. El histograma solo cuenta valores; si reordenas los píxeles de una imagen obtienes otra completamente distinta con el mismo histograma.

## 10. Conexión con visión por computadora

Los datos de entrenamiento se **normalizan** restando la media y dividiendo entre la desviación estándar de cada canal. Un clasificador devuelve probabilidades, no certezas. Y la exactitud que reportamos al evaluar un modelo es una estimación con su propia incertidumbre, que depende de cuántas imágenes usamos y de si son independientes. Con esta clase cerramos las bases matemáticas del módulo 01; el siguiente módulo usará estas herramientas para trabajar con datos y los primeros modelos de machine learning.

## Recursos para profundizar

**Gratuitos**

- [OpenStax: ](https://openstax.org/books/introductory-statistics-2e/pages/preface)[*Introductory Statistics 2e*](https://openstax.org/books/introductory-statistics-2e/pages/preface) — libro abierto con media, varianza, probabilidad y distribución normal (inglés).
- [Seeing Theory](https://seeing-theory.brown.edu/) — visualizaciones interactivas de probabilidad y estadística de la Universidad Brown (inglés; tiene versión en español).
- [Python: módulo statistics](https://docs.python.org/3/library/statistics.html) — documentación oficial de `mean`, `variance` y `pvariance` (inglés).

**Libro comercial opcional**

- [Blitzstein y Hwang, ](https://stat110.hsites.harvard.edu/)[*Introduction to Probability*](https://stat110.hsites.harvard.edu/) — texto del curso Stat 110 de Harvard; el sitio del curso ofrece materiales y clases grabadas gratuitos.
