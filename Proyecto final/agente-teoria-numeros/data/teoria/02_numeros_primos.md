# Capítulo 2: Números primos

> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por LibreTexts Español (https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos). Original en inglés: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji). Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores de la traducción automática por el equipo del proyecto.


## 2.01 El Tamiz de Eratóstenes

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.01%3A_El_Tamiz_de_Erat%C3%B3stenes>

Un primo es un entero mayor que 1 que solo es divisible por 1 y por sí mismo. Los enteros 2, 3, 5, 7, 11 son números enteros primos. Tenga en cuenta que cualquier entero mayor que 1 que no sea primo se dice que es un número *compuesto*.

### El Tamiz de Eratóstenes

El tamiz de Eratóstenes es un método antiguo para encontrar números primos hasta un entero especificado. Este método fue inventado por el antiguo matemático griego Eratóstenes. Hay varios otros métodos utilizados para determinar si un número es primo o compuesto. Primero presentamos un lema que será necesario en la prueba de varios teoremas.

Cada entero mayor que uno tiene un divisor primo.

Presentamos la prueba de este Lema por contradicción. Supongamos que hay un entero mayor que uno que no tiene divisores primos. Dado que el conjunto de enteros con elementos mayores que uno sin divisores primos no está vacío, entonces por el principio de ordenamiento de pozos hay un entero menos positivo $n$ mayor que uno que no tiene divisores primos. Así $n$ es compuesto ya que $n$ divide $n$. De ahí $$n=ab \mbox{with} \ \ 1<a<n \mbox{and} \ \ 1<b<n.$$ Observe que $a<n$ y como resultado ya que $n$ es mínimo, $a$ debe tener un divisor primo el cual también será un divisor de $n$.

Si $n$ es un entero compuesto, entonces n tiene un factor primo que no excede $\sqrt{n}$.

Ya que $n$ es compuesto, entonces $n=ab$, donde $a$ y $b$ son enteros con $1<a\leq b<n$. Supongamos ahora que $a>\sqrt{n}$, entonces

$$\sqrt{n}<a \leq b$$

y como resultado

$$ab>\sqrt{n}\sqrt{n}=n.$$

Por lo tanto $a\leq \sqrt{n}$. También, por Lema 3, $a$ debe tener un divisor primo $a_1$ que también es un divisor primo de $n$ y por lo tanto este divisor es menor que $a_1 \leq a\leq \sqrt{n}$.

Presentamos ahora el algoritmo del Tamiz de Eratóstenes que se utiliza para determinar números primos hasta un entero dado.

> **El Algoritmo del Tamiz de Eratóstenes.** 1. Escribe una lista de números desde 2 hasta el número más grande que $n$ quieras probar. Tenga en cuenta que cada entero compuesto menor que $n$ debe tener un factor primo menor que $\sqrt{n}$. De ahí que necesites golpear los múltiplos de los primos que son menores que $\sqrt{n}$
>
> 2. Tachar todos los múltiplos de 2 mayores que 2 de la lista. El primer número restante en la lista es un número primo.
>
> 3. Taca todos los múltiplos de este número de la lista.
>
> 4. Repita los pasos anteriores hasta que no se encuentren más múltiplos de los números enteros primos que son menores que $\sqrt{n}$

**Ejercicios**

1. Usa el Tamiz de Eratóstenes para encontrar todos los primos menores a 100.

2. Usa el Tamiz de Eratóstenes para encontrar todos los primos menores a 200.

3. Mostrar que ningún entero de la forma $a^3+1$ es primo excepto para $2=1^3+1$.

4. Demuestre que si $2^n-1$ es primo, entonces $n$ es primo. 

Pista: Usa la identidad $(a^{kl}-1)=(a^{k}-1)(a^{k(l-1)}+a^{k(l-2)}+...+a^k+1)$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.02 La infinitud de los primos

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.02%3A_La_infinitud_de_los_Primes>

Ahora demostramos que hay infinitamente muchos primos. Hay varias formas de probar este resultado. Como ejercicio se da una prueba alternativa a la que aquí se presenta. La prueba que proporcionaremos fue presentada por Euclides en su libro Los Elementos.

Hay infinitamente muchos primos.

Presentamos la prueba por contradicción. Supongamos que hay finitamente muchos primos $p_1, p_2,...,p_n$, donde $n$ es un entero positivo. Considera el entero $Q$ tal que

