# Capítulo 3: Congruencias

> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por LibreTexts Español (https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias). Original en inglés: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji). Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores de la traducción automática por el equipo del proyecto.


## 3.01 Introducción a las congruencias

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias/3.01%3A_Introducci%C3%B3n_a_las_congruencias>

Como mencionamos en la introducción, la teoría de las congruencias fue desarrollada por Gauss a principios del siglo XIX.

Sea $m$ un entero positivo. Decimos que $a$ es congruente con $b$ modulo $m$ si $m \mid (a-b)$ donde $a$ y $b$ son enteros, es decir, si $a=b+km$ donde $k\in \mathbb{Z}$.

Si $a$ es congruente con $b$ módulo $m$, escribimos $a\equiv b(mod\ m)$.

$19\equiv 5 (mod \ 7)$. Del mismo modo $2k+1 \equiv 1 (mod\ 2)$ lo que significa que cada número impar es congruente con 1 módulo 2.

Hay muchas propiedades comunes entre ecuaciones y congruencias. Algunas propiedades se enumeran en el siguiente teorema.

> **Teorema: Propiedades de las Congruencias.** Sean $a, b, c$ y $d$ enteros. Sea $m$ un número entero positivo. Entonces:
>
> 1. Si $a \equiv b(mod \ m)$, entonces $b\equiv a (mod \ m)$.
>
> 2. Si $a\equiv b(mod \ m)$ y $b\equiv c(mod \ m)$, entonces $a\equiv c (mod \ m)$.
>
> 3. Si $a\equiv b(mod\ m)$, entonces $a+c \equiv b+c (mod \ m)$.
>
> 4. Si $a\equiv b(mod\ m)$, entonces $a-c \equiv b-c (mod \ m)$.
>
> 5. Si $a\equiv b(mod\ m)$, entonces $ac \equiv bc (mod \ m)$.
>
> 6. Si $a\equiv b(mod\ m)$, entonces $ac \equiv bc (mod \ mc)$, para $c>0$.
>
> 7. Si $a\equiv b(mod\ m)$ y $c \equiv d (mod \ m)$ entonces $a+c \equiv (b+d) (mod \ m)$.
>
> 8. Si $a\equiv b(mod\ m)$ y $c \equiv d (mod \ m)$ entonces $a-c \equiv (b-d) (mod \ m)$.
>
> 9. Si $a\equiv b(mod\ m)$ y $c \equiv d (mod \ m)$ entonces $ac \equiv bd (mod \ m)$.

1. Si $a \equiv b(mod \ m)$, entonces $m\mid (a-b)$. Así existe entero $k$ tal que $a-b=mk$, esto implica $b-a=m(-k)$ y así $m\mid (b-a)$. En consecuencia $b\equiv a (mod \ m)$.

2. Desde $a\equiv b(mod \ m)$ entonces $m\mid (a-b)$. También, $b\equiv c(mod \ m)$, entonces $m\mid (b-c)$. En consecuencia, ahí salen dos enteros $k$ y $l$ tal que $a=b+mk$ y $b=c+ml$, lo que implica que $a=c+m(k+l)$ dando eso $a=c (mod \ m)$.

3. Desde $a\equiv b (mod \ m)$ entonces $m \mid (a-b)$. Entonces si sumamos y $c$ restamos obtenemos $$m\mid ((a+c)-(b+c))$$ y como resultado $$a+c\equiv b+c (mod \ m).$$

4. Desde $a\equiv b (mod \ m)$ entonces $m \mid (a-b)$ así podemos restar y sumar $c$ y conseguimos $$m\mid ((a-c)-(b-c))$$ y como resultado $$a-c\equiv b-c (mod \ m).$$

5. Si $a \equiv b(mod \ m)$, entonces $m\mid (a-b)$. Así existe entero $k$ tal que $a-b=mk$ y como resultado $ac-bc=m(kc)$. Así $$m\mid (ac-bc)$$ y por lo tanto $$ac\equiv bc (mod \ m).$$

6. Si $a \equiv b(mod \ m)$, entonces $m\mid (a-b)$. Así existe entero $k$ tal que $a-b=mk$ y como resultado $$ac-bc=mc(k).$$ Así $$mc\mid (ac-bc)$$ y por lo tanto $$ac\equiv bc (mod \ mc).$$

