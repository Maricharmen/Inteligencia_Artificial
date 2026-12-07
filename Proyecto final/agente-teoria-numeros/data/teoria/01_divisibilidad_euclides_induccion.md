# Capítulo 1: Introducción

> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por LibreTexts Español (https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n). Original en inglés: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji). Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores de la traducción automática por el equipo del proyecto.


## 1.01 Operaciones algebraicas con números enteros

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.01%3A_Operaciones_algebraicas_con_n%C3%BAmeros_enteros>

El conjunto $\mathbb{Z}$ de todos los enteros, del que trata este libro, consiste en todos los enteros positivos y negativos así como 0. Así $\mathbb{Z}$ es el conjunto dado por $$\mathbb{Z}=\{...,-4,-3,-2,-1,0,1,2,3,4,...\}.$$ Mientras que el conjunto de todos los enteros *positivos*, denotado por $\mathbb{N}$, se define por $$\mathbb{N}=\{1,2,3,4,...\}.$$

On $\mathbb{Z}$, hay dos operaciones binarias básicas, a saber, **suma** (denotada por $+$) y **multiplicación** (denotada por $\cdot$), que satisfacen algunas propiedades básicas de las que $\mathbb{Z}$ emerge cualquier otra propiedad para.

1. **La propiedad de conmutatividad para suma y multiplicación** $$\begin{aligned} a+b=b+a\\ a\cdot b=b\cdot a\end{aligned}$$

2. **Propiedad de asociatividad para suma y multiplicación** $$\begin{aligned} (a+b)+c&=&a+(b+c)\\ (a\cdot b)\cdot c&=& a\cdot (b\cdot c)\end{aligned}$$

3. **La propiedad de distributividad de la multiplicación sobre la adición** $$\begin{aligned} a\cdot (b+c)&=&a\cdot b+a\cdot c.\end{aligned}$$

En el conjunto $\mathbb{Z}$ hay “elementos de identidad” para las dos operaciones $+$ y $\cdot$, y estos son los elementos $0$ y $1$ respectivamente, que satisfacen las propiedades básicas $$\begin{aligned} a + 0 =0+a=a\\ a\cdot 1 = 1\cdot a=a\end{aligned}$$ para cada una $a\in\mathbb{Z}$. 

El conjunto $\mathbb{Z}$ permite **inversas aditivas** para sus elementos, en el sentido de que para cada uno $a\in\mathbb{Z}$ existe otro entero en $\mathbb{Z}$, denotado por $-a$, tal que $$a+(-a)=0.$$ Mientras que para la multiplicación, solo el entero 1 tiene un **inverso multiplicativo** en el sentido de que 1 es el único entero $a$ tal que existe otro entero, denotado por $a^{-1}$ o por $1/a$, (es decir, 1 mismo en este caso) tal que $$a\cdot a^{-1}=1.$$

A partir de las operaciones de suma y multiplicación se pueden definir otras dos operaciones sobre $\mathbb{Z}$, a saber, **resta** (denotada por $-$) y **división** (denotada por $/$). La resta es una operación binaria $\mathbb{Z}$ encendida, es decir, definida para dos enteros cualesquiera en $\mathbb{Z}$, mientras que la división no es una operación binaria y por lo tanto se define solo para algún par específico de enteros en $\mathbb{Z}$. La resta y la división se definen de la siguiente manera:

1. $a-b$ se define por $a+(-b)$, es decir, $a-b=a+(-b)$ para cada $a,b\in\mathbb{Z}$

2. $a/b$ se define por el entero $c$ if y solo if $a=b\cdot c$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.02 El principio del buen orden y la inducción matemática

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.02%3A_El_principio_de_ordenaci%C3%B3n_de_pozos_y_la_inducci%C3%B3n_matem%C3%A1tica>

En esta sección, presentamos tres herramientas básicas que a menudo se utilizarán para probar las propiedades de los enteros. Comenzamos con una propiedad muy importante de enteros llamada principio de ordenamiento de pozos. Luego declaramos lo que se conoce como el principio del encasillamiento, y luego se procede a presentar un importante método llamado inducción matemática.

> **Definición: El principio de ordenamiento de pozos.** Un elemento mínimo existe en cualquier conjunto no vacío de enteros positivos.

Este principio puede tomarse como un axioma sobre los enteros y será la clave para probar muchos teoremas. Como resultado, vemos que cualquier conjunto de enteros positivos está bien ordenado mientras que el conjunto de todos los enteros no está bien ordenado.

> **Definición: El principio del encasillamiento.** Si $s$ los objetos se colocan en $k$ cajas para $s>k$, entonces al menos una caja contiene más de un objeto.

Supongamos que ninguna de las cajas contiene más de un objeto. Después hay como máximo los $k$ objetos. Esto lleva a una contradicción con el hecho de que hay $s$ objetos para $s>k$.

### El principio de la inducción matemática

Presentamos ahora una valiosa herramienta para probar resultados sobre números enteros. Esta herramienta es el principio de inducción matemática.

