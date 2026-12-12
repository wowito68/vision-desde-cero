---
title: "07 · Gradientes y regla de la cadena"
layout: default
nav_order: 7
permalink: /matematicas/gradientes-y-regla-de-la-cadena/
parent: "01 · Matemáticas"
---
# 07 · Gradientes y regla de la cadena

**Duración sugerida:** 100–120 minutos.

**Requisitos previos:** clases 03, 05 y 06; vectores, producto punto, derivadas y derivadas parciales.

**Herramientas:** papel y calculadora; Python opcional.

## Qué aprenderás

- Reunir las derivadas parciales de una función en un vector llamado gradiente.
- Interpretar la dirección y la magnitud del gradiente, también en una imagen.
- Definir una función de pérdida que mide el error de un modelo.
- Aplicar la regla de la cadena para derivar funciones compuestas.
- Ajustar un parámetro con descenso de gradiente y verificar un gradiente numéricamente.

## 1. El gradiente

En la clase 06 calculamos derivadas parciales una por una. El **gradiente** las reúne en un vector. Para una función de dos variables:

$$
\nabla g(x, y) = \left( \frac{\partial g}{\partial x},\ \frac{\partial g}{\partial y} \right)
$$

Para g(x, y) = x² + 3y, el gradiente es (2x, 3). En el punto (1, 4) vale (2, 3).

Dos hechos hacen útil este vector:

- Su **dirección** indica hacia dónde la función crece más rápido, si damos un paso pequeño.
- Su **magnitud** indica qué tan rápido crece en esa dirección.

Si queremos **reducir** el valor de la función, debemos movernos en la dirección contraria, −∇g. Esa idea, repetida muchas veces, entrena casi todas las redes neuronales.

## 2. El gradiente de una imagen

En una imagen, las diferencias horizontales y verticales de la clase 06 forman un gradiente discreto en cada píxel: (gₓ, g_y). Su magnitud se calcula como la longitud de un vector, igual que la distancia de la clase 03:

$$
\lvert \nabla I \rvert = \sqrt{g_x^2 + g_y^2}
$$

Si en un píxel gₓ = 3 y g_y = 4, la magnitud es √(9 + 16) = 5. Una magnitud grande indica un borde intenso. La dirección del gradiente apunta de lo oscuro a lo claro y es **perpendicular** al borde: en un borde vertical, el gradiente es horizontal.

## 3. Un modelo, un error y una pérdida

Supongamos una cámara cuya ganancia desconocemos. El modelo más simple dice que la intensidad medida es la intensidad real multiplicada por un número w:

$$
\text{predicción} = w \cdot x
$$

Tenemos un ejemplo: con intensidad real x = 2 medimos y = 6. Queremos encontrar w. Para medir qué tan mala es una propuesta usamos una **función de pérdida**, aquí el error al cuadrado:

$$
L(w) = (w x - y)^2 = (2w - 6)^2
$$

L nunca es negativa y vale 0 solo cuando la predicción es perfecta. Elevar al cuadrado castiga más los errores grandes y hace que la función sea fácil de derivar. Ya sabemos que la respuesta es w = 3, pero resolverlo con derivadas nos enseñará el método que funciona cuando hay millones de parámetros y no podemos despejar a mano.

## 4. La regla de la cadena

L es una función **compuesta**: primero calculamos el error u = w·x − y y después lo elevamos al cuadrado, L = u². La **regla de la cadena** dice que la derivada de una composición es el producto de las derivadas de cada etapa:

$$
\begin{aligned}
\frac{dL}{dw} &= \frac{dL}{du} \cdot \frac{du}{dw} \\
&= 2u \cdot x \\
&= 2(w x - y) \cdot x
\end{aligned}
$$

Con x = 2 y y = 6, dL/dw = 2(2w − 6) · 2 = 8w − 24. La derivada vale cero en w = 3, la respuesta esperada.

La intuición: si w cambia un poco, u cambia x veces ese poco; y si u cambia un poco, L cambia 2u veces ese cambio. Los efectos se **multiplican** a lo largo de la cadena. Una red neuronal es una cadena muy larga de funciones, y el algoritmo de **retropropagación** (*backpropagation*) es la regla de la cadena aplicada de forma ordenada desde la pérdida hacia atrás.

## 5. Descenso de gradiente

En lugar de despejar, empezamos con una propuesta cualquiera y la corregimos en la dirección que baja la pérdida:

$$
w \leftarrow w - \eta \cdot \frac{dL}{dw}
$$

η (eta) es la **tasa de aprendizaje**: el tamaño del paso. Con w = 0 y η = 0.05:

<table header-row="true">
<tr>
<td>Paso</td>
<td>w</td>
<td>L(w)</td>
<td>dL/dw</td>
</tr>
<tr>
<td>0</td>
<td>0</td>
<td>36</td>
<td>−24</td>
</tr>
<tr>
<td>1</td>
<td>1.2</td>
<td>12.96</td>
<td>−14.4</td>
</tr>
<tr>
<td>2</td>
<td>1.92</td>
<td>4.6656</td>
<td>−8.64</td>
</tr>
<tr>
<td>3</td>
<td>2.352</td>
<td>1.6796</td>
<td>−5.184</td>
</tr>
</table>

La derivada es negativa, así que w aumenta; los pasos se hacen más cortos a medida que la pendiente se aplana, y w se acerca a 3. En este problema cada paso reduce la distancia a 3 al 60 %: después de 30 pasos, w ya es 3.0000 con cuatro decimales.