7. Desde $a\equiv b(mod \ m)$ entonces $m\mid (a-b)$. También, $c\equiv d(mod \ m)$, entonces $m\mid (c-d)$. Como resultado, ahí salen dos enteros $k$ y $l$ tal que $a-b=mk$ y $c-d=ml$. Tenga en cuenta que $$(a-b)+(c-d)=(a+c)-(b+d)=m(k+l).$$ Como resultado, de $$m\mid ((a+c)-(b+d)),$$ ahí $$a+c\equiv b+d(mod \ m).$$

8. Si $a=b+mk$ y $c=d+ml$ donde $k$ y $l$ son enteros, entonces $$(a-b)-(c-d)=(a-c)-(b-d)=m(k-l).$$ Como resultado, $$m\mid ((a-c)-(b-d)),$$ por lo tanto $$a-c\equiv b-d(mod \ m).$$

9. Ahí salen dos enteros $k$ y $l$ tal que $a-b=mk$ y $c-d=ml$ y así $ca-cb=m(ck)$ y $bc-bd=m(bl)$. Tenga en cuenta que $$(ca-cb)+(bc-bd)=ac-bd=m(kc-lb).$$ Como resultado, de $$m\mid (ac-bd),$$ ahí $$ac\equiv bd(mod \ m).$$

1. Porque $14\equiv 8(mod\ 6)$ entonces $8 \equiv 14 (mod\ 6)$.

2. Porque $22\equiv 10(mod \ 6)$ y $10 \equiv 4(mod \ 6)$. Observe eso $22\equiv 4(mod \ 6)$.

3. Porque $50\equiv 20 (mod\ 15)$, entonces $50+5=55\equiv 20+5=25(mod\ 15)$.

4. Porque $50\equiv 20 (mod\ 15)$, entonces $50-5=45\equiv 20-5=15(mod\ 15)$.

5. Porque $19\equiv 16(mod3)$, entonces $2(19)=38\equiv 2(16)=32(mod \ 3).$

6. Porque $19\equiv 16(mod3)$, entonces $2(19)=38\equiv 2(16)=32(mod \ 2(3)=6).$

7. Porque $19\equiv 3 (mod \ 8)$ y $17\equiv 9(mod \ 8)$, entonces $19+17=36\equiv 3+9=12(mod \ 8)$.

8. Porque $19\equiv 3 (mod \ 8)$ y $17\equiv 9(mod \ 8)$, entonces $19-17=2\equiv 3-9=-6(mod \ 8)$.

9. Porque $19\equiv 3 (mod \ 8)$ y $17\equiv 9(mod \ 8)$, entonces $19(17)=323\equiv 3(9)=27(mod \ 8)$.

Presentamos ahora un teorema que mostrará una diferencia entre ecuaciones y congruencias. En las ecuaciones, si dividimos ambos lados de la ecuación por un número distinto de cero, la igualdad se mantiene. Si bien en congruencias, no es necesariamente cierto. En otras palabras, dividir ambos lados de la congruencia por el mismo entero no preserva la congruencia.

1. Si $a,b, c$ y $m$ son enteros tales que $m>0$, $d=(m,c)$ y $ac\equiv bc(mod \ m)$, entonces $a\equiv b (mod \ m/d)$.

2. Si $(m,c)=1$ entonces $a=b(mod \ m)$ si $ac\equiv bc(mod \ m)$.

La Parte 2 sigue inmediatamente de la Parte 1. Para la Parte 1, si $ac\equiv bc(mod \ m)$, entonces de $$m\mid (ac-bc)=c(a-b).$$ ahí existe $k$ tal que $c(a-b)=mk$. Dividiendo ambos lados por $d$, obtenemos $(c/d)(a-b)=k(m/d)$. Ya que $(m/d,c/d)=1$, se deduce que $m/d \mid (a-b)$. De ahí $a\equiv b (mod \ m/d)$.

$38 \equiv 10 (mod\ 7)$. Desde $(2,7)=1$ entonces $19\equiv 5 (mod \ 7).$

El siguiente teorema combina varias congruencias de dos números con diferentes módulos.

Si $$a\equiv b(mod \ m_1), a\equiv b(mod \ m_2),...,a\equiv b(mod \ m_t)$$ donde $a,b,m_1,m_2,...,m_t$ son enteros y $m_1,m_2,...,m_t$ son positivos, entonces $$a\equiv b(mod \ \langle m_1,m_2,...m_t\rangle)$$