**El Primer Principio de Inducción Matemática:** Si un conjunto de enteros positivos tiene la propiedad que, si contiene el entero $k$, entonces también contiene $k+1$, y si este conjunto contiene 1 entonces debe ser el conjunto de todos los enteros positivos. De manera más general, una propiedad relativa a los enteros positivos que es verdadera para $n=1$, y que es verdadera para el entero $n+1$ siempre que sea verdadera para el entero $n$, debe ser verdadera para todos los enteros positivos.

Utilizamos el principio de ordenamiento de pozos para probar el primer principio de inducción matemática

Let $S$ Ser el conjunto de enteros positivos que contiene el entero 1, y el entero $k+1$ cada vez que contiene $k$. Supongamos también que no $S$ es el conjunto de todos los enteros positivos. Como resultado, hay algunos enteros que no están contenidos en $S$ y por lo tanto esos enteros deben tener un elemento mínimo $\alpha$ por el principio de ordenamiento del pozo. Observe que $\alpha \neq 1$ desde $1\in S$. Pero $\alpha-1 \in S$ y así utilizando la propiedad de $S$, $\alpha \in S$. Por lo tanto, $S$ deben contener todos los enteros positivos.

Presentamos ahora algunos ejemplos en los que utilizamos el principio de inducción.

> **Ejemplo\(\PageIndex{1}\).** Usa la inducción matemática para demostrar que $\forall n\in \mathbb{N}$ $$\sum_{j=1}^nj=\frac{n(n+1)}{2}. \nonumber$$
>
> **Solución**
>
> Primero tenga en cuenta que
>
> $$\sum_{j=1}^1j=1=\frac{1\cdot 2}{2} \nonumber$$
>
> y así la afirmación es cierta para $n=1$. Para el paso inductivo restante, supongamos que la fórmula se mantiene para $n$, es decir $\sum_{j=1}^nj=\frac{n(n+1)}{2}$. Demostramos que
>
> $$\sum_{j=1}^{n+1}j=\frac{(n+1)(n+2)}{2}. \nonumber$$
>
> para completar la prueba por inducción. Efectivamente $$\sum_{j=1}^{n+1}j=\sum_{j=1}^nj+(n+1)=\frac{n(n+1)}{2}+(n+1)=\frac{(n+1)(n+2)}{2}, \nonumber$$ y el resultado sigue.

> **Ejemplo\(\PageIndex{2}\).** Utilice la inducción matemática para demostrarlo $n!\leq n^n$ para todos los enteros positivos $n$.
>
> **Solución**
>
> Tenga en cuenta que $1!=1\leq 1^1=1$. Presentamos ahora el paso inductivo. Supongamos que $$n!\leq n^n \nonumber$$ para algunos $n$, eso lo demostramos $(n+1)!\leq (n+1)^{n+1}$. Tenga en cuenta que
>
> $$(n+1)!=(n+1)n!\leq (n+1).n^n<(n+1)(n+1)^{n}=(n+1)^{n+1}. \nonumber$$
>
> Esto completa la prueba.

**El Segundo Principio de Inducción Matemática:** Un conjunto de enteros positivos que tiene la propiedad de que para cada entero $k$, si contiene todos los enteros del 1 al $k$ entonces contiene $k+1$ y si contiene 1 entonces debe ser el conjunto de todos los enteros positivos. De manera más general, una propiedad relativa a los enteros positivos que es verdadera para $n=1$, y que es cierta para todos los enteros hasta $n+1$ cuando sea cierta para todos los enteros hasta $n$, debe ser cierta para todos los enteros positivos.

El segundo principio de inducción también se conoce como **el principio de inducción fuerte**. Además, el primer principio de inducción se conoce como **el principio de inducción débil**.

Para probar el segundo principio de inducción, utilizamos el primer principio de inducción.

Let $T$ Ser un conjunto de enteros conteniendo 1 y tal que por cada entero positivo $k$, si contiene $1,2,...,k$, entonces contiene $k+1$. $S$ Sea el conjunto de todos los enteros positivos $k$ tal que todos los enteros positivos menores o iguales a $k$ estén en $T$. Entonces 1 está adentro $S$, y también vemos que $k+1$ está adentro $S$. Así $S$ debe ser el conjunto de todos los enteros positivos. Así $T$ debe ser el conjunto de todos los enteros positivos ya que $S$ es un subconjunto de $T$.

### Ejercicios

1. Demostrar usando inducción matemática que $n<3^n$ para todos los enteros positivos $n$.

2. $\sum_{j=1}^nj^2=\frac{n(n+1)(2n+1)}{6}$ Demuéstralo.

3. Usa la inducción matemática para demostrarlo $\sum_{j=1}^n(-1)^{j-1}j^2=(-1)^{n-1}n(n+1)/2$.

4. Usa la inducción matemática para demostrarlo $\sum_{j=1}^nj^3=[n(n+1)/2]^2$ por cada entero positivo $n$.

