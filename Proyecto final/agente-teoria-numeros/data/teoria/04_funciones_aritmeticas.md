# Capítulo 4: Funciones teóricas de números multiplicativos

> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por LibreTexts Español (https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/04%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos). Original en inglés: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji). Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores de la traducción automática por el equipo del proyecto.


## 4.01 Definiciones y Propiedades

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/04%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos/4.01%3A_Definiciones_y_Propiedades>

Una función aritmética es una función cuyo dominio de definición es el conjunto $\mathbb{N}$ de enteros positivos.

Una función aritmética $f$ se llama multiplicativa si $f(ab)=f(a)f(b)$ para todos $a,b\in\mathbb{N}$ tales que $(a,b)=1$.

Una función aritmética $f$ se llama completamente multiplicativa si $$f(ab)=f(a)f(b)$$ para todos los enteros positivos $a,b$.

La función $f(a)=1$ donde $k$ es una función completamente multiplicativa ya que $$f(ab)=1=f(a)f(b).$$ Observe también que una función completamente multiplicativa es una función multiplicativa pero no de otra manera.

Ahora probamos un teorema sobre las funciones multiplicativas. Nos interesará estudiar las propiedades de las funciones multiplicativas más que las completamente multiplicativas.

Dada una función multiplicativa $f$. $n=\prod_{k=1}^sp_k^{a_k}$ Sea la principal factorización de $n$. Entonces $$f(n)=\prod_{k=1}^sf(p_k^{a_k}).$$

Demostramos este teorema por inducción sobre el número de primos en la factorización de $n$. Supongamos que $n=p_1^{a_1}$. De esta manera el resultado sigue fácilmente. Supongamos ahora que para $$n=\prod_{k=1}^sp_k^{a_k},$$ nosotros tenemos $$f(n)=\prod_{k=1}^sf(p_k^{a_k}).$$ Así que tenemos que probar que si $$n=\prod_{k=1}^{s+1}p_k^{a_k},$$ entonces $$f(n)=\prod_{k=1}^{s+1}f(p_k^{a_k}).$$ Observe que para $$n=\prod_{k=1}^{s+1}p_k^{a_k},$$ nosotros tenemos $(\prod_{k=1}^{s}p_k^{a_k},p_{s+1}^{a_{s+1}})=1$. Así tenemos $$f(n)=f(\prod_{k=1}^{s+1}p_k^{a_k})=f(\prod_{k=1}^{s}p_k^{a_k})f(p_{s+1}^{a_{s+1}})$$ que conseguir que por el paso inductivo da $$f(\prod_{k=1}^{s+1}p_k^{a_k})=f(n)=\prod_{k=1}^{s+1}f(p_k^{a_k}).$$

Del teorema anterior, podemos ver que para evaluar una función multiplicativa en un entero, bastará con conocer el valor de la función en los primos que están en la factorización primo del número.

Ahora definimos funciones sumatorias que representan la suma de los valores de una función dada en los divisores de un número dado.

Sea $f$ una función aritmética. Definir $$F(n)=\sum_{d\mid n}f(d)$$ Entonces $F$ se llama la función sumatoria de $f$.

Esta función determina la suma de los valores de la función aritmética en los divisores de un entero dado.

Si $f(n)$ es una función aritmética, entonces $$F(18)=\sum_{d\mid 18}f(d)=f(1)+f(2)+f(3)+f(6)+f(9)+f(18).$$

Si $f$ es una función multiplicativa, entonces la función sumatoria de $f$ denotada por también $F(n)=\sum_{d\mid n}f(d)$ es multiplicativa.

Tenemos que probarlo $F(mn)=F(m)F(n)$ cuando sea $(m,n)=1$. Tenemos $$F(mn)=\sum_{d\mid mn}f(d).$$ Notice que por Lemma 6, cada divisor de $mn$ puede escribirse únicamente como un producto de divisores relativamente primos $d_1$ de $m$ y $d_2$ de $n$, además el producto de dos divisores cualesquiera de $m$ y $n$ es un divisor de $mn$. Así conseguimos $$F(mn)=\sum_{d_1\mid m, d_2\mid n}f(d_1d_2)$$ Notar que ya que $f$ es multiplicativo, tenemos $$\begin{aligned} F(mn)&=& \sum_{d_1\mid m, d_2\mid n}f(d_1d_2)\\&=&\sum_{d_1\mid m, d_2\mid n}f(d_1)f(d_2)\\&=&\sum_{d_1\mid m}f(d_1)\sum_{d_2\mid n} f(d_2)=F(m)F(n) \end{aligned}$$