Ya que $a\equiv b (mod \ m_i)$ para todos $1\leq i\leq t$. Por lo tanto $m_i \mid (a-b)$. En consecuencia, $$\langle m_1,m_2,...,m_t\rangle \mid (a-b)$$ (probar esto como un ejercicio). Por lo tanto $$a\equiv b(mod \ \langle m_1,m_2,...m_t\rangle).$$

**Ejercicios**

1. Determinar si 3 y 99 son congruentes módulo 7 o no.

2. Mostrar que si $x$ es un número entero impar, entonces $x^2\equiv 1(mod \ 8)$

3. Demostrar que si $a,b, m$ y $n$ son enteros tales que $m$ y $n$ son positivos, $n \mid m$ y $a\equiv b (mod \ m)$, entonces $a\equiv b (mod \ n).$

4. Mostrar que si $a_i\equiv b_i(mod \ m)$ para $i=1,2,...,n$, donde $m$ es un entero positivo y $a_i,b_i$ son enteros para $j=1,2,...,n$, entonces $\sum_{i=1}^na_i\equiv \sum_{i=1}^nb_i(mod \ m)$

5. Para lo $n$ cual $1+2+...+(n-1)\equiv 0(mod \ n)$ sostiene la expresión.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 3.02 Sistemas de Residuos y la función Φ-función de Euler

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias/3.02%3A_Sistemas_de_Residuos_y_la_funci%C3%B3n_%CE%A6-funci%C3%B3n_de_Euler>

residuo de $a$ módulo $m$. Como resultado, vemos que cualquier entero es congruente con uno de los enteros $0,1,2,...,m-1$ módulo m.

Un módulo de sistema de residuos completo $m$ es un conjunto de enteros tal que cada entero es módulo congruente $m$ con exactamente un entero del conjunto.

El módulo de sistema de residuos completo más fácil $m$ es el conjunto de enteros $0,1,2,...,m-1$. Cada entero es congruente con uno de estos enteros módulo $m$.

El conjunto de enteros $\{0,1,2,3,4\}$ forman un módulo completo de sistema de residuos $5$. Otro módulo completo del sistema de residuos $5$ podría ser $6,7,8,9,10$.

Un módulo de sistema de residuos reducidos $m$ es un conjunto de enteros $r_i$ tales que $(r_i,m)=1$ para todos $i$ y $r_i \neq r_j (mod \ m)$ si $i\neq j$.

Observe que, se $m$ puede obtener un módulo de sistema de residuos reducido eliminando todos los elementos del conjunto completo del sistema de residuos que no son relativamente primos a $m$.

El conjunto de enteros $\{1,5\}$ es un módulo de sistema de residuos reducidos $6$.

El siguiente lema ayudará a determinar un sistema de residuos completo módulo cualquier entero positivo $m$.

> **LEMMA.** Un conjunto de enteros $m$ incongruentes módulo $m$ forma un módulo completo de sistema de residuos $m$.

Vamos a probar este lema por contradicción. Supongamos que el conjunto de $m$ enteros no forma un módulo completo de sistema de residuos $m$. Entonces podemos encontrar al menos un entero $a$ que no sea congruente con ningún elemento de este conjunto. De ahí que ninguno de los elementos de este conjunto sea realmente congruente con el resto cuando $a$ se divide por $m$. Dividiendo así por $m$ rendimientos a como máximo $m-1$ restos. Por lo tanto, por el principio de encasillado, al menos dos enteros en el conjunto que tienen el mismo resto módulo $m$. Esto es una contradicción ya que el conjunto de enteros está formado por $m$ enteros que son incongruentes módulo $m$.

Si $a_1, a_2,...,a_m$ es un módulo de sistema de residuos completo $m$, y si $k$ es un entero positivo con $(k,m)=1$, entonces $$ka_1+b, ka_2+b,...,ka_m+b$$ es otro módulo de sistema de residuos completo $m$ para cualquier entero $b$.

Demostremos primero que no hay dos elementos del conjunto $\{ka_1+b, ka_2+b,...,ka_m+b\}$ congruentes módulo $m$. Supongamos que existe $i$ y $j$ tal que $$ka_i+b\equiv ka_j+b(mod\ m).$$ Así obtenemos eso $$ka_i\equiv ka_j(mod \ m).$$ Ahora ya que $(k,m)=1$, obtenemos $$a_i\equiv a_j(mod\ m)$$ Pero para $i\neq j$, $a_i$ es inequivalente a $a_j$ módulo $m$. Así $i=j$. Ahora observe que hay enteros $m$ inequivalentes módulo m y así por Lemma 10, el conjunto forman un módulo completo de sistema de residuos $m$.