5. Usa la inducción matemática para demostrar que $\sum_{j=1}^n(2j-1)=n^2$

6. Utilice la inducción matemática para demostrar que $2^n<n!$ para $n\geq 4$.

7. Utilice la inducción matemática para demostrar que $n^2<n!$ para $n\geq 4$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.03 La divisibilidad y el algoritmo de división

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.03%3A_La_divisibilidad_y_el_algoritmo_de_divisi%C3%B3n>

Ahora discutimos el concepto de divisibilidad y sus propiedades.

### Divisibilidad de enteros

Si $a$ y $b$ son enteros tales que $a\neq 0$, entonces decimos " $a$ divide $b$ " si existe un entero $k$ tal que $b=ka$.

Si $a$ divide $b$, también decimos " $a$ es un factor de $b$ " o " $b$ es un múltiplo de $a$ " y escribimos $a\mid b$. Si $a$ no divide $b$, escribimos $a\nmid b$. Por ejemplo $2\mid 4$ y $7\mid 63$, mientras $5\nmid 26$.

1. Tenga en cuenta que cualquier entero par tiene la forma $2k$ para algún entero $k$, mientras que cualquier entero impar tiene la forma $2k+1$ para algún entero $k$. Así $2|n$ si $n$ es par, mientras que $2\nmid n$ si $n$ es impar.

2. $\forall a\in\mathbb{Z}$ uno tiene eso $a\mid 0$.

3. Si $b\in\mathbb{Z}$ es tal que $|b|<a$, y $b\neq 0$, entonces $a\nmid b$.

Si $a$, $b$ y $c$ son enteros tales que $a\mid b$ y $b\mid c$, entonces $a\mid c$.

Desde $a\mid b$ y $b\mid c$, entonces existen enteros $k_1$ y $k_2$ tal que $b=k_1a$ y $c=k_2b$. Como resultado, tenemos $c=k_1k_2a$ y por lo tanto $a\mid c$.

Desde $6\mid 18$ y $18\mid 36$, entonces $6\mid 36$.

El siguiente teorema establece que si un entero divide otros dos enteros entonces divide cualquier combinación lineal de estos enteros.

[thm4] Si $a,b,c,m$ y $n$ son enteros, y si $c\mid a$ y $c\mid b$, entonces $c\mid (ma+nb)$.

Desde $c\mid a$ y $c\mid b$, entonces por definición existe $k_1$ y $k_2$ tal que $a=k_1c$ y $b=k_2c$. Así $$ma+nb=mk_1c+nk_2c=c(mk_1+nk_2),$$ y por lo tanto $c\mid (ma+nb)$.

El teorema [thm4] puede generalizarse a cualquier combinación lineal finita de la siguiente manera. Si

 $$a\mid b_1, a\mid b_2,...,a\mid b_n$$ entonces $$a\mid \sum_{j=1}^nk_jb_j$$ para cualquier conjunto de enteros $k_1,\cdots,k_n\in\mathbb{Z}$. Sería un buen ejercicio para probar la generalización por inducción.

El siguiente teorema afirma un resultado algo elemental pero muy útil.

[thm5] **El Algoritmo de División** Si $a$ y $b$ son enteros tales que $b>0$, entonces existen enteros únicos $q$ y $r$ tales que $a=bq+r$ donde $0\leq r< b$.

Considera el conjunto $A=\{a-bk\geq 0 \mid k\in \mathbb{Z}\}$. Tenga en cuenta que no $A$ está vacío ya que para $k<a/b$, $a-bk>0$. Por el principio de ordenamiento de pozos, $A$ tiene un elemento mínimo $r=a-bq$ para algunos $q$. Observe que $r\geq 0$ por construcción. Ahora si $r\geq b$ entonces (since $b>0$) $$r>r-b=a-bq-b=a-b(q+1)=\geq 0.$$ Esto lleva a una contradicción ya que $r$ se supone que es el número entero menos positivo de la forma $r=a-bq$. Como resultado tenemos $0\leq r <b$.

Eso lo demostraremos $q$ y $r$ somos únicos. Supongamos que $a=bq_1+r_1$ y $a=bq_2+r_2$ con $0\leq r_1<b$ y $0\leq r_2<b$. Entonces tenemos $$b(q_1-q_2)+(r_1-r_2)=0.$$ Como resultado tenemos $$b(q_1-q_2)=r_2-r_1.$$ Así lo conseguimos $$b\mid (r_2-r_1).$$ Y desde $-\max(r_1,r_2)\leq|r_2-r_1|\leq\max(r_1,r_2)$, y $b>\max(r_1,r_2)$, entonces $r_2-r_1$ debe ser $0$, i.e $r_2=r_1$. Y ya que $bq_1+r_1=bq_2+r_2$, también lo conseguimos $q_1=q_2$. Esto demuestra singularidad.

Si $a=71$ y $b=6$, entonces $71=6\cdot 11+5$. Aquí $q=11$ y $r=5$.

### Ejercicios