**Ejercicios**

1. Determinar si las funciones aritméticas $f(n)=n!$ y $g(n)=n/2$ son completamente multiplicativas o no.

2. Defina la función aritmética $g(n)$ de la siguiente manera. g (n) =1 si $n=1$ y 0 para $n>1$. Demostrar que $g(n)$ es multiplicativo.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 4.02 Funciones teóricas de números multiplicativos

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/04%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos/4.02%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos>

Ahora presentamos varias funciones teóricas de números multiplicativos que jugarán un papel crucial en muchos resultados teóricos numéricos. Comenzamos discutiendo la función phi-function de Euler que se definió en un capítulo anterior. Luego definimos la función de suma de divisores y la función de número de divisores junto con sus propiedades.

### El Euler $\phi$ -Función

Como se definió anteriormente, la $\phi$ función Euler cuenta el número de números enteros más pequeños que y relativamente primos a un entero dado. Primero calculamos el valor de la $phi$ función -en primos y poderes primos.

Si $p$ es primo, entonces $\phi(p)=p-1$. Por el contrario, si $p$ es un entero tal que $\phi(p)=p-1$, entonces $p$ es primo.

La primera parte es obvia ya que cada entero positivo menor que $p$ es relativamente primo a $p$. Por el contrario, supongamos que no $p$ es primo. Entonces $p=1$ o $p$ es un número compuesto. Si $p=1$, entonces $\phi(p)\neq p-1$. Ahora si $p$ es compuesto, entonces $p$ tiene un divisor positivo. Por lo tanto $\phi(p)\neq p-1$. Tenemos una contradicción y por lo tanto $p$ es primo.

Ahora encontramos el valor de $\phi$ at primo powers.

Sea $p$ un primo y $m$ un entero positivo, entonces $\phi(p^m)=p^m-p^{m-1}$.

Tenga en cuenta que todos los enteros que son relativamente primos a $p^m$ y que son menores que $p^m$ son aquellos que no son múltiples de $p$. Esos enteros son $p,2p,3p,...,p^{m-1}p$. Hay $p^{m-1}$ de esos enteros que no son relativamente primos a $p^m$ y que son menores que $p^m$. Por lo tanto $$\phi(p^m)=p^m-p^{m-1}.$$

$\phi(7^3)=7^3-7^2=343-49=294$. También $\phi(2^{10})=2^{10}-2^9=512.$

Ahora demostramos que $\phi$ es una función multiplicativa.

Let $m$ y $n$ ser dos números enteros positivos relativamente primos. Entonces $\phi(mn)=\phi(m)\phi(n)$.

Denotar $\phi(m)$ por $s$ y sea $k_1,k_2,...,k_s$ un módulo de sistema de residuo reducido $m$. De igual manera, denotar $\phi(n)$ por $t$ y sea $k_1',k_2',...,k_t'$ un módulo de sistema de residuo reducido $n$. Observe que si $x$ pertenece a un módulo de sistema de residuos reducidos $mn$, entonces $$(x,m)=(x,n)=1.$$ Así $$x\equiv k_i(mod\ m) \mbox{and} \ \ x\equiv k_j'(mod \ n)$$ para algunos $i,j$. Por el contrario, si $$x\equiv k_i(mod\ m) \mbox{and} \ \ x\equiv k_j'(mod \ n)$$ algunos $i,j$ entonces $(x,mn)=1$ y por lo tanto $x$ pertenece a un módulo de sistema de residuo reducido $mn$. Así, se $mn$ puede obtener un módulo de sistema de residuo reducido determinando todos los $x$ que son congruentes a $k_i$ y $k_j'$ módulo $m$ y $n$ respectivamente. Por el teorema chino del resto, el sistema de ecuaciones $$x\equiv k_i(mod\ m) \mbox{and} \ \ x\equiv k_j'(mod \ n)$$ tiene una solución única. Así diferente $i$ y $j$ dará respuestas diferentes. Por lo tanto $\phi(mn)=st$.

Ahora derivamos una fórmula para $\phi(n)$.

$n=p_1^{a_1}p_2^{a_2}...p_s^{a_s}$ Sea la factorización en primos de $n$. Entonces $$\phi(n)=n\left(1-\frac{1}{p_1}\right)\left(1-\frac{1}{p_2}\right)...\left(1-\frac{1}{p_s}\right).$$

