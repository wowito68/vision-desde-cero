---
title: "05 · Álgebra lineal: productos, transformaciones y cambios de base"
layout: default
nav_order: 5
permalink: /matematicas/algebra-lineal-y-transformaciones/
parent: "01 · Matemáticas"
---
# 05 · Álgebra lineal: productos, transformaciones y cambios de base

**Duración sugerida:** 90–110 minutos.

**Requisitos previos:** clases 03 y 04; vectores, matrices y operaciones por elemento.

**Herramientas:** papel; Python opcional.

## Qué aprenderás

- Calcular el producto punto de dos vectores e interpretarlo como una suma ponderada.
- Multiplicar una matriz por un vector y leer cada salida como un producto punto.
- Multiplicar matrices, comprobar sus dimensiones y entender por qué AB no siempre es igual a BA.
- Usar matrices para escalar y rotar coordenadas de píxeles.
- Expresar un vector en otra base y reconocer cuándo una conversión de color es solo un cambio de coordenadas.

## 1. El producto punto: una suma ponderada

En la clase 03 sumamos vectores componente a componente. El **producto punto** hace algo distinto: multiplica las componentes que ocupan la misma posición y suma los resultados. Para a = (a₁, a₂, a₃) y b = (b₁, b₂, b₃):

$$
a \cdot b = a_1 b_1 + a_2 b_2 + a_3 b_3
$$

El resultado es **un número**, no un vector. Solo está definido cuando ambos vectores tienen la misma cantidad de componentes.

Un uso inmediato: convertir un color RGB a una intensidad de gris. Una convención clásica, la del estándar ITU-R BT.601, pondera más el verde porque el ojo humano es más sensible a él:

$$
\begin{aligned}
\text{pesos} &= (0.299,\ 0.587,\ 0.114) \\
\text{color} &= (200,\ 100,\ 50) \\[4pt]
\text{pesos} \cdot \text{color} &= 0.299 \cdot 200 + 0.587 \cdot 100 + 0.114 \cdot 50 \\
&= 59.8 + 58.7 + 5.7 \\
&= 124.2
\end{aligned}
$$

Los pesos suman 1, así que un color gris puro como (90, 90, 90) conserva su intensidad: 90. Otras bibliotecas usan pesos distintos o aplican primero una corrección gamma; por eso dos programas pueden dar grises ligeramente diferentes para la misma imagen.

### Compruébalo a mano

Calcula (1, 2, 3) · (4, 0, −1). Debe darte 4 + 0 − 3 = 1.

## 2. Matriz por vector: varios productos punto a la vez

Si apilamos varios vectores de pesos como filas de una matriz, multiplicar esa matriz por un vector calcula **un producto punto por fila**. Para una matriz M de 2 × 2 y un vector v de 2 componentes:

$$
M = \begin{bmatrix} m_{11} & m_{12} \\ m_{21} & m_{22} \end{bmatrix}
\qquad
v = \begin{bmatrix} x \\ y \end{bmatrix}
\qquad
M v = \begin{bmatrix} m_{11} x + m_{12} y \\ m_{21} x + m_{22} y \end{bmatrix}
$$

Regla de dimensiones: una matriz de m × n solo puede multiplicar a un vector de n componentes, y el resultado tiene m componentes. Las columnas de la matriz deben coincidir con el largo del vector.

## 3. Matrices como transformaciones de coordenadas

En la clase 02 ubicamos píxeles con coordenadas. Una matriz puede **mover** esas coordenadas. Trabajaremos con el plano matemático habitual: x crece a la derecha y y crece hacia arriba.

**Escalar al doble:**

$$
S = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}
\qquad
S \cdot (3, 1) = (2 \cdot 3 + 0 \cdot 1,\ 0 \cdot 3 + 2 \cdot 1) = (6, 2)
$$

**Rotar 90° en sentido antihorario:**

$$
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
\qquad
R \cdot (3, 1) = (0 \cdot 3 - 1 \cdot 1,\ 1 \cdot 3 + 0 \cdot 1) = (-1, 3)
$$

Una forma útil de leer cualquier matriz de 2 × 2: su **primera columna** dice adónde va el vector (1, 0) y su **segunda columna** dice adónde va (0, 1). En R, (1, 0) va a (0, 1) y (0, 1) va a (−1, 0): eso es exactamente un giro de 90°.