1. Demuestre eso $5\mid 25, 19\mid38$ y $2\mid 98$.

2. Usa el algoritmo de división para encontrar el cociente y el resto cuando 76 se divide por 13.

3. Utilice el algoritmo de división para encontrar el cociente y el resto cuando -100 se divide por 13.

4. Mostrar que si $a,b,c$ y $d$ son enteros con $a$ y $c$ distinto de cero, tal que $a\mid b$ y $c\mid d$, entonces $ac\mid bd$.

5. Demostrar que si $a$ y $b$ son enteros positivos y $a\mid b$, entonces $a\leq b$.

6. Demostrar que la suma de dos enteros pares es par, la suma de dos enteros impares es par y la suma de un entero par y un entero impar es impar.

7. Mostrar que el producto de dos enteros pares es par, el producto de dos enteros impares es impar y el producto de un entero par y un entero impar es par.

8. Mostrar que si $m$ es un entero entonces $3$ divide $m^3-m$.

9. Mostrar que el cuadrado de cada entero impar es de la forma $8m+1$.

10. Mostrar que el cuadrado de cualquier entero es de la forma $3m$ o $3m+1$ pero no de la forma $3m+2$.

11. Demuéstralo si $ac\mid bc$, entonces $a\mid b$.

12. Demuéstralo si $a\mid b$ y $b\mid a$ entonces $a=\pm b$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.04 Representaciones de números enteros en diferentes bases

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.04%3A_Representaciones_de_n%C3%BAmeros_enteros_en_diferentes_bases>

En esta sección, mostramos cómo se puede escribir cualquier entero positivo en términos de cualquier expansión de enteros base positiva de una manera única. Normalmente usamos notación decimal para representar enteros, mostraremos cómo convertir un entero de notación decimal en cualquier otra notación de enteros base positiva y viceversa. Usar la notación decimal en la vida diaria es simplemente mejor porque tenemos diez dedos lo que facilita todas las operaciones matemáticas.

**Notación** Un entero $a$ escrito en $b$ expansión base se denota por $(a)_b$.

Sea $b$ un entero positivo con $b>1$. Entonces, cualquier entero positivo $m$ puede escribirse de manera única como $$m=a_lb^l+a_{l-1}b^{l-1}+...+a_1b+a_0,$$ donde $l$ es un entero positivo, $0\leq a_j<b$ para $j=0,1,...,l$ y $a_l\neq 0$.

Empezamos dividiendo $m$ por $b$ y obtenemos

$$m=bq_0+a_0, \ \ \ 0\leq a_0 <b.$$

Si $q_0\neq 0$ entonces seguimos $q_0$ dividiéndonos $b$ y conseguimos

$$q_0=bq_1+a_1, \ \ \ 0\leq a_1<b.$$

Continuamos con este proceso y de ahí obtenemos

$$\begin{aligned} q_1&=&bq_2+a_2, \ \ \ 0\leq a_2<b,\\ &.&\\ &.&\\ &.&\\ q_{l-2}&=&bq_{l-1}+a_{l-1}, \ \ \ 0\leq a_{l-1}<b,\\ q_{l-1}&=&b\cdot 0+a_l, \ \ \ 0\leq a_l<b.\end{aligned}$$

Tenga en cuenta que la secuencia $q_0,q_1,...$ es una secuencia decreciente de enteros positivos con un último término $q_l$ que debe ser 0.

Ahora sustituyendo la ecuación $q_0=bq_1+a_1$ en $m=bq_0+a_0$, obtenemos $$m=b(bq_1+a_1)+a_0=b^2q_1+a_1b+a_0,$$ Sucesivamente sustituyendo las ecuaciones en $m$, obtenemos $$\begin{aligned} m&=&b^3q_2+a_2b^2+a_1b+a_0,\\ &.&\\ &.&\\ &.&\\ &=&b^lq_{l-1}+a_{l-1}b^{l-1}+...+a_1b+a_0,\\ &=& a_lb^l+a_{l-1}b^{l-1}+...+a_1b+a_0.\end{aligned}$$ Lo que queda por probar es que la representación es única. Supongamos ahora que $$m=a_lb^l+a_{l-1}b^{l-1}+...+a_1b+a_0=c_lb^l+c_{l-1}b^{l-1}+...+c_1b+c_0$$ donde si el número de términos es diferente en una expansión, agregamos cero coeficientes para que el número de términos esté de acuerdo. Restando las dos expansiones, obtenemos $$(a_l-c_l)b^l+(a_{l-1}-c_{l-1})b^{l-1}+...+(a_1-c_1)b+(a_0-c_0)=0.$$ Si las dos expansiones son diferentes, entonces existe $0\leq j\leq l$ tal que $c_j\neq a_j$. Como resultado, obtenemos $$b^j((a_l-c_l)b^{l-j}+...+(a_{j+1}-c_{j+1})b+(a_j-c_j))=0$$ y desde $b\neq 0$, $$(a_l-c_l)b^{l-j}+...+(a_{j+1}-c_{j+1})b+(a_j-c_j)=0.$$ obtenemos Ahora obtenemos $$a_j-c_j=(a_l-c_l)b^{l-j}+...+(a_{j+1}-c_{j+1})b,$$ y como resultado, $b\mid (a_j-c_j)$. Desde $0\leq a_j<b$ y $0\leq c_j<b$, lo conseguimos $a_j=c_j$. Esto es una contradicción y de ahí que la expansión sea única.