La tasa de aprendizaje importa. Con η = 0.3 el paso es demasiado grande: w salta al otro lado del mínimo cada vez más lejos y el proceso diverge. Con η muy pequeña converge, pero lentamente. Elegir η es una de las primeras decisiones prácticas al entrenar.

## 6. Una neurona y su derivada

Una neurona artificial calcula una suma ponderada y la pasa por una función no lineal. Una opción clásica es la **sigmoide**:

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
\qquad
\sigma'(z) = \sigma(z)\,\bigl(1 - \sigma(z)\bigr)
$$

La sigmoide comprime cualquier número a un valor entre 0 y 1. Para una neurona con una entrada, z = w·x + b, la salida es a = σ(z) y la pérdida es L = (a − t)², donde t es el valor deseado. La regla de la cadena tiene ahora tres eslabones:

$$
\begin{aligned}
\frac{dL}{dw} &= \frac{dL}{da} \cdot \frac{da}{dz} \cdot \frac{dz}{dw} \\
&= 2(a - t) \cdot \sigma(z)\bigl(1 - \sigma(z)\bigr) \cdot x
\end{aligned}
$$

Con x = 1, w = 0.5, b = 0 y t = 1: z = 0.5, a ≈ 0.6225 y dL/dw ≈ −0.1774. El signo negativo indica que aumentar w reduce el error, porque acerca la salida a 1.

## 7. Ejemplo con Python puro

```python
import math

x, y = 2, 6

def perdida(w):
    return (w * x - y) ** 2

def derivada(w):
    return 2 * (w * x - y) * x  # regla de la cadena

w, eta = 0.0, 0.05
for paso in range(30):
    w = w - eta * derivada(w)
print(round(w, 4))  # 3.0

# Verificación numérica con diferencia central
h = 1e-5
w0 = 1.0
numerica = (perdida(w0 + h) - perdida(w0 - h)) / (2 * h)
print(derivada(w0), round(numerica, 6))  # -16.0 -16.0

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

xn, wn, b, t = 1.0, 0.5, 0.0, 1.0
a = sigmoide(wn * xn + b)
analitica = 2 * (a - t) * a * (1 - a) * xn
print(round(a, 4), round(analitica, 4))  # 0.6225 -0.1774
```

La **verificación numérica** compara la derivada que calculamos a mano con una aproximación por diferencias finitas, como las de la clase 06. Si no coinciden, hay un error en la derivación. Es una técnica estándar para depurar implementaciones de retropropagación; las bibliotecas modernas calculan gradientes automáticamente, pero la idea sigue siendo útil para comprobarlas.

## 8. Ejercicios

1. Calcula el gradiente de g(x, y) = x² + y² y evalúalo en (3, −1).
2. En un píxel, gₓ = 6 y g_y = 8. ¿Cuál es la magnitud del gradiente?
3. Usa la regla de la cadena para derivar f(x) = (3x + 1)².
4. Con L(w) = (2w − 6)² y η = 0.05, calcula un paso de descenso de gradiente desde w = 5.
5. ¿Qué pasaría en el ejercicio anterior con η = 0.3? Calcula un paso.
6. Calcula σ(0) y σ′(0). ¿Por qué una neurona con z muy grande aprende lentamente con la sigmoide?

## 9. Respuestas razonadas

1. ∇g = (2x, 2y); en (3, −1) vale (6, −2).
2. √(36 + 64) = 10.
3. Con u = 3x + 1: f′(x) = 2u · 3 = 6(3x + 1).
4. dL/dw = 8 · 5 − 24 = 16, así que w = 5 − 0.05 · 16 = 4.2. Se acerca a 3 desde arriba.
5. w = 5 − 0.3 · 16 = 0.2. Saltó al otro lado de 3 y quedó más lejos (a 2.8 en vez de 2): el paso es demasiado grande y el proceso diverge.
6. σ(0) = 0.5 y σ′(0) = 0.25. Cuando z es muy grande, σ(z) está cerca de 1 y σ′(z) cerca de 0, así que el gradiente casi desaparece y los pasos son diminutos. Este problema de **saturación** es una razón por la que las redes modernas prefieren activaciones como ReLU.

## 10. Conexión con visión por computadora

Entrenar una red convolucional consiste en repetir lo que hicimos con w, pero con millones de parámetros: calcular la pérdida en un lote de imágenes, obtener el gradiente con retropropagación y dar un paso. El gradiente de la imagen, por su parte, es la base de detectores de bordes, de descriptores clásicos como HOG y SIFT, y de técnicas que muestran qué píxeles influyeron en la decisión de un modelo. En la próxima clase estudiaremos la incertidumbre: los datos reales tienen ruido, y necesitamos probabilidad y estadística para razonar con él.

## Recursos para profundizar

**Gratuitos**

- [3Blue1Brown: redes neuronales](https://www.3blue1brown.com/topics/neural-networks) — serie visual sobre descenso de gradiente y retropropagación; tiene subtítulos en español.
- [*Dive into Deep Learning*](https://d2l.ai/) — libro abierto con código; sus secciones de preliminares cubren cálculo, diferenciación automática y optimización (inglés; existe traducción parcial).
- [OpenStax: ](https://openstax.org/books/calculus-volume-3/pages/preface)[*Calculus Volume 3*](https://openstax.org/books/calculus-volume-3/pages/preface) — capítulo 4: regla de la cadena para varias variables y gradiente (inglés).

**Libro comercial opcional**

- [Goodfellow, Bengio y Courville, ](https://www.deeplearningbook.org/)[*Deep Learning*](https://www.deeplearningbook.org/) — los capítulos 4 y 6 tratan optimización numérica y retropropagación. El texto completo está disponible gratis en línea; la edición impresa es opcional.