### $\phi$ Función de Euler

Ahora presentamos una función que cuenta el número de enteros positivos menores que un entero dado que son relativamente primos a ese entero dado. Esta función se llama Euler $\phi$ -function. Discutiremos las propiedades de Euler $\phi$ -función en detalle en el capítulo 5. Será suficiente para nuestros fines en este capítulo con la notación.

La $\phi$ función Euler de un entero positivo n, denotada por $\phi(n)$ cuenta el número de enteros positivos menores $n$ que los que son relativamente primos a n.

Ya que 1 y 3 son los únicos dos enteros que son relativamente primos a 4 y menos de 4, entonces $\phi(4)=2$. Además, 1,2,...,6 son los enteros que son relativamente primos a 7 que son menores que 7, así $\phi(7)=6$.

Ahora podemos decir que el número de elementos en un módulo de sistema de residuos reducidos $n$ es $\phi(n)$.

Si $a_1,a_2,...,a_{\phi(n)}$ es un módulo de sistema de residuo reducido $n$ y $(k,n)=1$, entonces $ka_1,ka_2,...,ka_{\phi(n)}$ es un módulo de sistema de residuo reducido $n$.

La prueba procede exactamente de la misma manera que la del Teorema 24.

**Ejercicios**

1. Dar un sistema de residuos reducidos módulo 12.

2. Dar un sistema de residuos completo módulo 13 que consiste únicamente en enteros impares.

3. Encontrar $\phi(8)$ y $\phi(101)$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 3.03 Congruencias lineales

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias/3.03%3A_Congruencias_lineales>

Debido a que las congruencias son análogas a las ecuaciones, es natural preguntar por soluciones de ecuaciones lineales. En esta sección, vamos a discutir congruencias lineales de una variable y sus soluciones. Comenzamos definiendo congruencias lineales.

Una congruencia de la forma $ax\equiv b(mod\ m)$ donde $x$ es un entero desconocido se llama congruencia lineal en una variable.

Es importante saber que si $x_0$ es una solución para una congruencia lineal, entonces todos los enteros $x_i$ tales que $x_i\equiv x_0 (mod \ m)$ son soluciones de la congruencia lineal. Observe también que $ax\equiv b (mod\ m)$ es equivalente a una ecuación Diofantina lineal es decir, existe $y$ tal que $ax-my=b$. Ahora probamos teoremas sobre las soluciones de congruencias lineales.

Sean $a,b$ y $m$ enteros tales que $m>0$ y sea $c=(a,m)$. Si $c$ no divide $b$, entonces la congruencia no $ax\equiv b(mod \ m)$ tiene soluciones. Si $c\mid b$, entonces $$ax\equiv b(mod \ m)$$ tiene exactamente $c$ incongruentes soluciones modulo $m$.

Como mencionamos anteriormente, $ax\equiv b(mod \ m)$ es equivalente a $ax-my=b$. Por el Teorema 19 sobre ecuaciones diofantinas, sabemos que si $c$ no divide $b$, entonces la ecuación, no $ax-my=b$ tiene soluciones. Observe también que si $c\mid b$, entonces hay infinitamente muchas soluciones cuya variable $x$ viene dada por $$x=x_0+(m/c)t$$ Así los valores anteriores de $x$ son soluciones de la congruencia $ax\equiv b(mod \ m)$. Ahora tenemos que determinar el número de soluciones incongruentes que tenemos. Supongamos que dos soluciones son congruentes, es decir $$x_0+(m/c)t_1\equiv x_0+(m/c)t_2(mod \ m).$$ Así obtenemos $$(m/c)t_1\equiv (m/c)t_2(mod \ m).$$ Ahora notamos eso $(m,m/c)=m/c$ y $$t_1\equiv t_2(mod \ c).$$ así obtenemos un conjunto de soluciones incongruentes dadas por $x=x_0+(m/c)t$, donde $t$ se toma modulo $c$.

Observe que si $c=(a,m)=1$, entonces hay una solución única módulo m para la ecuación $ax\equiv b(mod \ m)$.