Tenga en cuenta que la representación base 2 de enteros se llama representación binaria. La representación binaria juega un papel crucial en las computadoras. Las operaciones aritméticas se pueden llevar a cabo en enteros con cualquier base entera positiva pero no se abordarán en este libro. Ahora presentamos ejemplos de cómo convertir de representación de entero decimal a cualquier otra representación base y viceversa.

Para encontrar la expansión de 214 base 3:

hacemos lo siguiente $$\begin{aligned} 214&=&3\cdot 71+1\\ 71&=& 3\cdot 23+2\\ 23&=& 3\cdot 7+2\\ 7&=& 3\cdot 2+1\\ 2&=& 3\cdot 0+2\\\end{aligned}$$ Como resultado, para obtener una expansión base 3 de 214, tomamos los restos de divisiones y lo conseguimos $(214)_{10}=(21221)_3$.

Para encontrar la expansión base 10, es decir, la expansión decimal, de $(364)_7$:

Hacemos lo siguiente: $4\cdot 7^0+6\cdot 7^1+3\cdot 7^2=4+42+147=193$.

En algunos casos donde se necesita $b>10$ expansión base, agregamos algunos caracteres para representar números mayores a 9. Se sabe usar las letras alfabéticas para denotar enteros mayores a 9 en base b expansión para $b>10$. Por ejemplo $(46BC29)_{13}$ dónde $A=10, B=11, C=12$.

Para convertir de una base a otra, la forma más sencilla es pasar por la base 10 y luego convertir a la otra base. Existen métodos que simplifican la conversión de una base a otra pero no se abordará en este libro.

### Ejercicios

1. Convertir $(7482)_{10}$ a notación base 6.

2. Convertir $(98156)_{10}$ a notación base 8.

3. Convertir $(101011101)_2$ a notación decimal.

4. Convertir $(AB6C7D)_{16}$ a notación decimal.

5. Convertir $(9A0B)_{16}$ a notación binaria.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.05 El mayor divisor común

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.05%3A_El_mayor_divisor_com%C3%BAn>

En esta sección definimos el mayor divisor común (gcd) de dos enteros y discutimos sus propiedades. También demostramos que el mayor divisor común de dos enteros es una combinación lineal de estos enteros.

Dos enteros $a$ y $b$, no ambos $0$, pueden tener sólo finitamente muchos divisores, y así solo pueden tener finitamente muchos divisores comunes. En esta sección, nos interesa el mayor divisor común de $a$ y $b$. Tenga en cuenta que los divisores de $a$ y el de $\mid a \mid$ son los mismos.

El mayor divisor común de dos enteros $a$ y $b$ es el mayor entero que divide ambos $a$ y $b$.

Denotamos el mayor divisor común de dos enteros $a$ y $b$ por $(a,b)$. También definimos $(0,0)=0$.

Obsérvese que el mayor divisor común de 24 y 18 es 6. En otras palabras $(24,18)=6$.

Hay parejas de enteros (por ejemplo, 3 y 4, etc...) cuyo divisor más común es 1 así que llamamos a tales enteros enteros relativamente primos.

Dos enteros $a$ y $b$ son relativamente primos si $(a,b)=1$.

El divisor más común de 9 y 16 es 1, así que son relativamente primos.

Tenga en cuenta que cada entero tiene divisores positivos y negativos. Si $a$ es un divisor positivo de $m$, entonces también $-a$ es un divisor de $m$. Por lo tanto, por nuestra definición del mayor divisor común, podemos verlo $(a,b)=(\mid a\mid, \mid b\mid)$.

Presentamos ahora un teorema sobre el mayor divisor común de dos enteros. El teorema afirma que si dividimos dos enteros por su mayor divisor común, entonces el resultado es un par de enteros que son relativamente primos.

Si $(a,b)=d$ entonces $(a/d,b/d)=1$.

Eso lo demostraremos $a/d$ y no $b/d$ tenemos divisores positivos comunes que no sean $1$. Supongamos que $k$ es un divisor común positivo tal que $k\mid a/d$ y $k\mid b/d$. Como resultado, hay dos enteros positivos $m$ y $n$ tal que $$a/d=km \hspace{0.3 cm}\mbox{and} \ \ b/d=kn$$ Así obtenemos que De $$a=kmd \hspace{0.3 cm}\mbox{and} \ \ b=knd.$$ ahí $kd$ es un divisor común de ambos $a$ y $b$. También, $kd\geq d$. Sin embargo, $d$ es el mayor divisor común de $a$ y $b$. Como resultado, eso lo conseguimos $k=1$.