$$Q=p_1p_2...p_n+1.$$

Por Lema 3, $Q$ tiene por lo menos un divisor primo, digamos $q$. Si demostramos que no $q$ es uno de los primos enumerados entonces obtenemos una contradicción. Supongamos ahora que $q=p_i$ para $1\leq i\leq n$. Así $q$ divide $p_1p_2...p_n$ y como resultado $q$ divide $Q-p_1p_2...p_n$. Por lo tanto $q$ divide 1. Pero esto es imposible ya que no hay primo que divida 1 y como resultado no $q$ es uno de los primos listados.

El siguiente teorema discute las grandes brechas entre primos. Simplemente afirma que hay grandes brechas arbitrarias en la serie de primos y que los primos están espaciados de manera irregular.

Dado cualquier entero positivo $n$, existen enteros compuestos $n$ consecutivos.

Considere la secuencia de números enteros

$$(n+1)!+2, (n+1)!+3,...,(n+1)!+n, (n+1)!+n+1$$

Observe que cada entero en la secuencia anterior es compuesto porque $k$ divide $(n+1)!+k$ if $2\leq k\leq n+1$ por [thm4].

**Ejercicios**

1. Mostrar que el entero $Q_n=n!+1$, donde $n$ es un entero positivo, tiene un divisor primo mayor que $n$. Concluimos que hay infinitamente muchos primos. Observe que este ejercicio es otra prueba de la infinitud de primos.

2. Encuentra los cinco enteros compuestos consecutivos más pequeños.

3. Encuentra un millón de enteros compuestos consecutivos.

4. Demostrar que no hay trillizos primos que no sean 3,5,7.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.03 El teorema fundamental de la aritmética

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.03%3A_El_teorema_fundamental_de_la_aritm%C3%A9tica>

El Teorema Fundamental de la Aritmética es uno de los resultados más importantes de este capítulo. Simplemente dice que cada entero positivo puede escribirse de manera única como un producto de primos. La factorización única es necesaria para establecer gran parte de lo que viene después. Hay sistemas donde la factorización única no logra sostenerse. Muchos de estos ejemplos provienen de la teoría algebraica de números. De hecho, podemos enumerar un ejemplo fácil donde falla la factorización única.

Considera la clase $C$ de enteros pares positivos. Tenga en cuenta que $C$ se cierra bajo multiplicación, lo que significa que el producto de cualquiera de dos elementos en $C$ está nuevamente adentro $C$. Supongamos ahora que el único número que conocemos son los miembros $C$. Entonces tenemos $12=2.6$ es compuesto donde como $14$ es primo ya que no es producto de dos números en $C$. Ahora fíjense que $60=2.30=6.10$ y así la factorización no es única.

Ahora damos ejemplos de la factorización única de enteros.

$99=3\cdot 3\cdot 11=3^2\cdot 11$,

$32=2\cdot 2\cdot 2\cdot 2\cdot 2=2^5$

### El teorema fundamental de la aritmética

Para probar el teorema fundamental de la aritmética, necesitamos probar algunos lemas sobre la divisibilidad.

> **Lema 4.** Si a, b, c son enteros positivos tales que $(a,b)=1$ y $a \mid bc$, entonces $a\mid c$.

Ya que $(a,b)=1$, entonces existen enteros $x,y$ tales que $ax+by=1$. Como resultado, $cax+cby=c$. Observe que desde $a \mid bc$, entonces por el Teorema 4, $a$ divide $cax+cby$ y por lo tanto $a$ divide $c$.

Podemos generalizar el lema anterior como tal: Si $(a_,n_i)=1$ por cada $i=1,2,\cdots,n$ y $a\mid n_1n_2\cdots n_{k+1}$, entonces $a\mid n_{k+1}$. A continuación probamos un caso de esta generalización y lo usamos para probar el teorema fundamental de la aritmética.

> **lemma5.** Si $p$ divide $n_1n_2n_3...n_k$, donde p es un primo y $n_i >0$ para todos $1\leq i\leq k$, entonces hay un entero $j$ con $1\leq j\leq k$ tal que $p \mid n_j$.

Presentamos la prueba de este resultado por inducción. Pues $k=1$, el resultado es trivial. Supongamos ahora que el resultado es cierto para $k$. Considera $n_1n_2...n_{k+1}$ que es divisible por $p$. Observe que ya sea

