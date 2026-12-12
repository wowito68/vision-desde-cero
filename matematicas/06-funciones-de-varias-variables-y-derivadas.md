---
title: "06 · Funciones de varias variables, límites y derivadas"
layout: default
nav_order: 6
permalink: /matematicas/funciones-de-varias-variables-y-derivadas/
parent: "01 · Matemáticas"
---
# 06 · Funciones de varias variables, límites y derivadas

**Duración sugerida:** 90–110 minutos.

**Requisitos previos:** clases 01, 02 y 04; funciones, coordenadas y matrices.

**Herramientas:** papel y calculadora; Python opcional.

## Qué aprenderás

- Leer una imagen en escala de grises como una función de dos variables.
- Entender un límite de forma intuitiva, acercando una variable a un valor.
- Calcular la derivada de funciones sencillas e interpretarla como tasa de cambio.
- Calcular derivadas parciales, cambiando una variable mientras las demás quedan fijas.
- Aproximar derivadas en una imagen con diferencias finitas y usarlas para encontrar bordes.

## 1. Una imagen como función de dos variables

En la clase 01, f(x) recibía **una** entrada. Muchas cantidades dependen de más de una. Una imagen en escala de grises asigna una intensidad a cada posición:

$$
I(\text{fila}, \text{columna}) = \text{intensidad en esa posición}
$$

I es una **función de dos variables**. Su dominio son las posiciones válidas de la clase 02 y su rango, las intensidades que realmente aparecen. Lo mismo vale para la temperatura de una placa, T(x, y), o para el error de un modelo que depende de muchos parámetros.

Una función de dos variables puede visualizarse como un **relieve**: el plano es el suelo y la intensidad es la altura. Las zonas claras son montañas y las oscuras, valles. Un borde, como el contorno de un objeto, es un acantilado: un lugar donde la altura cambia bruscamente.

## 2. Tasa de cambio media

Volvamos a una sola variable con f(x) = x². ¿Cuánto cambia f cuando x pasa de 2 a 3?

$$
\frac{f(3) - f(2)}{3 - 2} = \frac{9 - 4}{1} = 5
$$

Es la **tasa de cambio media** en ese intervalo: la pendiente de la recta que une los puntos (2, 4) y (3, 9). Si el intervalo tiene ancho h, la expresión general es:

$$
\frac{f(2 + h) - f(2)}{h}
$$

## 3. Límite: ¿a qué valor se acerca?

Calculemos esa expresión con intervalos cada vez más pequeños:

<table header-row="true">
<tr>
<td>h</td>
<td>(f(2 + h) − f(2)) / h</td>
</tr>
<tr>
<td>1</td>
<td>5</td>
</tr>
<tr>
<td>0.1</td>
<td>4.1</td>
</tr>
<tr>
<td>0.01</td>
<td>4.01</td>
</tr>
<tr>
<td>0.001</td>
<td>4.001</td>
</tr>
</table>

Los valores se acercan a 4. Decimos que el **límite** de la expresión, cuando h tiende a 0, es 4. Podemos confirmarlo con álgebra:

$$
\frac{f(2 + h) - f(2)}{h} = \frac{(2 + h)^2 - 4}{h} = \frac{4h + h^2}{h} = 4 + h
$$

Cuando h se acerca a 0, 4 + h se acerca a 4. Observa que **no** sustituimos h = 0 en la expresión original: dividir entre cero no está definido. El límite describe hacia dónde va la expresión, no su valor en ese punto.

## 4. La derivada

La **derivada** de f en un punto es ese límite: la tasa de cambio **instantánea**. Se escribe f′(x) o df/dx. Geométricamente es la pendiente de la recta tangente a la gráfica.

No hace falta calcular un límite cada vez. Unas pocas reglas cubren la mayoría de los casos de este curso:

<table header-row="true">
<tr>
<td>Función</td>
<td>Derivada</td>
<td>Ejemplo</td>
</tr>
<tr>
<td>Constante c</td>
<td>0</td>
<td>(7)′ = 0</td>
</tr>
<tr>
<td>xⁿ</td>
<td>n·xⁿ⁻¹</td>
<td>(x³)′ = 3x²</td>
</tr>
<tr>
<td>c · g(x)</td>
<td>c · g′(x)</td>
<td>(5x²)′ = 10x</td>
</tr>
<tr>
<td>g(x) + h(x)</td>
<td>g′(x) + h′(x)</td>
<td>(x² + 3x)′ = 2x + 3</td>
</tr>
</table>

Con la regla de la potencia, (x²)′ = 2x, y en x = 2 da 4, como encontramos con la tabla.

**Interpretación del signo:** si f′(x) > 0, la función crece al aumentar x; si f′(x) < 0, decrece; si f′(x) = 0, está momentáneamente plana, como en la cima de una colina o el fondo de un valle. Esta última idea es la que usaremos para buscar el error mínimo de un modelo.

## 5. Derivadas parciales

Con dos variables podemos preguntar cuánto cambia la función si movemos **solo una** de ellas. Esa es la **derivada parcial**. Para g(x, y) = x² + 3y:

$$
\begin{aligned}
\frac{\partial g}{\partial x} &= 2x && \text{($y$ se trata como constante)} \\
\frac{\partial g}{\partial y} &= 3 && \text{($x$ se trata como constante)}
\end{aligned}
$$

En el punto (1, 4): ∂g/∂x = 2 y ∂g/∂y = 3. Si damos un paso pequeño en dirección x, g sube aproximadamente el doble del paso; si lo damos en dirección y, sube el triple.

## 6. Derivadas en una imagen: diferencias finitas