Por el Teorema 37, podemos ver que para todos $1\leq i\leq k$ $$\phi(p_i^{a_i})=p_i^{a_i}-p_i^{a_i-1}=p_i^{a_i}\left(1-\frac{1}{p_i}\right).$$ Así por el Teorema 38, $$\begin{aligned} \phi(n)&=&\phi(p_1^{a_1}p_2^{a_2}...p_s^{a_s})\\&=& \phi(p_1^{a_1})\phi(p_2^{a_2})...\phi(p_s^{a_s})\\&=&p_1^{a_1}\left(1-\frac{1}{p_1}\right) p_2^{a_2}\left(1-\frac{1}{p_2}\right)...p_s^{a_s}\left(1-\frac{1}{p_s}\right)\\&=& p_1^{a_1}p_2^{a_2}...p_k^{a_k}\left(1-\frac{1}{p_1}\right)\left(1-\frac{1}{p_2}\right)... \left(1-\frac{1}{p_s}\right)\\&=& n\left(1-\frac{1}{p_1}\right)\left(1-\frac{1}{p_2}\right)...\left(1-\frac{1}{p_s}\right).\end{aligned}$$

Tenga en cuenta que $$\phi(200)=\phi(2^35^2)=200\left(1-\frac{1}{2}\right)\left(1-\frac{1}{5}\right)=80.$$

Sea $n$ un entero positivo mayor que 2. Entonces $\phi(n)$ es parejo.

Vamos $n=p_1^{a_1}p_2^{a_2}...p_k^{a_k}$. Ya que $\phi$ es multiplicativo, entonces $$\phi(n)=\prod_{j=1}^k\phi(p_j^{a_j}).$$ Así por el Teorema 39, $$\phi(p_j^{a_j})=p_j^{a_j-1-1}(p_j-1).$$ tenemos Vemos entonces $\phi(p_j^{a_j})$ es par si $p_j$ es un primo impar. Observe también que si $p_j=2$, entonces se deduce que $\phi(p_j^{a_j})$ es par. De ahí $\phi(n)$ que sea parejo.

Sea $n$ un entero positivo. Entonces $$\sum_{d\mid n}\phi(d)=n.$$

Dividir los enteros de 1 a $n$ en clases. Poner un entero $m$ en la clase $C_d$ si el mayor divisor común de $m$ y $n$ es $d$. Así, el número de enteros en la $C_d$ clase es el número de enteros positivos $n/d$ que no exceden los que son relativamente primos a n/d Así tenemos $\phi(n/d)$ enteros en $C_d$. Así vemos que $$n=\sum_{d\mid n}\phi(n/d).$$ As $d$ recorre todos los divisores de $n$, también lo hace $n/d$. De ahí $$n=\sum_{d\mid n}\phi(n/d)=\sum_{d\mid n}\phi(d).$$

### La función de suma de divisores

La función de suma de divisores, denotada por $\sigma(n)$, es la suma de todos los divisores positivos de $n$.

$\sigma(12)=1+2+3+4+6+12=28.$

Tenga en cuenta que podemos expresarnos $\sigma(n)$ como $\sigma(n)=\sum_{d\mid n}d$.

Ahora demostramos que $\sigma(n)$ es una función multiplicativa.

La función de suma de divisores $\sigma(n)$ es multiplicativa.

Hemos demostrado en el Teorema 35 que la función sumatoria es multiplicativa una vez $f$ es multiplicativa. Así sea $f(n)=n$ y notemos que $f(n)$ es multiplicativo. En consecuencia, $\sigma(n)$ es multiplicativo.

Una vez que descubrimos que $\sigma(n)$ es multiplicativo, queda por evaluar $\sigma(n)$ a potencias de primos y de ahí podemos derivar una fórmula para sus valores en cualquier entero positivo.

Sea $p$ un primo y sea $n=p_1^{a_1}p_2^{a_2}...p_t^{a_t}$ un entero positivo. Entonces $$\sigma(p^a)=\frac{p^{a+1}-1}{p-1},$$ y como resultado, $$\sigma(n)=\prod_{j=1}^{t}\frac{p_j^{a_j+1}-1}{p_j-1}$$

Observe que los divisores de $p^{a}$ son $1,p,p^2,...,p^a$. Así $$\sigma(p^a)=1+p+p^2+...+p^a=\frac{p^{a+1}-1}{p-1}.$$ donde la suma anterior es la suma de los términos de una progresión geométrica.