$$(p,n_1n_2...n_k)=1\ \ \mbox{or} \ \ (p,n_1n_2...n_{k})=p.$$

Ahora si $(p,n_1n_2...n_k)=1$ entonces por Lema 4, $p \mid n_{k+1}$. Ahora si $p\mid n_1n_2...n_k$, entonces por la hipótesis de inducción, existe un entero $i$ tal que $p\mid n_i$.

Ahora declaramos el teorema fundamental de la aritmética y presentamos la prueba usando Lemma 5.

> **Teorema: El teorema fundamental de la aritmética.** Cada entero positivo diferente de 1 se puede escribir únicamente como un producto de primos.

Si $n$ es un número entero primo, entonces $n$ sí mismo se erige como un producto de primos con un solo factor. Si $n$ es compuesto, utilizamos la prueba por contradicción. Supongamos ahora que hay algún entero positivo que no se puede escribir como producto de primos. Sea $n$ el más pequeño tal entero. Sea $n=ab$, con $1<a<n$ y $1<b<n$. Como resultado $a$ y $b$ son productos de primos ya que ambos enteros son menores que $n$. En consecuencia, $n=ab$ es producto de primos, contradiciendo que no lo es. Esto demuestra que cada entero puede escribirse como producto de primos. Ahora demostramos que la representación de un entero positivo como producto de primos es única. Supongamos ahora que hay un entero $n$ con dos factorizaciones diferentes digamos

$$n=p_1p_2...p_s=q_1q_2...q_r$$

donde $p_1,p_2,...p_s,q_1,q_2,...q_r$ estan los primos, $$p_1\leq p_2 \leq p_3\leq...\leq p_s \mbox{and} \ \ q_1 \leq q_2 \leq q_3 \leq... \leq q_r.$$ Cancele todos los primos comunes de las factorizaciones anteriores para obtener

$$p_{j_1}p_{j_2}...p_{j_u}=q_{i_1}q_{i_2}...q_{i_v}$$

Así, todos los primos del lado izquierdo son diferentes de los primos del lado derecho. Dado que cualquier $p_{j_l}$ $(l=1,\cdots,n)$ división $p_{j_1}p_{j_2}...p_{j_u}$, entonces $p_{j_l}$ debe dividir $q_{i_1}q_{i_2}...q_{i_v}$, y por lo tanto por Lema 5, $p_{j_1}$ debe dividir $q_{j_k}$ para algunos $1\leq k \leq v$ lo cual es imposible. De ahí que la representación sea única.

[anotación1] La representación única de un entero positivo $n$ como producto de primos se puede escribir de varias maneras. Presentaremos las representaciones más comunes. Por ejemplo, $n=p_1p_2p_3...p_k$ donde $p_i$ para no $1\leq i\leq k$ son necesariamente distintos. Otro ejemplo sería $$n=p_1^{a_1}p_2^{a_2}p_3^{a_3}...p_j^{a_j}$$ donde todos los $p_i$ son distintos para $1\leq i\leq j$. También se puede escribir un producto formal $$n=\prod_{all\hspace{0.1cm} primos\hspace{0.1cm} p_i}p_i^{\alpha_i},$$ donde todos menos finitamente muchos de los $\alpha_i's$ son 0.

La factorización prima de 120 viene dada por

$120=2\cdot 2\cdot 2\cdot 3\cdot 5=2^3\cdot 3\cdot 5.$

Observe que 120 está escrito de las dos formas descritas en [anotación1].

Sabemos describir en general cómo se puede utilizar la factorización de primos para determinar el mayor divisor común de dos enteros. Let

$$a=p_1^{a_1}p_2^{a_2}...p_n^{a_n} \hspace{0.3cm}\mbox{and} \ \ b=p_1^{b_1}p_2^{b_2}...p_n^{b_n},$$

donde excluimos en estas expansiones cualquier primo $p$ con potencia 0 en ambos $a$ y $b$ (y así algunas de las potencias anteriores pueden ser 0 en una expansión pero no en la otra). Por supuesto, si un primo $p_i$ aparece en $a$ pero no en $b$, entonces $a_i\neq 0$ mientras $b_i=0$, y viceversa. Entonces el mayor divisor común viene dado por

$$(a,b)=p_1^{\min(a_1,b_2)}p_2^{min(a_2,b_2)}...p_n^{\min(a_n,b_n)}$$