**Cuidado con los ejes de una imagen.** En una matriz de píxeles la fila crece **hacia abajo**. Si aplicas R a coordenadas (columna, fila) sin cambiar la convención, el giro se verá en sentido horario en pantalla. La matriz no está mal; cambió el significado de los ejes. Declara siempre qué convención usas.

Las matrices de 2 × 2 no pueden expresar una **traslación** (mover todos los puntos 5 unidades a la derecha), porque siempre dejan fijo el origen. Más adelante usaremos coordenadas homogéneas, con matrices de 3 × 3, para incluir traslaciones; es la base de las transformaciones afines y de las homografías.

## 4. Producto de matrices: componer transformaciones

Si primero escalamos con S y después rotamos con R, aplicamos R(S v). Ese resultado es igual a (RS) v, donde RS es el **producto matricial**. Cada entrada de RS es el producto punto de una fila de R con una columna de S.

Regla de dimensiones: (m × n) por (n × p) da (m × p). Las dimensiones **internas** deben coincidir. Por eso, en la clase 04, una matriz 2 × 3 y otra 3 × 2 no podían sumarse por elemento, pero sí pueden multiplicarse: el resultado es 2 × 2.

El orden importa. Con estas dos matrices:

$$
A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}
\qquad
B = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}
\qquad
AB = \begin{bmatrix} 7 & 2 \\ 3 & 1 \end{bmatrix}
\qquad
BA = \begin{bmatrix} 1 & 2 \\ 3 & 7 \end{bmatrix}
$$

AB y BA son distintas. Algunas parejas sí conmutan, como S y R arriba: escalar uniformemente y rotar dan lo mismo en cualquier orden. Pero no lo supongas sin comprobarlo.

En NumPy, `A * B` es el producto **por elemento** de la clase 04; el producto matricial se escribe `A @ B`. Confundirlos es uno de los errores más comunes al empezar.

## 5. Cambio de base: otras coordenadas para el mismo vector

Cuando escribimos v = (3, 1) suponemos la base estándar: v = 3·(1, 0) + 1·(0, 1). Pero podríamos describir el mismo vector con otros dos vectores de referencia, por ejemplo b₁ = (1, 1) y b₂ = (1, −1). Buscamos números c₁ y c₂ tales que:

$$
c_1 \cdot (1, 1) + c_2 \cdot (1, -1) = (3, 1)
\quad\Longrightarrow\quad
\begin{cases} c_1 + c_2 = 3 \\ c_1 - c_2 = 1 \end{cases}
$$

Sumando las ecuaciones, 2c₁ = 4, así que c₁ = 2 y c₂ = 1. En la base {b₁, b₂} el **mismo** vector tiene coordenadas (2, 1). El vector no cambió; cambió el sistema de referencia con el que lo describimos.

Si colocamos b₁ y b₂ como columnas de una matriz B, la relación es v = B c. Para que el cambio de base funcione, los vectores de la base deben ser **linealmente independientes**: ninguno puede obtenerse escalando o combinando a los demás. (1, 2) y (2, 4) no sirven como base del plano, porque el segundo es el doble del primero.

**En visión por computadora** este patrón aparece en todas partes. Pasar de RGB a una representación de luminancia y diferencias de color (como YCbCr, que usa JPEG) es, salvo una constante sumada, una matriz de 3 × 3 aplicada a cada píxel. Cambiar la base no añade información: la reorganiza para que algo importante, como el brillo, quede en una sola coordenada.

## 6. Ejemplo con Python puro

```python
def punto(a, b):
    if len(a) != len(b):
        raise ValueError("los vectores deben tener el mismo largo")
    return sum(x * y for x, y in zip(a, b))

def matriz_por_vector(M, v):
    return [punto(fila, v) for fila in M]

def producto_matricial(A, B):
    columnas = list(zip(*B))
    return [[punto(fila, col) for col in columnas] for fila in A]

pesos = (0.299, 0.587, 0.114)
print(round(punto(pesos, (200, 100, 50)), 1))  # 124.2

R = [[0, -1], [1, 0]]
print(matriz_por_vector(R, [3, 1]))  # [-1, 3]

A = [[1, 2], [0, 1]]
B = [[1, 0], [3, 1]]
print(producto_matricial(A, B))  # [[7, 2], [3, 1]]
print(producto_matricial(B, A))  # [[1, 2], [3, 7]]
```