El siguiente teorema muestra que el mayor divisor común de dos enteros no cambia cuando agregamos un múltiplo de uno de los dos enteros al otro.

Sean $a,b$ y $c$ enteros. Entonces $(a,b)=(a+cb,b)$.

Mostraremos que cada divisor de $a$ y también $b$ es un divisor de $a+cb$ $b$ y y viceversa. De ahí que tengan exactamente los mismos divisores. Entonces obtenemos que el mayor divisor común de $a$ y también $b$ será el mayor divisor común de $a+cb$ y $b$. Que $k$ sea un divisor común de $a$ y $b$. Por teorema [thm4], $k \mid (a+cb)$ y por lo tanto $k$ es un divisor de $a+cb$. Ahora supongamos que $l$ es un divisor común de $a+cb$ y $b$. También por Teorema [thm4] tenemos, $$l\mid ((a+cb)-cb)=a.$$ Como resultado, $l$ es un divisor común de $a$ y $b$ y el resultado sigue.

Observe eso $(4,14)=(4,14-3\cdot 4)=(4,2)=2$.

Presentamos ahora un teorema que demuestra que el mayor divisor común de dos enteros puede escribirse como una combinación lineal de los dos enteros.

[thm9] El mayor divisor común de dos enteros $a$ y $b$, no ambos $0$ es el menor número entero positivo tal que $ma+nb=d$ para algunos enteros $m$ y $n$.

Asumir sin pérdida de generalidad que $a$ y $b$ son enteros positivos. Considere el conjunto de todas las combinaciones lineales de enteros positivos de $a$ y $b$. Este conjunto ya no está vacío $a=1\cdot a+0\cdot b$ y ambos $b=0\cdot a+1\cdot b$ están en este conjunto. Por lo tanto, este conjunto tiene un elemento mínimo $d$ por el principio de ordenamiento adecuado. Así, $d=ma+nb$ para algunos enteros $m$ y $n$. Tenemos que demostrar que $d$ divide ambos $a$ y $b$ y que es el mayor divisor de $a$ y $b$.

Por el algoritmo de división, tenemos $$a=dq+r, \ \ \ 0\leq r<d.$$ Así tenemos $$r=a-dq=a-q(ma+nb)=(1-qm)a-qnb.$$ Tenemos entonces que $r$ es una combinación lineal de $a$ y $b$. Dado que $0\leq r<d$ y $d$ es el número entero menos positivo que es una combinación lineal de $a$ y $b$, entonces $r=0$ y $a=dq$. De ahí $d\mid a$. De igual manera $d\mid b$. Ahora fíjense que si hay un divisor $c$ que divide ambos $a$ y $b$. Luego $c$ divide cualquier combinación lineal de $a$ y $b$ por Teorema 4. De ahí $c\mid d$. Esto prueba que cualquier divisor común de $a$ y $b$ divide $d$. De ahí $c\leq d$, y $d$ es el mayor divisor.

Como resultado, concluimos que si $(a,b)=1$ entonces existen enteros $m$ y $n$ tal que $ma+nb=1$.

Seamos $a_1,a_2,...,a_n$ enteros, no todos $0$. El mayor divisor común de estos enteros es el entero más grande que divide todos los enteros en el conjunto. El mayor divisor común de $a_1,a_2,...,a_n$ se denota por $(a_1,a_2,...,a_n)$.

Se dice que los números enteros $a_1,a_2,...,a_n$ son mutuamente primos relativamente si $(a_1,a_2,...,a_n)=1$.

Los enteros $3, 6, 7$ son mutuamente relativamente primos ya que $(3,6,7)=1$ aunque $(3,6)=3$.

Los enteros $a_1,a_2,...,a_n$ se llaman primos por pares si para cada uno $i\neq j$, tenemos $(a_i,a_j)=1$.

Los números enteros $3,14,25$ son pares relativamente primos. Observe también que estos números enteros son mutuamente primos relativamente.

Observe que si $a_1,a_2,...,a_n$ son pares relativamente primos, entonces son mutuamente relativamente primos. 





**Ejercicios**

1. Encuentra el mayor divisor común de 15 y 35.

2. Encuentra el mayor divisor común de 100 y 104.

3. Encuentra el mayor divisor común de -30 y 95.

4. Sea $m$ un entero positivo. Encuentra el mayor divisor común de $m$ y $m+1$.

5. Sea $m$ un entero positivo, encontrar el mayor divisor común de $m$ y $m+2$.

6. Mostrar que si $m$ y $n$ son enteros tales que $(m,n)=1$, entonces (m+n, m-n) =1 o 2.

7. Mostrar que si $m$ es un entero positivo, entonces $3m+2$ y $5m+3$ son relativamente primos.

8. Mostrar que si $a$ y $b$ son números enteros primos relativamente, entonces $(a+2b,2a+b)=1$ o $3$.