donde $\min(n,m)$ es el mínimo de $m$ y $n$.

El siguiente lema es consecuencia del Teorema Fundamental de la Aritmética.

> **Lema.** Let $a$ y $b$ ser números enteros positivos primos relativamente. Entonces si $d$ divide $ab$, existe $d_1$ y $d_2$ tal que $d=d_1d_2$ donde $d_1$ es un divisor de $a$ y $d_2$ es un divisor de $b$. Por el contrario, si $d_1$ y $d_2$ son divisores positivos de $a$ y $b$, respectivamente, entonces $d=d_1d_2$ es un divisor positivo de $ab$.

Sean $d_1=(a,d)$ y $d_2=(b,d)$. Desde $(a,b)=1$ y la escritura $a$ y $b$ en cuanto a su descomposición en primos, es claro que $d=d_1d_2$ y $(d_1,d_2)=1$. Tenga en cuenta que cada potencia de primo en la factorización de $d$ debe aparecer en cualquiera $d_1$ o $d_2$. También deben aparecer los poderes primos en la factorización de $d$ que son poderes primos dividiendo $d_1$ y en los que $a$ deben aparecer los poderes primos en la factorización de $d$ que son poderes primos dividiendo $b$ $d_2$.

Ahora a la inversa, sean $d_1$ y $d_2$ divisores positivos de $a$ y $b$, respectivamente. Entonces $$d=d_1d_2$$ es un divisor de $ab$.

### Más sobre la infinitud de primos

También hay otros teoremas que discuten la infinitud de primos en una progresión aritmética dada. El teorema más famoso sobre primos en progresión aritmética es el teorema de Dirichlet

> **Teorema de Dirichlet.** Dada una progresión aritmética de términos $an+b$, para $n=1, 2,...$, la serie contiene un número infinito de primos si $a$ y $b$ son relativamente primos,

Este resultado había sido conjeturado por Gauss pero primero fue probado por Dirichlet. Dirichlet demostró este teorema usando análisis complejos, pero la prueba es muy desafiante. Como resultado, presentaremos un caso especial de este teorema y demostraremos que hay infinitamente muchos primos en una progresión aritmética dada. Antes de exponer el teorema sobre el caso especial del teorema de Dirichlet, probamos un lema que se utilizará en la prueba del teorema mencionado.

Si $a$ y $b$ son enteros ambos de la forma $4n+1$, entonces su producto $ab$ es de la forma $4n+1$

Vamos $a=4n_1+1$ y $b=4n_2+1$, entonces $$ab=16n_1n_2+4n_1+4n_2+1=4(4n_1n_2+n_1+n_2)+1=4n_3+1,$$ dónde $n_3=4n_1n_2+n_1+n_2$.

Hay infinitamente muchos primos de la forma $4n+3$, donde $n$ es un entero positivo.

Supongamos que hay finitamente muchos primos de la forma $4n+3$, digamos $p_0=3,p_1,p_2,...,p_n$. Deje $$N=4p_1p_2...p_n+3.$$ Notar que cualquier primo impar es de la forma $4n+1$ o $4n+3$. Entonces hay al menos un primo en la factorización prima $N$ de la forma $4n+3$, ya que de lo contrario, por Lemma 7, $N$ estará en la forma $4n+1$. Deseamos demostrar que este primo en la factorización de no $N$ es ninguno de $p_0=3,p_1,p_2,...,p_n$. Observe que si $$3\mid N,$$ entonces $3 \mid (N-3)$ y por lo tanto $$3 \mid 4p_1p_2...p_n$$ que es imposible ya que $p_i\neq 3$ para cada $i$. De ahí que 3 no se divida $N$. Además, los otros primos $p_1,p_2,...,p_n$ no dividen $N$ porque si $p_i \mid N$, entonces $$p_i\mid (N-4p_1p_2...p_n)=3.$$ De ahí que ninguno de los primos $p_0,p_1,p_2,...,p_n$ divide a N. Así hay infinitamente muchos primos de la forma $4n+3$.

**Ejercicios**

1. Encuentra la factorización prima de 32, de 800 y de 289.

2. Encuentra la factorización primo de 221122 y de 9!.

3. Demuestre que todos los poderes de en la factorización prima de un entero $a$ son incluso si y solo si a es un cuadrado perfecto.