`zip(*B)` recorre las columnas de B. Usamos `round` al imprimir porque los números decimales en la computadora tienen precisión finita: sin redondear, Python muestra 124.19999999999999. El error es diminuto y esperado. Esta versión supone matrices rectangulares con dimensiones compatibles; `producto_matricial` no lo comprueba.

## 7. Ejercicios

1. Calcula (2, −1, 4) · (3, 5, 1).
2. Convierte a gris el color (0, 255, 0) con los pesos BT.601.
3. ¿Qué tamaño tiene el resultado de multiplicar una matriz de 3 × 4 por otra de 4 × 2? ¿Y de 4 × 2 por 3 × 4?
4. Aplica S = \[\[3, 0\], \[0, 1\]\] al punto (2, 5). ¿Qué hace S geométricamente?
5. Usa la idea de las columnas para escribir la matriz que refleja un punto respecto del eje x, es decir, que envía (x, y) a (x, −y).
6. Expresa v = (5, 1) en la base b₁ = (1, 1), b₂ = (1, −1).
7. ¿Por qué ninguna matriz de 2 × 2 puede trasladar todos los puntos una unidad a la derecha?

## 8. Respuestas razonadas

1. 6 − 5 + 4 = 5.
2. 0.587 · 255 = 149.685, que redondeado a entero da 150. El verde puro se ve bastante claro.
3. 3 × 2. El segundo producto no está definido: las dimensiones internas, 2 y 3, no coinciden.
4. (6, 5). Estira horizontalmente al triple y deja igual la coordenada vertical.
5. (1, 0) debe quedarse en (1, 0) y (0, 1) debe ir a (0, −1). Esas son las columnas: \[\[1, 0\], \[0, −1\]\].
6. c₁ + c₂ = 5 y c₁ − c₂ = 1, así que c₁ = 3 y c₂ = 2.
7. Cualquier matriz multiplicada por el vector (0, 0) da (0, 0): el origen nunca se mueve, y una traslación sí lo movería. Hace falta otra herramienta, como las coordenadas homogéneas.

## 9. Conexión con visión por computadora

Convertir a gris, rotar o escalar una imagen, corregir el color y proyectar puntos de una escena 3D a la cámara son operaciones lineales o casi lineales. Lo mismo ocurre dentro de una red neuronal: cada capa densa calcula un producto matriz por vector antes de aplicar una función no lineal. En la próxima clase estudiaremos cómo cambia una función cuando cambian sus entradas, el primer paso hacia el entrenamiento de modelos.

## Recursos para profundizar

**Gratuitos**

- [3Blue1Brown: ](https://www.3blue1brown.com/topics/linear-algebra)[*Essence of Linear Algebra*](https://www.3blue1brown.com/topics/linear-algebra) — videos que muestran matrices como transformaciones del plano; tienen subtítulos en español.
- [MIT OpenCourseWare: 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) — curso completo de Gilbert Strang con clases grabadas y ejercicios resueltos (inglés).
- [NumPy: álgebra lineal](https://numpy.org/doc/stable/reference/routines.linalg.html) — referencia oficial de `@`, `dot` y `solve` (inglés).

**Libros comerciales opcionales**

- [Strang, ](https://math.mit.edu/~gs/linearalgebra/)[*Introduction to Linear Algebra*](https://math.mit.edu/~gs/linearalgebra/) — texto de referencia con un enfoque muy geométrico.
- [Lay, Lay y McDonald, ](https://www.pearson.com/en-us/subject-catalog/p/linear-algebra-and-its-applications/P200000006235)[*Linear Algebra and Its Applications*](https://www.pearson.com/en-us/subject-catalog/p/linear-algebra-and-its-applications/P200000006235)[, 6.ª ed.](https://www.pearson.com/en-us/subject-catalog/p/linear-algebra-and-its-applications/P200000006235) — continuación natural de las clases 03 y 04. Ambos son complementarios.