9. Mostrar que si $a_1,a_2,...,a_n$ son enteros que no son todos 0 y $c$ es un entero positivo, entonces $(ca_1,ca_2,...,ca_n)=c(a_1,a_2,...a_n).$

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.06 El Algoritmo de Euclides

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.06%3A_El_Algoritmo_Euclidiana>

En esta sección describimos un método sistemático que determina el mayor divisor común de dos enteros. Este método se llama el algoritmo de Euclides.

[lem1] Si $a$ y $b$ son dos enteros y $a=bq+r$ donde también $q$ y $r$ son enteros, entonces $(a,b)=(r,b)$.

Tenga en cuenta que por teorema 8, tenemos $(bq+r,b)=(b,r)$.

El lema anterior conducirá a una versión más general del mismo. Presentamos ahora el algoritmo de Euclides en su forma general. Afirma que el mayor divisor común de dos enteros es el último resto distinto de cero de la división sucesiva.

Sean $a=r_0$ y $b=r_1$ dos enteros positivos donde $a\geq b$. Si aplicamos el algoritmo de división sucesivamente para obtener eso $$r_j=r_{j+1}q_{j+1}+r_{j+2} \ \ \mbox{where} \ \ 0\leq r_{j+2}<r_{j+1}$$ para todos $j=0,1,...,n-2$ y $$r_{n+1}=0.$$ Entonces $(a,b)=r_{n}$.

Al aplicar el algoritmo de división, vemos que $$\begin{aligned} r_0&=&r_1q_1+r_2 \ \ \ \ \ 0\leq r_2<r_1, \\ r_1&=&r_2q_2+r_3 \ \ \ \ \ 0\leq r_3<r_2, \\ &.& \\ &.& \\ &.& \\ r_{n-2}&=&r_{n-1}q_{n-1}+r_{n} \ \ \ \ \ 0\leq r_{n}<r_{n-1}, \\ r_{n-1}&=&r_{n}q_{n}.\end{aligned}$$ Note que, tendremos un resto de $0$ eventualmente ya que todos los restos son enteros y cada resto en el siguiente paso es menor que el resto en el anterior. Por Lemma [lem1], vemos que $$(a,b)=(b,r_2)=(r_2,r_3)=...=(r_n,0)=r_n.$$

Encontraremos el mayor divisor común de $4147$ y $10672$:

Tenga en cuenta que $$\begin{aligned} 10672&=&4147\cdot 2+2378,\\ 4147&=&2378\cdot 1+1769,\\ 2378&=&1769\cdot 1+609,\\ 1769&=&609\cdot 2 +551,\\ 609&=& 551\cdot 1+58, \\ 551&=&58\cdot 9+ 29,\\ 58&=&29\cdot 2,\\\end{aligned}$$ De ahí $(4147,10672)=29.$

Ahora usamos los pasos del algoritmo de Euclides para escribir el mayor divisor común de dos enteros como una combinación lineal de los dos enteros. El siguiente ejemplo determinará realmente las variables $m$ y $n$ se describen en Teorema [thm9]. El siguiente algoritmo puede ser descrito por una forma general pero en aras de la simplicidad de las expresiones presentaremos un ejemplo que muestra los pasos para obtener el mayor divisor común de dos enteros como una combinación lineal de los dos enteros.

Expresa 29 como una combinación lineal de $4147$ y $10672$:

$$\begin{aligned} 29&=&551-9\cdot 58,\\ &=& 551-9(609-551\cdot 1),\\ &=& 10.551-9.609,\\ &=& 10\cdot (1769-609\cdot 2)-9\cdot 609,\\ &=& 10\cdot 1769-29\cdot 609,\\ &=& 10\cdot 1769-29(2378-1769\cdot 1),\\ &=& 39\cdot 1769-29\cdot 2378,\\ &=& 39(4147-2378\cdot 1)-29\cdot 2378,\\ &=& 39\cdot 4147-68\cdot 2378,\\ &=& 39\cdot 4147-68(10672-4147\cdot 2),\\ &=& 175\cdot 4147-68\cdot 10672,\end{aligned}$$

En consecuencia, eso lo vemos $29=175\cdot 4147-68\cdot 10672$.

**Ejercicios**

1. Utilice el algoritmo de Euclides para encontrar el mayor divisor común de 412 y 32 y expresarlo en términos de los dos enteros.

2. Utilice el algoritmo de Euclides para encontrar el mayor divisor común de 780 y 150 y expresarlo en términos de los dos enteros.

3. Encuentra el mayor divisor común de $70,98, 108$.

4. Sean $a$ y $b$ dos enteros pares positivos. Demostrar que $(a,b)=2(a/2,b/2).$

5. Mostrar que si $a$ y $b$ son enteros positivos donde $a$ es par y $b$ es impar, entonces $(a,b)=(a/2,b).$

### Colaboradores y Atribuciones

- Template:ContribRaji

## 1.07 Teorema de Lame

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/01%3A_Introducci%C3%B3n/1.07%3A_Teorema_de_Lame>