4. Demuestre que hay infinitamente muchos primos de la forma $6n+5$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.04 Mínimo Común Múltiple

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.04%3A_M%C3%ADnimo_Com%C3%BAn_M%C3%BAltiple>

Podemos usar la factorización prima para encontrar el múltiplo común más pequeño de dos enteros positivos.

El mínimo común múltiplo (l.c.m.) de dos enteros positivos es el número entero positivo más pequeño que es un múltiplo de ambos.

Denotamos el mínimo común múltiplo de dos enteros $a$ positivos y $b$ por $\langle a,b\rangle$.

$\langle2,8\rangle=8$,

$\langle5,8\rangle=40$

Podemos averiguarlo $\langle a,b\rangle$ una vez que tengamos la factorización principal de $a$ y $b$. Para hacer eso, vamos

$$a=p_1^{a_1}p_2^{a_2}...p_m^{a_n}$$

y

$$b=p_1^{b_1}p_2^{b_2}...p_m^{b_n},$$

donde (como arriba) excluimos cualquier primo con 0 power en ambos $a$ y $b$. Entonces $\langle a,b\rangle=p_1^{\max(a_1,b_1)}p_2^{\max(a_2,b_2)}...p_m^{\max(a_n,b_n)}$, donde $\max(a,b)$ está el máximo de los dos enteros $a$ y $b$. Ahora demostramos un teorema que relaciona el múltiplo menos común de dos enteros positivos con su mayor divisor común. En algunos libros, este teorema se adopta como la definición del múltiplo menos común. Para probar el teorema presentamos un lema

Si a y b son dos números reales, entonces

$$\min(a,b)+\max(a,b)=a+b$$

Asumir sin pérdida de generalidad eso $a\geq b$. Entonces

$$\max(a,b)=a \hspace{0.2cm}\mbox{and} \ \ \min(a,b)=b,$$ y el resultado sigue.

> **Nota.** Sean $a$ y $b$ dos enteros positivos. Entonces
>
> 1. $\langle a,b\rangle\geq 0$;
>
> 2. $\langle a,b \rangle=ab/(a,b)$;
>
> 3. Si $a\mid m$ y $b \mid m$, entonces $\langle a,b \rangle \mid m$

> **Prueba.** De la definición se desprende la prueba de la parte 1.
>
> En cuanto a la parte 2, vamos
>
> $$a=p_1^{a_1}p_2^{a_2}...p_m^{a_n} \mbox{and} \ \ b=p_1^{b_1}p_2^{b_2}...p_m^{b_n}.$$
>
> Observe que desde
>
> $$(a,b)=p_1^{\min(a_1,b_2)}p_2^{\min(a_2,b_2)}...p_n^{\min(a_n,b_n)}$$
>
> y
>
> $$\langle a,b\rangle=p_1^{\max(a_1,b_1)}p_2^{\max(a_2,b_2)}...p_m^{\max(a_n,b_n)},$$ entonces $$\begin{aligned} \langle a,b \rangle(a,b)&=&p_1^{\max(a_1,b_1)}p_2^{\max(a_2,b_2)}...p_m^{\max(a_n,b_n)} p_1^{\min(a_1,b_2)}p_2^{min(a_2,b_2)}...p_n^{\min(a_n,b_n)}\\ &=& p_1^{\max(a_1,b_1)+\min(a_1,b_1)}p_2^{\max(a_2,b_2)+\min(a_2,b_2)}...p_m^{\max(a_n,b_n)+\min(a_n,b_n)}\\&=& p_1^{a_1+b_1}p_2^{a_2+b_2}...p_n^{(a_n+b_n)}\\&=&p_1^{a_1}p_2^{a_2}...p_m^{a_n}p_1^{b_1}p_2^{b_2}...p_m^{b_n}=ab\end{aligned}$$
>
> Tenga en cuenta también que usamos Lema 8 en las ecuaciones anteriores. Para la parte 3, sería un buen ejercicio demostrarlo $ab/(a,b) \mid m$ (Ejercicio 6). Así $\langle a,b \rangle \mid m$.
>
> $\square$

**Ejercicios**

1. Encuentra el múltiplo menos común de 14 y 15.

2. Encuentra el mínimo común múltiplo de 240 y 610.

3. Encuentra el múltiplo menos común y el mayor divisor común de $2^55^67^211$ y $2^35^87^213$.