Ahora como $\sigma(n)$ es multiplicativo, tenemos $$\begin{aligned} \sigma(n)&=&\sigma(p^{a_1})\sigma(p^{a_2})...\sigma(p^{a_t})\\&=& \frac{p_1^{a_1+1}-1}{p_1-1}.\frac{p_2^{a_2+1}-1}{p_2-1}...\frac{p_t^{a_t+1}-1}{p_t-1}\\ &=&\prod_{j=1}^{t}\frac{p_j^{a_j+1}-1}{p_j-1}\end{aligned}$$

$\sigma(200)=\sigma(2^35^2)=\frac{2^4-1}{2-1}\frac{5^3-1}{5-1}=15.31=465.$

### La función del número de divisores

La función de número de divisores, denotada por $\tau(n)$, es la suma de todos los divisores positivos de $n$.

$\tau(8)=4.$

También podemos expresarnos $\tau(n)$ como $\tau(n)=\sum_{d\mid n}1$.

También podemos probar que $\tau(n)$ es una función multiplicativa.

La función de número de divisores $\tau(n)$ es multiplicativa.

Por Teorema 36, con $f(n)=1$, $\tau(n)$ es multiplicativo.

También encontramos una fórmula que evalúa $\tau(n)$ para cualquier entero $n$.

Sea $p$ un primo y sea $n=p_1^{a_1}p_2^{a_2}...p_t^{a_t}$ un entero positivo. Entonces $$\tau(p^a)=a+1,$$ y como resultado, $$\tau(n)=\prod_{j=1}^{t}(a_j+1).$$

Los divisores de $p^{a}$ como se mencionó anteriormente son $1,p,p^2,...,p^a$. Por lo tanto $$\tau(p^a)=a+1$$

Ahora como $\tau(n)$ es multiplicativo, tenemos $$\begin{aligned} \tau(n)&=&\tau(p^{a_1})\tau(p^{a_2})...\tau(p^{a_t})\\&=& (a_1+1)(a_2+1)...(a_t+1)\\ &=&\prod_{j=1}^{t}(a_j+1).\end{aligned}$$

$\tau(200)=\tau(2^35^2)=(3+1)(2+1)=12$.

**Ejercicios**

1. Encontrar $\phi(256)$ y $\phi(2.3.5.7.11)$.

2. $\phi(5186)=\phi(5187)$ Demuéstralo.

3. Encuentra todos los enteros positivos $n$ tales que $\phi(n)=6$.

4. Mostrar que si $n$ es un entero positivo, entonces $\phi(2n)=\phi(n)$ si $n$ es impar.

5. Mostrar que si $n$ es un entero positivo, entonces $\phi(2n)=2\phi(n)$ si $n$ es par.

6. Mostrar que si $n$ es un entero impar, entonces $\phi(4n)=2\phi(n)$.

7. Encuentra la suma de divisores enteros positivos y el número de divisores enteros positivos de 35

8. Encuentra la suma de divisores enteros positivos y el número de divisores enteros positivos de $2^53^45^37^313$.

9. Qué enteros positivos tienen un número impar de divisores positivos.

10. Qué enteros positivos tienen exactamente dos divisores positivos.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 4.03 La función Möbius y la fórmula de inversión de Möbius

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/04%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos/4.03%3A_La_funci%C3%B3n_Mobius_y_la_f%C3%B3rmula_de_inversi%C3%B3n_de_Mobius>

Comenzamos definiendo la función Möbius que investiga los enteros en términos de su descomposición prima. Luego determinamos la fórmula de inversión de Möbius que determina los valores de la función $f$ a en un entero dado en términos de su función sumatoria.