En esta sección, damos una estimación del número de pasos necesarios para encontrar el mayor divisor común de dos enteros usando el algoritmo de Euclides. Para ello, tenemos que introducir los números de Fibonacci con el fin de probar un lema que dé una estimación sobre el crecimiento de los números de Fibonacci en la secuencia de Fibonacci. El lema que probemos será utilizado en la prueba del teorema de Lame.

La secuencia de Fibonacci se define recursivamente por $f_1=1$, $f_2=1$, y $$f_{n}=f_{n-1}+f_{n-2} \mbox{for} \ \ n\geq 3.$$ Los términos en la secuencia se denominan números de Fibonacci.

En el siguiente lema, damos un límite inferior sobre el crecimiento de los números de Fibonacci. Mostraremos que los números de Fibonacci crecen más rápido que una serie geométrica con relación común $\alpha=(1+\sqrt{5})/2$.

[lem2] Porque $n\geq 3$, tenemos $f_n>\alpha^{n-2}$ donde $\alpha=(1+\sqrt{5})/2$.

Utilizamos el segundo principio de inducción matemática para probar nuestro resultado. Es fácil ver que esto es cierto para $n=3$ y $n=4$. Supongamos que $\alpha^{k-2}<f_k$ para todos los enteros $k$ donde $k\leq n$. Ahora como $\alpha$ es una solución del polinomio $x^2-x-1=0$, tenemos $\alpha^2=\alpha+1$. De ahí $$\alpha^{n-1}=\alpha^2.\alpha^{n-3}=(\alpha+1).\alpha^{n-3}=\alpha^{n-2}+\alpha^{n-3}.$$ por la hipótesis inductiva, tenemos $$\alpha^{n-2}<f_n, \ \ \ \alpha^{n-3}<f_{n-1}.$$ Después de sumar las dos desigualdades, obtenemos $$\alpha^{n-1}<f_{n}+f_{n-1}=f_{n+1}.$$

Presentamos ahora el teorema de Lame.

usando el algoritmo de Euclides para encontrar el mayor divisor común de dos enteros positivos tiene número de divisiones menor o igual cinco veces el número de dígitos decimales en el mínimo de los dos enteros.

Sean $a$ y $b$ dos enteros positivos donde $a>b$. Aplicando el algoritmo de Euclides para encontrar el mayor divisor común de dos enteros con $a=r_0$ y $b=r_1$, obtenemos $$\begin{aligned} r_0&=&r_1q_1+r_2 \ \ \ \ \ 0\leq r_2<r_1, \\ r_1&=&r_2q_2+r_3 \ \ \ \ \ 0\leq r_3<r_2, \\ &.& \\ &.& \\ &.& \\ r_{n-2}&=&r_{n-1}q_{n-1}+r_{n} \ \ \ \ \ 0\leq r_{n}<r_{n-1}, \\ r_{n-1}&=&r_{n}q_{n}.\end{aligned}$$ Observe que cada uno de los cocientes $q_1,q_2,...,q_{n-1}$ son todos mayores que 1 y $q_n\geq 2$ y esto es porque $r_n<r_{n-1}$. Así tenemos $$\begin{aligned} r_n&\geq& 1=f_2,\\ r_{n-1}&\geq& 2r_n\geq 2f_2=f_3,\\ r_{n-2}&\geq& r_{n-1}+r_n\geq f_3+f_2=f_4,\\ r_{n-3}&\geq& r_{n-2}+r_{n-1}\geq f_4+f_3=f_5,\\ &.&\\ &.&\\ &.&\\ r_2&\geq& r_3+r_4\geq f_{n-1}+f_{n-2}=f_n,\\ b&=& r_1\geq r_2+r_3\geq f_n+f_{n-1}=f_{n+1}.\end{aligned}$$ Así notamos eso $b\geq f_{n+1}$. Por Lemma [lem2], tenemos $f_{n+1}>\alpha^{n-1}$ para $n>2$. Como resultado, tenemos $b>\alpha^{n-1}$. Ahora $$\log_{10}\alpha>\frac{1}{5},$$ fíjense ya que vemos que $$log_{10}b>(n-1)/5.$$ Así tenemos $$n-1<5log_{10}b.$$ Ahora supongamos que $b$ tiene $k$ dígitos decimales. Como resultado, tenemos $b<10^k$ y así $log_{10}b<k$. De ahí que concluyamos eso $n-1<5k$. Dado que $k$ es un entero, concluimos que $n\leq 5k$.

**Ejercicios**

1. Encuentra un límite superior para el número de pasos en el algoritmo de Euclides que se utiliza para encontrar el divisor más común de 38472 y 957748838.

2. Encuentra un límite superior para el número de pasos en el algoritmo de Euclides que se utiliza para encontrar el divisor más común de 15 y 75. Verifica tu resultado usando el algoritmo de Euclides para encontrar el divisor más común de los dos enteros.

### Colaboradores y Atribuciones

- Template:ContribRaji