4. Mostrar que cada múltiplo común de dos enteros positivos $a$ y $b$ es divisible por el mínimo común múltiplo de $a$ y $b$.

5. Mostrar que si $a$ y $b$ son enteros positivos entonces el mayor divisor común de $a$ y $b$ divide su mínimo común múltiplo. Cuando son iguales entre sí el múltiplo menos común y el mayor divisor común.

6. $ab/(a,b) \mid m$ Demuéstralo donde $m=<a,b>$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.05 Ecuaciones Diofantinas Lineales

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.05%3A_Ecuaciones_Diofantinas_Lineales>

En esta sección, discutimos ecuaciones en dos variables llamadas ecuaciones diofantinas. Este tipo de ecuaciones requieren soluciones enteras. El objetivo de esta sección es presentar el conjunto de puntos que determinan la solución a este tipo de ecuaciones. Geométricamente hablando, la ecuación diofantina representa la ecuación de una línea recta. Necesitamos encontrar los puntos cuyas coordenadas son números enteros y por los cuales pasa la línea recta.

Una ecuación lineal de la forma $ax+by=c$ donde $a,b$ y $c$ son enteros se conoce como una ecuación diofantina lineal.

Tenga en cuenta que una solución a la ecuación diofantina lineal $(x_0,y_0)$ requiere $x_0$ y $y_0$ ser enteros. El siguiente teorema describe el caso en el que la ecuación diofantina tiene una solución y cuáles son las soluciones de tales ecuaciones.

La ecuación $ax+by=c$ tiene soluciones enteras si y solo si $d\mid c$ donde $d=(a,b)$. Si la ecuación tiene una solución $x=x_0$ $y=y_0$, entonces hay infinitamente muchas soluciones y las soluciones están dadas por $$x=x_0+(b/d)t \ \ \ \ \ y=y_0-(a/d)t$$ donde $t$ es un entero arbitrario.

Supongamos que la ecuación $ax+by=c$ tiene solución entera $x$ y $y$. Así desde $d\mid a$ y $d\mid b$, entonces $$d\mid (ax+by)=c.$$ Ahora tenemos que demostrar que si $d\mid c$, entonces la ecuación tiene solución integral. Asumir eso $d\mid c$. Por teorema 9, existen enteros $m$ y $n$ tal que $$d=am+bn.$$ Y también existe entero $k$ tal que $$c=dk$$ Ahora ya que $c=ax+by$, tenemos $$c=dk=(ma+nb)k=a(km)+b(nk).$$ De ahí una solución para la ecuación $ax+by=c$ es $$x_0=km \ \ \mbox{and} \ \ y_0=kn.$$ Lo que queda por probar es que tenemos infinitamente muchos soluciones. Vamos $$x=x_0+(b/d)t \ \ \mbox{and} \ \ y=y_0-(a/d)t.$$ Tenemos que demostrar ahora que $x$ y $y$ son soluciones para todos los enteros $t$. Observe que Ahora $$ax+by=a(x_0+(b/d)t)+b(y_0-(a/d)t)=ax_0+by_0=c.$$ mostramos que cada solución para la ecuación $ax+by=c$ es de la forma $$x=x_0+(b/d)t \mbox{and} \ \ y=y_0-(a/d)t.$$ Notar que ya que $ax_0+by_0=c$, tenemos $$a(x-x_0)+b(y-y_0)=0.$$ De ahí $$a(x-x_0)=b(y-y_0).$$ Dividiendo ambos lados por $d$, obtenemos $$a/d(x-x_0)=b/d(y-y_0).$$ Notar eso $(a/d,b/d)=1$ y así obtenemos por Lema 4 eso $a/d\mid y-y_0$. Como resultado, existe un entero $t$ tal que $y=y_0-(a/d)t$. Ahora sustituyendo $y-y_0$ en la ecuación $$a(x-x_0)=b(y-y_0).$$ Obtenemos $$x=x_0+(b/d)t.$$

La ecuación no $3x+6y=7$ tiene solución entera porque $(3,6)=3$ no divide $7$.

Hay infinitamente muchas soluciones enteras para la ecuación $4x+6y=8$ porque $(4,6)=2 \mid 8$. Utilizamos el algoritmo de Euclides para determinar $m$ y $n$ dónde $4m+6n=2$. Resulta que $4(-1)+6(1)=2$. Y también $8=2.4$. Así $x_0=4.(-1)=-4$ y $y_0=4.1=4$ es una solución particular. Las soluciones están dadas por $$x=-4+3t \ \ \ \ \ y=4-2t$$ para todos los enteros $t$.