$\mu(n)=\left\{\begin{array}{lcr} \ 1 \ \ \mbox{if}\ \ n=1;\\ \ (-1)^t \ \ \mbox{if}\ \ n=p_1p_2...p_t \ \ \mbox{where the}\ \ p_i \ \ \mbox{are distinct primos};\\ \ 0 \ \ \mbox{ otherwise}.\\ \end{array}\right.\$

Tenga en cuenta que si $n$ es divisible por un poder de un primo superior a uno entonces $\mu(n)=0$.

En relación con la definición anterior, tenemos lo siguiente

$n$ Se dice que un entero está **libre de cuadrados, si ningún cuadrado lo divide, es decir, si no existe un entero $k$ tal que $k^2\mid n$.**

Es inmediato (probar como ejercicio) que la factorización del número primo de un entero libre de cuadrados contiene solo primos distintos.

Observe que $\mu(1)=1$, $\mu(2)=-1$, $\mu(3)=-1$ y $\mu(4)=0$.

Ahora demostramos que $\mu(n)$ es una función multiplicativa.

La función Möbius $\mu(n)$ es multiplicativa.

Let $m$ y $n$ ser dos números enteros relativamente primos. Tenemos que demostrar que $$\mu(mn)=\mu(m)\mu(n).$$ si $m=n=1$, entonces la igualdad se sostiene. También, sin pérdida de generalidad, si $m=1$, entonces la igualdad también es obvia. Ahora supongamos que $m$ o $n$ es divisible por un poder de primo superior a 1, entonces $$\mu(mn)=0=\mu(m)\mu(n).$$ lo que queda por probar que si $m$ y $n$ son enteros libres de cuadrados dicen $m=p_1p_2...p_s$ dónde $p_1,p_2,...,p_s$ están distintos primos y $n=q_1q_2...q_t$ dónde $q_1,q_2,...,q_t$. Desde $(m,n)=1$, entonces no hay primos comunes en la descomposición de primos entre $m$ y $n$. Así $$\mu(m)=(-1)^s, \mu(n)=(-1)^t \mbox{and} \ \ \mu(mn)=(-1)^{s+t}.$$

En el siguiente teorema, demostramos que la función sumatoria de la función Möbius toma sólo los valores $0$ o $1$.

Sea $F(n)=\sum_{d\mid n}\mu(d)$, entonces $F(n)$ satisface $$F(n)=\left\{\begin{array}{lcr} \ 1 \ \ \mbox{if}\ \ n=1;\\ \ 0 \ \ \mbox{if}\ \ n>1.\\ \end{array}\right.\$$

Para $n=1$, tenemos $F(1)=\mu(1)=1$. Busquemos ahora $\mu(p^k)$ para cualquier entero $k>0$. Observe que $$F(p^k)=\mu(1)+\mu(p)+...+\mu(p^k)=1+(-1)+0+...+0=0$$ Así por el Teorema 36, para cualquier entero que $n=p_1^{a_1}p_2^{a_2}...p_t^{a_t}>1$ tengamos, $$F(n)=F(p_1^{a_1})F(p_2^{a_2})...F(p_t^{a_t})=0$$

Ahora definimos la fórmula de inversión de Möbius. La fórmula de inversión de Möbius expresa los valores de $f$ en términos de su función sumatoria de $f$.

Supongamos que $f$ es una función aritmética y supongamos que $F$ es su función sumatoria, entonces para todos los enteros positivos $n$ tenemos $$f(n)=\sum_{d\mid n}\mu(d)F(n/d).$$

Tenemos $$\begin{aligned} \sum_{d\mid n}\mu(d)F(n/d)&=&\sum_{d\mid n}\mu(d)\sum_{e\mid (n/d)}f(e)\\ &=& \sum_{d\mid n}\sum_{e\mid (n/d)}\mu(d)f(e)\\&=&\sum_{e\mid n}\sum_{d\mid (n/e)}\mu(d)f(e)\\&=&\sum_{e\mid n}f(e)\sum_{d\mid (n/d)}\mu(d)\\\end{aligned}$$ Aviso que $\sum_{d\mid (n/e)}\mu(d)=0$ a menos $n/e=1$ y así $e=n$. Consecuentemente obtenemos $$\sum_{e\mid n}f(e)\sum_{d\mid (n/d)}\mu(d)=f(n).1=f(n).$$

Un buen ejemplo de una fórmula de inversión de Möbius sería la inversión de $\sigma(n)$ y $\tau(n)$. Estas dos funciones son las funciones sumatorias de $f(n)=n$ y $f(n)=1$ respectivamente. Así conseguimos $$n=\sum_{d\mid n}\mu(n/d)\sigma(d)$$ y $$1=\sum_{d\mid n}\mu(n/d)\tau(d).$$

**Ejercicios**

1. Encontrar $\mu(12)$, $\mu(10!)$ y $\mu(105)$.

2. Encuentra el valor de $\mu(n)$ para cada entero $n$ con $100\leq n\leq 110$.

3. Usa la fórmula de inversión de Möbius y la identidad $n=\sum_{d\mid n}\phi(n/d)$ para mostrar que $\phi(p^t)=p^t-p^{t-1}$ donde $p$ es un primo y $t$ es un entero positivo.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 4.04 Números perfectos, Mersenne y Fermat

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/04%3A_Funciones_te%C3%B3ricas_de_n%C3%BAmeros_multiplicativos/4.04%3A_N%C3%BAmeros_perfectos%2C_Mersenne_y_Fermat>

Los enteros con ciertas propiedades fueron estudiados extensamente a lo largo de los siglos. Presentamos algunos ejemplos de tales enteros y probamos teoremas relacionados con estos enteros y sus propiedades.

Comenzamos definiendo números perfectos.

Un entero positivo $n$ se llama un número perfecto if $\sigma(n)=2n$.

En otras palabras, un número perfecto es un entero positivo que es la suma de sus divisores propios.

El primer número perfecto es 6, ya que $\sigma(6)=12$. También puedes ver esto como $6=1+2+3$. El segundo número perfecto es 28, desde $\sigma(28)=56$ o $28=1+2+4+7+14$.

El siguiente teorema nos dice cuáles incluso los enteros positivos son perfectos.

El entero positivo $n$ es un número perfecto par si y solo si $$n=2^{l-1}(2^l-1),$$ donde $l$ es un entero tal que $l\geq 2$ y $2^l-1$ es primo.

Mostramos primero que si $n=2^{l-1}(2^l-1)$ donde $l$ es un entero tal que $l\geq 2$ y $2^l-1$ es primo entonces $n$ es perfecto. Observe que $2^l-1$ es extraño y por lo tanto $(2^{l-1},2^l-1)=1$. También, fíjate que $\sigma$ es una función multiplicativa y así $$\sigma(n)=\sigma(2^{l-1})\sigma(2^l-1).$$ Observe que $\sigma(2^{l-1})=2^l-1$ y desde que $2^l-1$ es primo obtenemos $\sigma(2^l-1)=2^l$. Así $$\sigma(n)=2n.$$ demostramos ahora lo contrario. Supongamos que $n$ es un número perfecto. Let $n=2^rs$, donde $r$ y $s$ son enteros positivos y $s$ es impar. Ya que $(2^r,s)=1$, obtenemos $$\sigma(n)=\sigma(2^r)\sigma(s)=(2^{r+1}-1)\sigma(s).$$ Ya que $n$ es perfecto, obtenemos $$(2^{r+1}-1)\sigma(s)=2^{r+1}s.$$ Notice ahora que $(2^{r+1}-1, 2^{r+1})=1$ y así $2^{r+1}\mid \sigma(s)$. Por lo tanto existe un entero $q$ tal que $\sigma(s)=2^{r+1}q$. Como resultado, tenemos $$(2^{r+1}-1)2^{r+1}q=2^{r+1}s$$ y así conseguimos Así $$(2^{r+1}-1)q=s$$ que lo conseguimos $q\mid s$. Agregamos $q$ a ambos lados de la ecuación anterior y obtenemos $$s+q=(2^{r+1}-1)q+q=2^{r+1}q=\sigma(s).$$ Tenemos que mostrar ahora eso $q=1$. Observe que si $q\neq 1$, entonces $s$ tendrá tres divisores y así $\sigma(s)\geq 1+s+q$. De ahí $q=1$ y como resultado $s=2^{r+1}-1$. También fíjese en eso $\sigma(s)=s+1$. Esto demuestra que $s$ es primo ya que los únicos divisores de $s$ son $1$ y $s$. Como resultado, $$n=2^r(2^{r+1}-1),$$ donde $(2^{r+1}-1)$ es primo.

En el teorema 50, vemos que para determinar incluso números perfectos, necesitamos encontrar primos de la forma $2^l-1$. Aún se desconoce si hay números impares perfectos o no.

Si $2^l-1$ es primo donde $l$ es un entero positivo, entonces $l$ debe ser primo.

Supongamos que $l$ es compuesto, $l=rs$ ahí es donde $1<r<m$ y $1<s<m$. Así después de factorizar, obtenemos ese $$2^m-1=(2^r-1)(2^{r(s-1)}+2^{r(s-2)}+...+2^{r}+1)$$ Aviso que los dos factores anteriores son ambos mayores que 1. Así no $2^m-1$ es primo. Esto es una contradicción.

El teorema anterior motiva la definición de números interesantes llamados números de Mersenne.

Sea $l$ un entero positivo. Un número entero de la forma $M_l=2^l-1$ se llama el número $l$ th Mersenne; si $l$ es primo entonces $M_l=2^l-1$ se llama el $l$ th Mersenne primo.

$M_3=2^3-1=7$ es el tercer primo de Mersenne.

Demostramos un teorema que ayuda a decidir si los números de Mersenne son primos.

Divisores de $M_p=2^p-1$ para primo $p$ es de la forma $2mp+1$, donde $m$ es un entero positivo.

$p_1$ Sea una división primo $M_p=2^p-1$. Por teorema de Fermat, eso lo sabemos $p_1\mid (2^{p_1-1}-1)$. Además, es fácil ver que $$(2^{p}-1,2^{p_1-1}-1)=2^{(p,p_1-1)}-1.$$ Since $p_1$ es un divisor común de $2^p-1$ $2^{p_1-1}-1$ y por lo tanto no relativamente primo. De ahí $(p,p_1-1)=p$. De ahí $p\mid (p_1-1)$ y así existe un entero positivo $k$ tal que $p_1-1=kp$. Ya que $p_1$ es impar, entonces $k$ es par y así $k=2m$. De ahí $$p_1=kp+1=2mp+1.$$ Porque cualquier divisor de $M_p$ es un producto de divisores primos de $M_p$, cada divisor primo de $M_p$ es de la forma $2mp+1$ y el resultado sigue.

$M_{23}=2^{23}-1$ es divisible por $47=46k+1$. Esto lo sabemos por ensayo y error y así mirando todos los primos de la forma $46k+1$ que son menores que $\sqrt{M_{23}}$.

Ahora definimos números de Fermat y probamos algunos teoremas sobre las propiedades de estos números.

Los enteros de la forma $F_n=2^{2^n}+1$ se llaman números Fermat.

Fermat conjeturó que estos enteros son primos pero resultó que esto no es cierto. Observe que $F_0=3$ $F_1=5$, $F_2=17$,, $F_3=257$ y $F_4=65,537$ while $F_5$ es compuesto. Resultó que el $F_5$ es divisible por $641$. Presentamos ahora un par de teoremas sobre las propiedades de estos números.

Para todos los enteros positivos $n$, tenemos $$F_0F_1F_2...F_{n-1}=F_n-2$$

Demostraremos este teorema por inducción. Porque $n=1$, la identidad anterior es cierta. Supongamos que ahora eso $$F_0F_1F_2...F_{n-1}=F_n-2$$ sostiene. Afirmamos que $$F_0F_1F_2...F_{n}=F_{n+1}-2.$$ Notice que $$F_0F_1F_2...F_{n}=(F_n-2)F_n=(2^{2^n}-1)(2^{2^n}+1)=2^{2^{n+1}}-1=F_{n+1}-2.$$

Usando el Teorema 53, demostramos que los números de Fermat son relativamente primos.

Sea $s \neq t$ enteros no negativos. Entonces $(F_s,F_t)=1$.

Asumir sin pérdida de generalidad eso $s<t$. Así por Teorema 52, tenemos $$F_0F_1F_2...F_s...F_{t-1}=F_t-2$$ Supongamos ahora que hay un divisor común $d$ de $F_s$ y $F_t$. así vemos que $d$ divide $$F_t-F_0F_1F_2...F_s...F_{t-1}=2.$$ Así $d=1$ o $d=2$. Pero como $F_t$ es extraño para todos $t$. Tenemos $d=1$. Así $F_s$ y $F_t$ son relativamente primos.

**Ejercicios**

1. Encuentra los seis números más pequeños incluso perfectos.

2. Encuentra el octavo número perfecto.

3. Encuentra un factor de $2^{1001}-1$.

4. Decimos que $n$ es abundante si $\sigma(n)>2n$. Demostrar que si $n=2^{m-1}(2^m-1)$ donde $m$ es un entero positivo tal que $2^m-1$ es compuesto, entonces $n$ es abundante.

5. Demostrar que hay infinitamente muchos incluso números abundantes.

6. Demostrar que hay infinitamente muchos números impares abundantes.

7. Determinar si $M_{11}$ es primo.

8. Determinar si $M_{29}$ es primo.

9. Encuentra todos los primos de la forma $2^{2^n}+5$ donde $n$ es un entero no negativo.

### Colaboradores y Atribuciones

- Template:ContribRaji