Encontremos todas las soluciones de la congruencia $3x\equiv 12 (mod \ 6)$. Observe que $(3,6)=3$ y $3\mid 12$. Así hay tres soluciones incongruentes módulo $6$. Utilizamos el algoritmo de Euclides para encontrar la solución de la ecuación $3x-6y=12$ como se describe en el capítulo 2. Como resultado, obtenemos $x_0=6$. Así las tres soluciones incongruentes están dadas por $x_1=6(mod \ 6)$, $x_1=6+2=2(mod \ 6)$ y $x_2=6+4=4(mod \ 6)$.

Como mencionamos anteriormente en la observación 2, la congruencia $ax\equiv b(mod \ m)$ tiene una solución única si $(a,m)=1$. Esto nos permitirá hablar de inversos modulares.

Una solución para la congruencia $ax\equiv 1 (mod\ m)$ para $(a,m)=1$ se llama el inverso modular de $a$ módulo m. Denotamos tal solución por $\bar{a}$.

El inverso modular de 7 módulo 48 es 7. Observe que una solución para $7x\equiv 1(mod \ 48)$ es $x\equiv 7 (mod \ 48)$.

**Ejercicios**

1. Encuentra todas las soluciones de $3x\equiv 6(mod \ 9)$.

2. Encuentra todas las soluciones de $3x\equiv 2(mod \ 7)$.

3. Encuentra un módulo inverso 13 de 2 y de 11.

4. Mostrar que si $\bar{a}$ es la inversa de $a$ módulo $m$ y $\bar{b}$ es la inversa de $b$ módulo $m$, entonces $\bar{a}\bar{b}$ es la inversa de $ab$ módulo $m$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 3.04 El teorema chino del resto

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias/3.04%3A_El_teorema_del_resto_chino>

En esta sección, se discute la solución de un sistema de congruencias que tiene diferentes módulos. Un ejemplo de este tipo de sistemas es el siguiente; encontrar un número que deja un resto de 1 cuando se divide por 2, un resto de 2 cuando se divide por tres y un resto de 3 cuando se divide por 5. Este tipo de preguntas pueden traducirse al lenguaje de las congruencias. Como resultado, en este capítulo, presentamos una manera sistemática de resolver este sistema de congruencias.

El sistema de congruencias

$$\begin{aligned} && x\equiv b_1(mod \ n_1),\\&&x\equiv b_2(mod \ n_2),\\&&.\\&&.\\&&.\\&& x\equiv b_t(mod \ n_t),\end{aligned}$$

tiene un módulo de solución único $N=n_1n_2...n_t$ si $n_1,n_2,...,n_t$ son números enteros positivos primos relativamente por pares.

Vamos $N_k=N/n_k$. Ya que $(n_i,n_j)=1$ para todos $i\neq j$, entonces $(N_k,n_k)=1$. De ahí que por el Teorema 26, podemos encontrar una inversa $y_k$ de $N_k$ módulo $n_k$ tal que $N_ky_k\equiv 1(mod \ n_k)$. Considerar ahora

$$x=\sum_{i=1}^tb_iN_iy_i$$

Ya que $$N_j\equiv 0(mod \ n_k) \ \ \mbox{for all} \ \ j\neq k,$$ así vemos eso $$x\equiv b_kN_ky_k(mod \ n_k).$$ También notamos eso $N_ky_k\equiv 1(mod \ n_k)$. De ahí $x$ que sea una solución al sistema de t congruencias. Tenemos que demostrar ahora que dos soluciones cualesquiera son congruentes módulo $N$. Supongamos ahora que tiene dos soluciones $x_0,x_1$ al sistema de congruencias. Entonces $$x_0\equiv x_1(mod \ n_k)$$ para todos $1\leq k\leq t$. Así por el Teorema 23, vemos que $$x_0\equiv x_1(mod \ N).$$ Así la solución del sistema es único módulo $N$.

Presentamos ahora un ejemplo que mostrará cómo se utiliza el teorema chino del resto para determinar la solución de un sistema dado de congruencias.

> **Ejemplo\(\PageIndex{1}\):.** Resuelve el sistema $$\begin{aligned} && x\equiv 1(mod \ 2)\\&& x\equiv 2(mod \ 3)\\&& x\equiv 3(mod \ 5).\end{aligned}$$ que tenemos $N=2.3.5=30$. También $$N_1=30/2=15, N_2=30/3=10 \mbox{and} \ \ N_3=30/5=6.$$ Así que tenemos que resolver ahora $15y_1\equiv 1(mod \ 2)$. Así $$y_1\equiv 1(mod \ 2).$$ De la misma manera, encontramos que $$y_2\equiv 1(mod \ 3) \mbox{and} \ \ y_3\equiv 1(mod \ 5).$$ Como resultado, obtenemos $$x\equiv 1.15.1+2.10.1+3.6.1\equiv 53\equiv 23 (mod \ 30).$$