Una imagen digital no está definida entre píxeles, así que no podemos hacer h tan pequeño como queramos: el paso mínimo es **un píxel**. En lugar del límite usamos una **diferencia finita**:

```text
diferencia hacia adelante:  I[f][c + 1] − I[f][c]
diferencia central:         (I[f][c + 1] − I[f][c − 1]) / 2
```

Ambas aproximan la derivada parcial respecto de la columna. Para la fila [10, 10, 10, 200, 200, 200], las diferencias hacia adelante son:

```text
[0, 0, 190, 0, 0]
```

Donde la imagen es plana la diferencia vale 0. El valor grande, 190, señala el **borde** entre la zona oscura y la clara. La diferencia central reparte ese salto entre dos posiciones: [0, 95, 95, 0].

Hay un costo: las diferencias **amplifican el ruido**. Si un píxel vale 12 en lugar de 10 por un error del sensor, aparece una diferencia de 2 donde no hay borde. Por eso los detectores reales, como el filtro de Sobel, suavizan la imagen mientras derivan. Lo estudiaremos en el módulo de visión clásica.

## 7. Ejemplo con Python puro

```python
def diferencias_horizontales(imagen):
    return [
        [fila[c + 1] - fila[c] for c in range(len(fila) - 1)]
        for fila in imagen
    ]

def diferencias_verticales(imagen):
    return [
        [imagen[f + 1][c] - imagen[f][c] for c in range(len(imagen[0]))]
        for f in range(len(imagen) - 1)
    ]

imagen = [
    [10, 10, 200, 200],
    [10, 10, 200, 200],
    [10, 10, 10, 10],
]

print(diferencias_horizontales(imagen))
# [[0, 190, 0], [0, 190, 0], [0, 0, 0]]
print(diferencias_verticales(imagen))
# [[0, 0, 0, 0], [0, 0, -190, -190]]
```

La primera salida detecta el borde vertical entre las columnas 1 y 2; la segunda, el borde horizontal donde el bloque claro termina. El signo negativo indica que la intensidad **baja** al avanzar. Cada resultado tiene una columna o una fila menos que la imagen, porque cada diferencia necesita dos píxeles. Usamos enteros de Python, que no se desbordan; con arreglos `uint8` de NumPy una diferencia negativa se envolvería, así que habría que convertir antes a un tipo con signo.

## 8. Ejercicios

1. Calcula la tasa de cambio media de f(x) = x² entre x = 1 y x = 4.
2. Usa las reglas para derivar f(x) = 4x³ − 2x + 9.
3. ¿En qué valor de x vale cero la derivada de f(x) = x² − 6x? ¿Es un mínimo o un máximo?
4. Para g(x, y) = 3x² + xy, calcula ∂g/∂x y ∂g/∂y.
5. Calcula las diferencias hacia adelante de la fila [50, 52, 51, 180, 182].
6. En el ejercicio anterior, ¿dónde está el borde? ¿Qué explica las diferencias pequeñas?

## 9. Respuestas razonadas

1. (16 − 1) / (4 − 1) = 15 / 3 = 5.
2. f′(x) = 12x² − 2. La constante 9 desaparece porque no cambia.
3. f′(x) = 2x − 6 = 0 en x = 3. Es un mínimo: para x < 3 la derivada es negativa y para x > 3 es positiva, así que la función baja y luego sube.
4. ∂g/∂x = 6x + y; ∂g/∂y = x.
5. [2, −1, 129, 2].
6. Entre la tercera y la cuarta posición, donde la diferencia vale 129. Los valores 2 y −1 corresponden a variaciones pequeñas, posiblemente ruido o textura, no a un borde.

## 10. Conexión con visión por computadora

Los bordes, las esquinas y muchas texturas se definen a partir de cómo cambia la intensidad, es decir, de derivadas. Y el entrenamiento de una red neuronal consiste en ajustar parámetros siguiendo derivadas del error. En la próxima clase juntaremos todas las derivadas parciales en un solo vector, el **gradiente**, y veremos cómo la regla de la cadena permite calcularlas a través de varias funciones encadenadas.

## Recursos para profundizar

**Gratuitos**

- [OpenStax: ](https://openstax.org/books/calculus-volume-1/pages/preface)[*Calculus Volume 1*](https://openstax.org/books/calculus-volume-1/pages/preface) — capítulos 2 y 3 sobre límites y derivadas, con ejercicios resueltos (inglés).
- [OpenStax: ](https://openstax.org/books/calculus-volume-3/pages/preface)[*Calculus Volume 3*](https://openstax.org/books/calculus-volume-3/pages/preface) — capítulo 4 sobre funciones de varias variables y derivadas parciales (inglés).
- [3Blue1Brown: ](https://www.3blue1brown.com/topics/calculus)[*Essence of Calculus*](https://www.3blue1brown.com/topics/calculus) — videos visuales sobre la idea de derivada; tienen subtítulos en español.

**Libro comercial opcional**

- [Gonzalez y Woods, ](https://www.pearson.com/en-us/subject-catalog/p/Gonzalez-Digital-Image-Processing-4th-Edition/P200000003224/9780133356724)[*Digital Image Processing*](https://www.pearson.com/en-us/subject-catalog/p/Gonzalez-Digital-Image-Processing-4th-Edition/P200000003224/9780133356724)[, 4.ª ed.](https://www.pearson.com/en-us/subject-catalog/p/Gonzalez-Digital-Image-Processing-4th-Edition/P200000003224/9780133356724) — el capítulo de filtrado espacial explica derivadas discretas y detección de bordes.