**Ejercicios**

1. O encuentra todas las soluciones o prueba que no hay soluciones para la ecuación diofantina $21x+7y=147.$

2. O encuentra todas las soluciones o prueba que no hay soluciones para la ecuación diofantina $2x+13y=31.$

3. O encuentra todas las soluciones o prueba que no hay soluciones para la ecuación diofantina $2x+14y=17.$

4. Un tendero ordena manzanas y plátanos a un costo total de 8.4 dólares. Si las manzanas cuestan 25 centavos cada una y los plátanos 5 centavos cada una, cuántos de cada tipo de fruta ordenó.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.06 La función [x]. los símbolos “O”, “o” y “∼”

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.06%3A_La_funci%C3%B3n_%5Bx%5D._los_s%C3%ADmbolos_%E2%80%9CO%E2%80%9D%2C_%E2%80%9Co%E2%80%9D_y_%E2%80%9C%E2%88%BC%E2%80%9D>

Iniciamos esta sección introduciendo una importante función teórica de números. Se procede a definir algunos símbolos convenientes que se utilizarán en relación con el crecimiento y comportamiento de algunas funciones que se definirán en capítulos posteriores.

### La función $[x]$

La función $[x]$ representa el entero más grande que no excede $x$. En otras palabras, de verdad $x$, $[x]$ es el entero único tal que

$$x-1<[x]\leq x<[x]+1.$$

También definimos $((x))$ que es la parte fraccionaria de $x$. En otras palabras $((x))=x-[x]$.

> **Nota.** Ahora enumeramos algunas propiedades de las $[x]$ que se utilizarán en cursos posteriores o más avanzados en teoría de números.
>
> 1. $[x+n]=[x]+n$, si $n$ es un número entero.
>
> 2. $[x]+[y]\leq [x+y]$.
>
> 3. $[x]+[-x]$ es 0 si $x$ es un número entero y -1 en caso contrario.
>
> 4. El número de enteros $m$ para los que $x<m\leq y$ es $[y]-[x]$.
>
> 5. El número de múltiplos de los $m$ cuales no exceden $x$ es $[x/m]$.

Usando la definición de $[x]$, será fácil ver que las propiedades anteriores son consecuencias directas de la definición.

Ahora definimos algunos símbolos que serán utilizados para estimar el crecimiento de las funciones teóricas numéricas. Estos símbolos no serán realmente apreciados en el contexto de este libro pero estos se utilizan a menudo en muchas pruebas analíticas.

### Los símbolos “O” y “o”

Sea $f(x)$ una función positiva y sea $g(x)$ cualquier función. Entonces $O(f(x))$ (pronunciado “big-oh” de $f(x)$) denota la colección de funciones $g(x)$ que exhiben un crecimiento que se limita al de $f(x)$ en algún aspecto. La notación tradicional para afirmar que $g(x)$ pertenece a esta colección es: $$g(x)=O(f(x)).$$ Esto significa que para suficientemente grande $x$,

$$\frac{\mid g(x)\mid }{|f(x)|}<M,$$

aquí $M$ hay algún número positivo.

$\sin (x)=O(x)$, y también $\sin(x)=O(1)$.

Ahora bien, la relación $g(x)=o(f(x))$, pronunciada “peque-oh” de $f(x)$, se utiliza para indicar que $f(x)$ crece mucho más rápido que $g(x)$. Se dice formalmente que

$$\lim_{x\rightarrow \infty}\frac{g(x)}{f(x)}=0.$$

De manera más general, $g(x)=o(f(x))$ en un punto $b$ si

$$\lim_{x\rightarrow b}\frac{g(x)}{f(x)}=0.$$

$\sin(x)=o(x)$ en $\infty$, y $x^k=o(e^x)$ también en $\infty$ para cada constante $k$.

La notación que $f(x)$ es asintóticamente igual a $g(x)$ se denota por $\sim$. Formalmente hablando, decimos que $f(x) \sim g(x)$ si

$$\lim_{x\rightarrow \infty}\frac{f(x)}{g(x)}=1.$$

$[x] \sim x$.