**Ejercicios**

1. Encuentra un número entero que deja un resto de 2 cuando se divide por 3 o 5, pero que es divisible por 4.

2. Encuentra todos los enteros que dejan un resto de 4 cuando se divide por 11 y deja un resto de 3 cuando se divide por 17.

3. Encuentra todos los enteros que dejan un resto de 1 cuando se divide por 2, un resto de 2 cuando se divide por 3 y un resto de 3 cuando se divide por 5.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 3.05 Teoremas de Fermat, Euler y Wilson

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/03%3A_Congruencias/3.05%3A_Teoremas_de_Fermat%2C_Euler_y_Wilson>

En esta sección presentamos tres aplicaciones de congruencias. El primer teorema es el teorema de Wilson que afirma que $(p-1)!+1$ es divisible por $p$, para $p$ primo. A continuación, presentamos el teorema de Fermat, también conocido como pequeño teorema de Fermat que lo establece $a^p$ y $a$ tienen los mismos restos cuando se dividen por $p$ dónde $p \nmid a$. Finalmente presentamos el teorema de Euler que es una generalización del teorema de Fermat y establece que para cualquier entero positivo $m$ que sea relativamente primo a un entero $a$,

$$a^{\phi(m)}\equiv 1(mod \ m)$$

donde $\phi$ está la $\phi$ función -de Euler. Comenzamos probando un teorema sobre la inversa de enteros módulo primos.

> **Teorema.** $p$ Sea primo. Un entero positivo $m$ es su propio módulo inverso $p$ si y solo si $p$ divide $m+1$ o $p$ divide $m-1$.

Supongamos que $m$ es su propio inverso. Así pues, de $$m.m\equiv 1(mod \ p).$$ ahí $p\mid m^2-1$. Como consecuencia de ello,

$$p\mid (m-1) \mbox{or} \ \ p\mid (m+1).$$ Lo conseguimos $m\equiv 1(mod\ p)$ o $m\equiv -1 (mod \ p)$.

Por el contrario, supongamos que

$$m\equiv 1(mod\ p) \mbox{or} \ \ m\equiv -1 (mod \ p).$$

Así

$$m^2\equiv 1(mod \ p).$$

> **Teorema de Wilson.** Si $p$ es un número primo, entonces $p$ divide $(p-1)!+1$.

Cuando $p=2$, la congruencia se sostiene. Ahora sea $p>2$. Usando el Teorema 26, vemos que para cada uno $1\leq m\leq p$, hay una inversa $1\leq \bar{m}\leq p$ tal que $m\bar{m}\equiv 1(mod \ p)$. Así, por el Teorema 28, vemos que los dos únicos enteros que tienen sus propios inversos son $1$ y $p-1$. De ahí que después de acoplar los enteros de 2 a $p-2$ cada uno con su inversa, obtenemos $$2.3.....(p-2)\equiv 1(mod \ p).$$ Así obtenemos $$1.2.3.....(p-2)(p-1)\equiv (p-1)(mod \ p)$$ Como resultado, tenemos $(p-1)!\equiv -1(mod \ p)$.

Obsérvese también que lo contrario del teorema de Wilson también sostiene. Lo contrario nos dice si un entero es primo o no.

Si $m$ es un entero positivo con $m\geq 2$ tal que $$(m-1)!+1\equiv 0 \ (mod \ m)$$ entonces $m$ es primo.

Supongamos que $m$ tiene un divisor adecuado $c_1$ y $$(m-1)!+1\equiv 0(mod \ m).$$ que $m=c_1c_2$ ahí es donde $1<c_1<m$ y $1<c_2<m$. Así $c_1$ es un divisor de $(m-1)!$. También, ya que $$m\mid ((m-1)!+1),$$ obtenemos $$c_1\mid ((m-1)!+1).$$ Como resultado, por el Teorema 4, obtenemos $$c_1\mid ((m-1)!+1-(m-1)!),$$ lo que da eso $c_1\mid 1$. Esto es una contradicción y por lo tanto $m$ es primo.