El propósito de introducir estos símbolos es simplificar las expresiones matemáticas complicadas. Algunas expresiones se pueden representar como la parte principal que necesitas más un término restante. El término restante se puede expresar usando las notaciones anteriores. Entonces, cuando necesitas combinar varias expresiones, las partes restantes que involucran estos símbolos se pueden combinar fácilmente. Vamos a exponer ahora algunas propiedades de los símbolos anteriores sin pruebas. Estas propiedades son fáciles de probar usando las definiciones de los símbolos.

1. $O(O(f(x)))=O(f(x))$,

2. $o(o(f(x)))=o(f(x))$.

3. $O(f(x))\pm O(f(x))=O(f(x))$,

4. $o(f(x)\pm o(f(x))=o(f(x))$,

5. $O(f(x))\pm O(g(x))=O(\max(f(x), g(x)))$,

Hay algunas otras propiedades que no mencionamos aquí, propiedades que rara vez se utilizan en pruebas teóricas numéricas.

**Ejercicios**

1. Demostrar las cinco propiedades del $[x]$

2. Demostrar las cinco propiedades de las $o$ anotaciones $O$ y en el Ejemplo 24.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 2.07 Teoremas y Conjeturas que involucran números primos

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/02%3A_N%C3%BAmeros_primos/2.07%3A_Teoremas_y_Conjeturas_que_involucran_n%C3%BAmeros_primos>

Hemos demostrado que hay infinitamente muchos primos. También hemos demostrado que existen grandes brechas arbitrarias entre primos. La pregunta que surge naturalmente aquí es la siguiente: ¿Podemos estimar cuántos primos hay menos que un número dado? El teorema que responde a esta pregunta es el teorema del número primo. Denotamos por $\pi(x)$ el número de primos menor que un número positivo dado $x$. Muchos matemáticos trabajaron en este teorema y conjeturaron muchas estimaciones antes de que Chebyshev finalmente afirmara que la estimación es $x/log x$. El teorema de los números primos fue finalmente probado en 1896 cuando Hadamard y Poussin produjeron pruebas independientes. Antes de afirmar el teorema de números primos, declaramos y probamos un lema que involucra primos que se utilizará en los próximos capítulos.

> **Lema.** $p$ Sea primo y deja $m\in \mathbb{Z^+}$. Entonces el mayor poder de $p$ dividir $m!$ es $$\sum_{i=1}^\infty\left[\frac{m}{p^i}\right]$$

Entre todos los enteros desde 1 hasta $m$, hay exactamente $\left[\frac{m}{p}\right]$ enteros que son divisibles por $p$. Estos son $p,2p,...,\left[\frac{m}{p}\right]p$. De igual manera vemos que hay $\left[\frac{m}{p^i}\right]$ enteros que son divisibles por $p^i$. Como resultado, el mayor poder de $p$ división $m!$ es

$$\sum_{i\geq 1}i\left\{\left[\frac{m}{p^i}\right]-\left[\frac{m}{p^{i+1}}\right]\right\}=\sum_{i\geq 1} \left[\frac{m}{p^i}\right]$$

> **El teorema de los números primos.** Vamos $x>0$ entonces $$\pi(x)\sim x/log x$$

Entonces este teorema dice que no es necesario encontrar todos los primos menos que $x$ para averiguar su número, bastará con evaluar $x/log x$ para grandes $x$ para encontrar una estimación del número de primos. Observe que mencioné que $x$ tiene que ser lo suficientemente grande para poder utilizar esta estimación.

Varios otros teoremas fueron probados concernientes a números primos. muchos grandes matemáticos abordaron problemas que están relacionados con primos. Todavía quedan muchos problemas abiertos de los cuales mencionaremos algunos.

> **Conjetura Twin primo.** Hay infinitamente muchos pares primos $p$ y $p+2$.

> **Conjetura de Goldbach.** Cada entero positivo par mayor que 2 se puede escribir como la suma de dos primos.

> **El\(n^2+1\) Conjecture.** Hay infinitamente muchos primos de la forma $n^2+1$, donde $n$ es un entero positivo.

> **Conjetura de Polignac.** Por cada número par $2n$ hay infinitamente muchos pares de primos consecutivos que difieren en $2n$.

> **Conjetura de Opperman.** ¿Siempre hay un primo entre $n^2$ y $(n+1)^2$ ?

### Colaboradores y Atribuciones

- Template:ContribRaji