Presentamos ahora el Teorema de Fermat o lo que también se conoce como Pequeño Teorema de Fermat. Afirma que el resto de $a^{p-1}$ cuando se divide por un primo $p$ que no divide $a$ es 1. Luego declaramos el teorema de Euler que establece que el resto de $a^{\phi(m)}$ cuando se divide por un entero positivo $m$ que es relativamente primo a $a$ es 1. Demostramos el teorema de Euler sólo porque el teorema de Fermat no es más que un caso especial del teorema de Euler. Esto se debe a que para un número primo $p$, $\phi(p)=p-1$.

> **Teorema de Euler.** Si $m$ es un entero positivo y $a$ es un entero tal que $(a,m)=1$, entonces $$a^{\phi(m)}\equiv 1(mod \ m)$$

Tenga en cuenta que $3^4=81 \equiv 1(mod \ 5)$. También, $2^{\phi(9)}=2^6=64\equiv 1(mod \ 9)$.

Presentamos ahora la prueba del teorema de Euler.

> **Prueba.** Sea $k_1,k_2,...,k_{\phi(m)}$ un módulo de sistema de residuos reducidos $m$. Por Teorema 25, el conjunto $$\{ak_1,ak_2,...,ak_{\phi(m)}\}$$ también forma un módulo de sistema de residuos reducidos $m$. Así
>
> $$ak_1ak_2...ak_{\phi(m)}=a^{\phi(m)}k_1k_2...k_{\phi(m)}\equiv k_1k_2...k_{\phi(m)}(mod \ m).$$
>
> Ahora ya que $(k_i,m)=1$ para todos $1\leq i\leq \phi(m)$, tenemos $(k_1k_2...k_{\phi(m)},m)=1$. De ahí que por el Teorema 22 podamos cancelar el producto de $k$ 's en ambos lados y obtenemos
>
> $$a^{\phi(m)}\equiv 1(mod \ m).$$

Una consecuencia inmediata del teorema de Euler es:

> **Teorema de Fermat.** Si p es un primo y $a$ es un entero positivo con $p\nmid a$, entonces $$a^{p-1}\equiv 1(mod\ p).$$

Presentamos ahora un par de teoremas que son consecuencias directas del teorema de Fermat. El primero afirma el teorema de Fermat de una manera diferente. Dice que el resto de $a^{p}$ cuando se divide por $p$ es lo mismo que el resto de $a$ cuando se divide por $p$. El otro teorema determina la inversa de un $a$ módulo entero $p$ donde $p\nmid a$.

Si $p$ es un número primo y $a$ es un entero positivo, entonces $a^p\equiv a(mod \ p)$.

Si $p\nmid a$, por teorema de Fermat sabemos que $$a^{p-1}\equiv 1(mod \ p).$$ Así, obtenemos $$a^{p}\equiv a(mod \ p).$$ Ahora si $p\mid a$, tenemos

$$a^p\equiv a\equiv 0 (mod \ p).$$

Si $p$ es un número primo y $a$ es un entero tal que $p\nmid a$, entonces $a^{p-2}$ es la inversa de un módulo $p$.

Si $p\nmid a$, entonces el teorema de Fermat dice que $$a^{p-1}\equiv 1(mod\ p).$$ De ahí $$a^{p-2}a\equiv 1(mod\ p).$$ Como resultado, $a^{p-2}$ es la inversa del $a$ módulo $p$.

**Ejercicios**

1. ¡Demuestre que 10! +1 es divisible por 11.

2. ¿Cuál es el resto cuando 5! ¡25! se divide por 31?

3. ¿Cuál es el resto cuando $5^{100}$ se divide por 7?

4. Mostrar que si $p$ es un primo impar, entonces $2(p-3)!\equiv -1(mod \ p)$.

5. Encuentre un módulo de sistema de residuos reducido $2^m$, donde $m$ es un entero positivo.

6. Mostrar que si $a_1,a_2,...,a_{\phi(m)}$ es un módulo de sistema de residuo reducido $m$, donde $m$ es un entero positivo con $m\neq 2$, entonces $a_1+a_2+...+a_{\phi(m)}\equiv 0 (mod \ m)$.

7. Mostrar que si $a$ es un entero tal que no $a$ es divisible por 3 o tal que $a$ es divisible por 9, entonces $a^7\equiv a (mod \ 63)$.

### Colaboradores y Atribuciones

- Template:ContribRaji
