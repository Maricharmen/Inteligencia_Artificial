# Capítulo 5: Raíces Primitivas y Residuos Cuadráticos

> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por LibreTexts Español (https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos). Original en inglés: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji). Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores de la traducción automática por el equipo del proyecto.


## 5.01 El orden de los enteros y las raíces primitivas

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.01%3A_El_orden_de_los_enteros_y_las_ra%C3%ADces_primitivas>

En esta sección, estudiamos el orden de un módulo entero $n$, donde $n$ es positivo. También definimos raíces primitivas y resultados relacionados. El teorema de Euler en el Capítulo 4 establece que si un entero positivo $a$ es relativamente primo a $n$, entonces $a^{\phi(n)}\equiv 1 (mod \ n)$. Así, por el principio de ordenamiento de pozos, hay un número entero menos positivo $x$ que satisface esta congruencia $a^{x}\equiv 1 (mod \ n)$.

Vamos $(a,b)=1$. El entero positivo más pequeño $x$ tal que $a^{x} \equiv 1(mod \ b)$ se llama el orden de $a$ módulo $b$. Denotamos el orden de $a$ módulo $b$ por $ord_ba$.

$ord_72=3$ desde $2^3\equiv 1(mod \ 7)$ mientras $2^1\equiv 2(mod \ 7)$ y $2^2\equiv 4(mod \ 7)$.

Para encontrar todos los enteros $x$ tales que $a^x\equiv 1(mod \ b)$, necesitamos el siguiente teorema.

Si $(a,b)=1$ con $b>0$, entonces el entero positivo $x$ es una solución de la congruencia $a^x\equiv 1(mod \ b)$ si y solo si $ord_ba\mid x$.

Teniendo $ord_ba\mid x$, entonces tenemos eso $x=k.ord_ba$ para algún entero positivo $k$. Así $$a^x=a^{kord_ba}=(a^{ord_ba})^k\equiv 1(mod \ b).$$ Ahora si $a^x\equiv 1(mod \ b)$, usamos el algoritmo de división para escribir $$x=q ord_ba+r, \ \ \ 0\leq r<ord_ba.$$ Así vemos que $$a^x\equiv a^{qord_ba+r}\equiv (a^{ord_ba})^qa^r\equiv a^r (mod \ b).$$ Ahora desde $a^x\equiv 1(mod \ b)$, tenemos $a^r\equiv 1(mod \ b)$. Ya que $ord_ba$, obtenemos $r=0$. Así $x=q.ord_ba$ y por lo tanto $ord_ba\mid x$.

Desde $ord_72=3$, entonces $2^{15}\equiv 1(mod \ 7)$ mientras 10 no es una solución para $2^x\equiv 1 (mod \ 7)$.

Si $(a,b)=1$ con $b>0$, entonces $$a^i\equiv a^j(mod \ b)$$ donde $i$ y $j$ son enteros no negativos, si y solo si $$i\equiv j(mod \ ord_ba)$$

Supongamos que $$i\equiv j(mod \ ord_ba)\ \ \mbox{and}\ \ 0\leq j\leq i.$$ Entonces tenemos $i-j=k.ord_ba$, donde $k$ está un entero positivo. De ahí $$a^i=a^{j+k.ord_ba}=a^j(a^{ord_ba})^k\equiv a^j (mod \ b).$$ Asumir ahora que $a^i\equiv a^j(mod \ b)$ con $i\geq j$. Así tenemos $$a^i\equiv a^ja^{i-j}\equiv a^j(mod \ b)$$ Desde $(a,b)=1$, tenemos $(a^j,b)=1$ y así por Teorema 22, obtenemos $$a^{i-j}\equiv 1(mod \ b).$$ Por teorema 54, obtenemos eso $ord_ba \mid (i-j)$ y de ahí $i\equiv j(mod \ b)$.

Introducimos ahora raíces primitivas y discutimos sus propiedades. Nos interesan los enteros cuyo orden módulo otro entero es $\phi(b)$. En uno de los ejercicios, se pide a uno que demuestre que si $a$ y $b$ son relativamente primos entonces $ord_ba \mid \phi(b)$.

Si $(r,m)=1$ con $m>0$ y si $ord_mr=\phi(m)$ entonces $r$ se llama un módulo raíz primitiva $m$.

Observe que $\phi(7)=6$ por lo tanto no $2$ es un módulo raíz primitivo $7$. Mientras $ord_73=6$ y por lo tanto $3$ es un módulo raíz primitiva $7$.

Si $(r,m)=1$ con $m>0$ y si $r$ es un módulo raíz primitiva $n$, entonces los enteros $\{r^1,r^2,...r^{\phi(m)}\}$ forman un módulo de conjunto de residuos reducido $m$.

Para probar que el conjunto $\{r^1,r^2,...r^{\phi(m)}\}$ forma un módulo de conjunto de residuos reducidos $m$ necesitamos demostrar que cada dos de ellos son relativamente primos y que no hay dos de ellos congruentes módulo $m$. Ya que $(r,m)=1$, se deduce que $(r^n,m)=1$ para todos los enteros positivos $n$. De ahí que todos los poderes de $r$ sean relativamente primos para $m$. Para demostrar que no hay dos potencias en el conjunto anterior son módulo equivalente $m$, supongamos que $$r^i\equiv r^j(mod \ m).$$ Por Teorema 55, vemos que $$i\equiv j(mod \ ord_m\phi(m)).$$ Notemos eso $1\leq i,j\leq \phi(m)$ y por lo tanto $i=j$.

Si $ord_ma=t$ y si $u$ es un entero positivo, entonces $$ord_m(a^u)=t/(t,u).$$

Deja que $$v=ord_m(a^u),\ \ w=(t,u), \ \ t=t_1w \mbox{and}\ \ u=u_1w.$$ Notemos que $(t_1,u_1)=1.$

Porque $t_1=t/(t,u)$, queremos demostrarlo $ord_m(a^u)=t_1$. Para ello, vamos a mostrar eso $(a^{u})^{t_1}\equiv 1(mod \ m)$ y eso si $(a^u)^v\equiv 1(mod \ m)$, entonces $t_1\mid v$. Primero señalar que de $$(a^u)^{t_1}=(a^{u_1w})^{(t/w)}=(a^t)^{u_1}\equiv 1(mod \ m).$$ ahí por el Teorema 54, tenemos $v\mid t_1$. Ahora por otro lado, ya que eso lo $$(a^u)^v=a^{uv}\equiv 1(mod \ m),$$ sabemos $t\mid uv$. De ahí $t_1w\mid u_1wv$ y por lo tanto $t_1\mid u_1v$. Porque $(t_1,u_1)=1$, eso lo vemos $t_1\mid v$. Desde $v\mid t_1$ y $t_1\mid v$, concluimos que $v=t_1=t/w=t/(t,u)$.

Eso lo vemos $ord_73^4=6/(6,4)$ desde $ord_73=6$.

Sea $r$ un módulo raíz primitiva $m$, donde $m$ es un entero positivo, $m>1$. Entonces $r^u$ es un módulo raíz primitivo $m$ si y solo si $(u,\phi(m))=1$.

Por el Teorema 57, vemos que $$ord_mr^u=ord_mr/(u,ord_mr)=\phi(m)/(u,\phi(m)).$$ Así $ord_mr^u=\phi(m)$ y $r^u$ es una raíz primitiva si y sólo si $(u,\phi(m))=1$.

El corolario anterior conduce al siguiente teorema

Si el entero positivo $m$ tiene una raíz primitiva, entonces tiene un total de raíces primitivas $\phi(\phi(m))$ incongruentes.

Sea $r$ un módulo raíz primitiva $m$. Por Teorema 56, vemos que $\{r^1,r^2,...,r^{\phi(m)}\}$ forman un módulo de sistema de residuos reducidos $n$. Por Corolario 1, se sabe que $r^u$ es un módulo raíz primitivo $m$ si y solo si $(u,\phi(m))=1$. Así tenemos exactamente $\phi(\phi(m))$ tales enteros $u$ que son relativamente primos a $\phi(m)$ y por lo tanto hay exactamente raíces $\phi(\phi(m))$ primitivas módulo $m$.

**Ejercicios**

1. Determinar $ord_{13}10$.

2. Determinar $ord_{11}3.$

3. Demostrar que 5 es una raíz primitiva de 6.

4. Demostrar que si $\bar{a}$ es una inversa de $a$ módulo $n$, entonces $ord_na=ord_n\bar{a}$.

5. Mostrar que si $n$ es un entero positivo, y $a$ y $b$ son enteros relativamente primos a $n$ tal que $(ord_na,ord_nb)=1$, entonces $ord_n(ab)=ord_na.ord_nb$.

6. Mostrar que si $a$ es un entero relativamente primo al entero positivo $m$ y $ord_ma=st$, entonces $ord_ma^t=s$.

7. Demuestre que si $a$ y $n$ son relativamente primos con $n>0$, entonces $ord_na \mid \phi(n)$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.02 Raíces primitivas para primos

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.02%3A_Ra%C3%ADces_Primitivas_para_Primes>

En esta sección, mostramos que cada entero tiene una raíz primitiva. Para ello necesitamos introducir congruencia polinomial.

> **Definción: congruencia polinómica.** Sea $f(x)$ un polinomio con coeficientes enteros. Decimos que un entero $a$ es una raíz de $f(x)$ módulo $m$ if $f(a)\equiv 0 (mod\ m)$.

Observe que $x\equiv 3 (mod\ 11)$ es una raíz para $f(x)=2x^2+x+1$ desde entonces $f(3)=22\equiv 0(mod \ 11)$.

Ahora presentamos el teorema de Lagrange para primos. Este es el módulo p, el teorema fundamental del álgebra. Este teorema será una herramienta importante para demostrar que cada primo tiene una raíz primitiva.

> **Teorema de Lagrange.** Sea $$m(x)=b_nx^n+b_{n-1}x^{n-1}+...+b_1x+b_0$$ un polinomio de grado $n, n\geq 1$ con coeficientes enteros y con coeficiente principal $b_n$ no divisible por un primo $p$. Entonces $m(x)$ tiene a lo sumo $n$ distintas raíces incongruentes módulo $p$.

Usando inducción, observe que si $n=1$, entonces tenemos $$m(x)=b_1x+b_0 \ \ \mbox{and} \ \ p \nmid b_1.$$ Una raíz de $m(x)$ es una solución para $b_1x+b_0(mod \ p)$. Desde $p\nmid b_1$ entonces esta congruencia tiene exactamente una solución por el Teorema 26.

Supongamos que el teorema es cierto para polinomios de grado $n-1$, y deja $m(x)$ ser un polinomio de grado $n$ con coeficientes enteros y donde el coeficiente principal no es divisible por $p$. Supongamos ahora que $m(x)$ tiene raíces $n+1$ incongruentes módulo $p$, digamos $x_0,x_1,...,x_{n}$. Así $$m(x_k)\equiv 0(mod \ p)$$ para $0\leq k\leq n$. Así tenemos $$\begin{aligned} m(x)-m(x_0)&=&b_n(x^n-x_0^n)+b_{n-1}(x^{n-1}-x_0^{n-1})+...+b_1(x-x_0) \\ &=& b_n(x-x_0)(x^{n-1}+x^{n-2}x_0+...+xx_0^{n-2}+x_0^{n-1})\\&+& b_{n-1}(x-x_0)(x^{n-2}+x^{n-3}x_0+...+xx_0^{n-3}+x_0^{n-2})+...+b_1(x-c_0)\\&=& (x-x_0)f(x)\end{aligned}$$ donde $f(x)$ es un polinomio de grado $n-1$ con coeficiente principal $b_n$. Observe que desde entonces $m(x_k)\equiv m(x_0)(mod \ p)$, tenemos $$m(x_k)-m(x_0)=(x_k-x_0)f(x_k)\equiv 0(mod \ p).$$ Así $f(x_k)\equiv 0(mod \ p)$ para todos $1\leq k\leq n$ y así $x_1,x_2,...,x_n$ son raíces de $f(x)$. Esto es una contradicción ya que tenemos un polinomio de grado $n-1$ que tiene raíces $n$ distintas.

Ahora utilizamos el Teorema de Lagrange para probar el siguiente resultado.

Considera el primo $p$ y deja que $p-1=kn$ para algún número entero $k$. Entonces $x^n-1$ tiene raíces exactamente $n$ incongruentes módulo $p$.

Ya que $p-1=kn$, tenemos $$\begin{aligned} x^{p-1}-1&=&(x^n-1)(x^{n(k-1)}+x^{n(k-2)}+...+x^n+1) \\&=&(x^n-1)f(x)\end{aligned}$$ el pequeño teorema de By Fermat, sabemos que $x^{p-1}-1$ tiene raíces $p-1$ incongruentes módulo $p$. Además, las raíces de $x^{p-1}-1$ son raíces de $f(x)$ o una raíz de $x^n-1$. Observe que por Teorema de Lagrange, tenemos que $f(x)$ tiene como máximo $p-n-1$ raíces módulo $p$. Así $x^n-1$ tiene al menos $n$ raíces módulo $p$. Pero nuevamente por el Teorema de Lagrange, ya que tenemos que $x^n-1$ tiene como máximo $n$ raíces, así conseguimos que $x^n-1$ tenga raíces exactamente $n$ incongruentes módulo $p$.

Ahora probamos un lema que nos da cuántos enteros incongruentes pueden tener un módulo de orden dado $p$.

Sea $p$ un primo y sea $m$ un entero positivo tal que $p-1=mk$ para algún entero $k$. Entonces $$S(m)=|\{m:0<m<p, \ \ m \in \mathbb{Z} \}|\leq \phi(m).$$

Para cada número entero positivo $m$ dividiendo $p-1$,

Observe que si $S(m)=0$, entonces $S(m)\leq \phi(m)$. Si $S(m)>0$, entonces hay un entero $a$ de orden $m$ modulo $p$. Ya que $ord_pa=m$, entonces $a,a^2,...a^m$ son incongruentes módulo $p$. También cada potencia de $a$ es una raíz de $x^m-1$ módulo $p$ porque $$(a^k)^m=(a^m)^k\equiv 1(mod \ p)$$ para todos los enteros positivos $k$. Por Teorema 60, sabemos que $x^m-1$ tiene raíces exactamente $m$ incongruentes módulo $p$, de manera que cada raíz es congruente con uno de estos poderes de $a$. También sabemos por Teorema 57 que los poderes de $a^k$ con $(k,m)=1$ tienen orden $m$. Hay exactamente $\phi(m)$ tales enteros con $1\leq k \leq m$ y por lo tanto si hay un elemento de orden $m$ modulo $p$, debe haber exactamente $\phi(m)$ tales enteros positivos menores que $p$. De ahí $S(m)\leq \phi(m)$.

En el siguiente teorema, determinamos cuántos enteros incongruentes pueden tener un módulo de orden dado $p$. En realidad mostramos la existencia de raíces primitivas para los números primos.

> **Teorema.** Cada número primo tiene una raíz primitiva.

Sea $p$ un primo y sea $m$ un entero positivo tal que $p-1=mk$ para algún entero $k$. Sea $F(m)$ el número de enteros positivos de orden $m$ módulo $p$ que son menores que $p$. El módulo $p$ de orden de un entero no divisible por $p$ divide $p-1$, se deduce que $$p-1=\sum_{m\mid p-1}F(m).$$ Por Teorema 42, vemos que $$p-1=\sum_{m\mid p-1}\phi(m).$$ Por Lema 1, $F(m)\leq \phi(m)$ cuando $m\mid (p-1)$. Junto con $$\sum_{m\mid p-1}F(m)=\sum_{m\mid p-1}\phi(m)$$ vemos eso $F(m)=\phi(m)$ por cada divisor positivo $m$ de $p-1$. Así concluimos que $F(m)=\phi(m)$. Como resultado, vemos que hay números enteros $p-1$ incongruentes de $p-1$ módulo de orden $p$. Así $p$ tiene raíces $\phi(p-1)$ primitivas.

**Ejercicios**

1. Encuentra las raíces incongruentes módulo 11 de $x^2+2$.

2. Encuentra las raíces incongruentes módulo 11 de $x^4+x^2+1$.

3. Encuentra las raíces incongruentes módulo 13 de $x^3+12$.

4. Encuentra el número de raíces primitivas de 13 y de 47.

5. Encuentra un conjunto completo de raíces primitivas incongruentes de 13.

6. Encuentra un conjunto completo de raíces primitivas incongruentes de 17.

7. Encuentra un conjunto completo de raíces primitivas incongruentes de 19.

8. $r$ Sea una raíz primitiva de $p$ con $p\equiv 1(mod \ 4)$. Demostrar que también $-r$ es una raíz primitiva.

9. Mostrar que si $p$ es un primo y $p\equiv 1(mod \ 4)$, entonces hay un entero $x$ tal que $x^2\equiv -1(mod \ p)$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.03 La existencia de raíces primitivas

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.03%3A_La_existencia_de_ra%C3%ADces_primitivas>

En esta sección, demostramos qué enteros tienen raíces primitivas. Comenzamos mostrando que cada poder de un primo impar tiene una raíz primitiva y para ello comenzamos mostrando que cada cuadrado de un primo impar tiene una raíz primitiva.

Si $p$ es un primo impar con raíz primitiva $r$, entonces uno puede tener cualquiera $r$ o $r+p$ como un módulo raíz primitiva $p^2$.

Observe que ya que $r$ es un módulo raíz primitiva $p$ $m=ord_{p^2}r$, luego $$ord_pr=\phi(p)=p-1.$$ Let, luego $$r^m\equiv 1(mod \ p^2).$$ Así $$r^m\equiv 1(mod \ p).$$ Por Teorema 54, tenemos $$p-1\mid m.$$ Por el Ejercicio 7 de la sección 6.1, $$m\mid \phi(p^2).$$ también tenemos eso También, $\phi(p^2)=p(p-1)$ y así $m$ bien divide $p$ o $p-1$. Y desde $p-1\mid m$ entonces tenemos $$m=p-1 \ \ \mbox{or} \ \ m=p(p-1).$$ If $m=p(p-1)$ y $ord_{p^2}r=\phi(p^2)$ entonces $r$ es un módulo raíz primitivo $p^2$. De lo contrario, tenemos $m=p-1$ y así $$r^{p-1}\equiv 1(mod \ p^2).$$ Let $s=r+p$. Entonces también $s$ es un módulo raíz primitiva $p$. De ahí que sea $ord_{p^2}s$ igual a cualquiera $p-1$ o $p(p-1)$. Eso lo demostraremos $ord_{p^2}s\neq p-1$ para que $ord_{p^2}s=p(p-1)$. Obsérvese que $$\begin{aligned} s^{p-1}=(r+p)^{p-1}&=&r^{p-1}+(p-1)r^{p-2}p+...+p^{p-1}\\&=& r^{p-1}+(p-1)p.r^{p-2}(mod \ p^2).\end{aligned}$$ De ahí $$p^2\mid s^{p-1}-(1-pr^{p-2}.$$ Tenga en cuenta también que si $$p^2 \mid (s^{p-1}-1),$$ entonces $$p^2\mid pr^{p-2}.$$ Así tenemos $$p\mid r^{p-2}$$ lo que es imposible porque $p\nmid r$. Porque $ord_{p^2}s\neq p-1$, podemos concluir que $$ord_{p^2}s=p(p-1)=\phi(p^2).$$ Así, $s=r+p$ es una raíz primitiva de $p^2$.

Observe que 7 tiene 3 como raíz primitiva. $ord_{49}3=6$ O bien $ord_{49}3=42$. Pero desde $3^6\not\equiv 1(mod \ 49)$. De ahí $ord_{49}3=42$. De ahí que 3 sea una raíz primitiva de 49.

Ahora demostramos que cualquier poder de un primo impar tiene una raíz primitiva.

Sea $p$ un primo impar. Entonces cualquier poder de $p$ es una raíz primitiva. Además, si $r$ es un módulo raíz primitivo $p^2$, entonces $r$ es un módulo raíz primitivo $p^m$ para todos los enteros positivos $m$.

Por el Teorema 62, sabemos que cualquier primo $p$ tiene una raíz primitiva $r$ que también es un módulo raíz primitiva $p^2$, así $$\label{1} p^2\nmid (r^{p-1}-1).$$ demostraremos por inducción que $$\label{2} p^m\nmid (r^{p^{m-2}(p-1)}-1)$$ para todos los enteros $m\geq 2$. Una vez que probamos la congruencia anterior, mostramos que también $r$ es un módulo raíz primitivo $p^m$. Vamos $n=ord_{p^m}r$. Por Teorema 54, eso lo sabemos $n\mid \phi(p^m)$. También, eso lo sabemos $\phi(p^m)=p^m(p-1)$. De ahí $n\mid p^m(p-1)$. Por otro lado, porque también $$p^m\mid (r^n- 1),$$ sabemos que $$p\mid (r^n-1).$$ Desde $\phi(p)=p-1$, vemos que por Teorema 54, tenemos $n=l(p-1)$. también $n\mid p^{m-1}(p-1)$, tenemos eso $n=p^s(p-1)$, donde $0 \leq s\leq m-1$. Si $n=p^s(p-1)$ con $s\leq m-2$, entonces $$p^k\mid r^{p^{m-2}(p-1)}-1,$$ que es una contradicción. De ahí $$ord_{p^m}r=\phi(p^m).$$

Demostramos ahora ([2]) por inducción. Supongamos que nuestra afirmación es cierta para todos $m\geq 2$. Entonces $$p^m\nmid (r^{p^{m-2}(p-1)}-1).$$ Porque $(r,p)=1$, eso lo vemos $(r,p^{m-1})=1$. También sabemos por el teorema de Euler que $$p^{m-1}\mid (r^{p^{m-2}(p-1)}-1).$$ Así existe un entero $k$ tal que $$r^{p^{m-2}(p-1)}=1+kp^{m-1}.$$ donde $p\nmid k$ porque $r^{p^{m-2}(p-1)}\not\equiv 1(mod \ p^m)$. Así tenemos ahora $$\begin{aligned} r^{p^{m-1}(p-1)}&=&(1+kp^{m-1})^p\\ &\equiv&1+kp^m(mod \ p^{m+1})\end{aligned}$$ Porque $p\nmid k$, tenemos $$p^{m+1}\nmid (r^{p^{m-1}(p-1)}-1).$$

Dado que 3 es una raíz primitiva de 7, entonces 3 es una raíz primitiva $7^k$ para todos los enteros positivos $k$.

En el siguiente teorema, demostramos que ninguna potencia de 2, que no sea 2 o 4, tiene una raíz primitiva y eso es porque cuando $m$ es un entero impar, $ord_2^km\neq \phi(2^k)$ y esto es porque $2^k\mid (a^{\phi(2^k)/2}-1)$.

Si $m$ es un entero impar, y si $k\geq 3$ es un entero, entonces $$m^{2^{k-2}}\equiv 1(mod \ 2^k).$$

Demostramos el resultado por inducción. Si $m$ es un entero impar, entonces $m=2n+1$ para algún entero $n$. De ahí $$m^2=4n^2+4n+1=4n(n+1)+1.$$ que, de ello se deduce $8\mid (m^2-1)$.

Supongamos ahora que $$2^k\mid (m^{2^{k-2}}-1).$$ Entonces hay un entero $q$ tal que $$m^{2^{k-2}}=1+q.2^{k}.$$ así cuadrando ambos lados, obtenemos $$m^{2^{k-1}}=1+q.2^{k+1}+q^22^{2k}.$$ Así $$2^{k+1}\mid (m^{2^{k-1}}-1).$$

Obsérvese ahora que 2 y 4 tienen raíces primitivas 1 y 3 respectivamente.

Ahora enumeramos el conjunto de enteros que no tienen raíces primitivas.

Si no $m$ es $p^a$ o $2p^a$, entonces $m$ no tiene una raíz primitiva.

Vamos $m=p_1^{s_1}p_2^{s_2}...p_i^{s_i}$. Si $m$ tiene una raíz primitiva $r$ entonces $r$ y $m$ son relativamente primos y $ord_mr=\phi(m)$. También tenemos, tenemos $(r,p^s)=1$ donde $p^s$ está de los primos en la factorización de $m$. Por el teorema de Euler, $$p^s\mid (r^{\phi(p^s)}-1).$$ ahora sea $$L=[\phi(p_1^{s_1}), \phi(p_2^{s_2}),...,\phi(p_i^{s_i})].$$ sepamos $$r^L\equiv 1(mod \ p_k^{s_k})$$ para todos $1\leq k\leq m$. Así, usando el Teorema del Resto Chino, obtenemos $$m\mid (r^L-1),$$ lo que lleva a $ord_mr=\phi(m)\leq L$. Ahora porque $$\phi(m)=\phi(p_1^{s_1})\phi(p_2^{s_2})...\phi(p_n^{s_n})\leq [\phi(p_1^{s_1}),\phi(p_2^{s_2}),...,\phi(p_n^{s_n})].$$ Ahora la desigualdad anterior se mantiene sólo si $$\phi(p_1^{s_1}),\phi(p_2^{s_2}),...,\phi(p_n^{s_n})$$ son relativamente primos. Observe ahora que por el Teorema 41, no $$\phi(p_1^{s_1}),\phi(p_2^{s_2}),...,\phi(p_n^{s_n})$$ son relativamente primos a menos que $m=p^s$ o $m=2p^s$ donde $p$ sea un primo impar y $t$ sea cualquier entero positivo.

Ahora mostramos que todos los enteros de la forma $m=2p^s$ tienen raíces primitivas.

Considera un primo $p\neq 2$ y let $s$ es un entero positivo, entonces $2p^s$ tiene una raíz primitiva. De hecho, si $r$ es un módulo raíz primitiva impar $p^s$, entonces también es un módulo raíz primitivo $2p^s$ pero si $r$ es par, $r+p^s$ es un módulo raíz primitivo $2p^s$.

Si $r$ es un módulo raíz primitiva $p^s$, entonces $$p^s\mid (r^{\phi(p^s)}-1)$$ y ningún exponente positivo menor que $\phi(p^s)$ tiene esta propiedad. Tenga en cuenta también $$\phi(2p^s)=\phi(p^s),$$ que para que $$p^s\mid (r^{\phi(2p^s)}-1).$$

Si $r$ es impar, entonces $$2\mid (r^{\phi(2p^s)}-1).$$ Así por Teorema 56, obtenemos $$2p^s\mid (r^{\phi(2p^s)}-1).$$ Es importante señalar que ninguna potencia menor de $r$ es congruente a 1 módulo $2p^s$. Este poder también sería congruente con 1 módulo $p^s$ contradiciendo que $r$ es una raíz primitiva de $p^s$. De ello se deduce que $r$ es un módulo raíz primitivo $2p^s$.

Mientras que, si $r$ es par, entonces $r+p^s$ es impar. De ahí $$2\mid ((r+p^s)^{\phi(2p^s)}-1).$$

Porque $p^s\mid (r+p^s-r)$, vemos eso $$p^s\mid ((r+p^s)^{\phi(2p^s)}-1).$$ Como resultado, vemos eso $2p^s\mid ((r+p^s)^{\phi(2p^s)}-1)$ y ya que para no menor potencia de $r+p^s$ es congruente a 1 módulo $2p^s$, vemos que $r+p^s$ es un módulo raíz primitivo $2p^s$.

Como resultado, por el Teorema 63, Teorema 65 y Teorema 66, vemos que

El entero positivo $m$ tiene una raíz primitiva si y solo si $n=2,4, p^s$ o $2p^s$

para primo $p\neq 2$ y $s$ es un entero positivo. 

**Ejercicios**

1. ¿Cuál de los siguientes enteros 4, 12, 28, 36, 125 tiene una raíz primitiva?

2. Encuentra una raíz primitiva de 4, 25, 18.

3. Encuentra todas las raíces primitivas módulo 22.

4. Mostrar que hay el mismo número de raíces primitivas módulo $2p ^s$ que hay módulo $p^s$, donde $p$ es un primo impar y $s$ es un entero positivo.

5. Encuentra todas las raíces primitivas módulo 25.

6. Mostrar que el entero $n$ tiene una raíz primitiva si y sólo si las únicas soluciones de la congruencia $x^2\equiv 1(mod n)$ son $x\equiv \pm1 (mod \ n)$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.04 Introducción a los residuos cuadráticos y no residuos

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.04%3A_Introducci%C3%B3n_a_los_residuos_cuadr%C3%A1ticos_y_no_residuos>

La pregunta que tenemos que responder en esta sección es la siguiente. If $p$ es un primo impar y $a$ es un entero relativamente primo a $p$. Es $a$ un módulo cuadrado perfecto $p$.

Sea $m$ un entero positivo. Un entero $a$ es un residuo cuadrático de $m$ if $(a,m)=1$ y la congruencia $x^2\equiv a (mod \ m)$ es solucionable. Si la congruencia no $x^2\equiv a (mod \ m)$ tiene solución, entonces $a$ es un no residuo cuadrático de $m$.

Observe eso $1^2=6^2\equiv 1(mod \ 7)$, $3^2=4^2\equiv 2(mod \ 7)$ y $2^2=5^2\equiv 4(mod \ 7)$. Así $1,2,4$ son residuos cuadráticos módulo 7 mientras que $3,5,6$ son cuadráticos no residuos módulo 7.

Sea $p\neq 2$ un número primo y $a$ es un entero tal que $p\nmid a$. Entonces ya sea un módulo cuadrático no residuo $p$ o $$x^2\equiv a(mod \ p)$$ tiene exactamente dos soluciones incongruentes módulo $p$.

Si $x^2\equiv a(mod \ p)$ tiene una solución, digamos $x=x'$, entonces $-x'$ es una solución también. Observe eso $-x' \not\equiv x'(mod \ p)$ porque entonces $p\mid 2x'$ y por lo tanto $p\nmid x_0$.

Ahora demostramos que no hay más de dos soluciones incongruentes. Supongamos que $x=x'$ y ambas $x=x''$ son soluciones de $x^2\equiv a(mod \ p)$. Entonces tenemos $$(x')^2- (x'')^2=(x'+x'')(x'-x'')\equiv 0(mod \ p).$$ Por lo tanto $$x'\equiv x''(mod \ p)\ \ \mbox{or} \ \ x'\equiv -x''(mod \ p).$$

El siguiente teorema determina el número de enteros que son residuos cuadráticos módulo un primo impar.

Si $p\neq 2$ es un primo, entonces hay exactamente el módulo de residuos $(p-1)/2$ cuadráticos $p$ y el módulo $(p-1)/2$ cuadrático de no residuos $p$ en el conjunto de enteros $1,2...,p-1$.

Para encontrar todos los residuos cuadráticos de $p$ entre todos los enteros $1,2,...,p-1$, determinamos el módulo $p$ de residuo menos positivo de $1^2,2^2,...,(p-1)^2$. Considerando las $p-1$ congruencias y debido a que cada congruencia no tiene solución o bien dos soluciones incongruentes, debe haber exactamente residuos $(p-1)/2$ cuadráticos de $p$ entre $1,2,...,p-1$. Así los restantes son no residuos $(p-1)/2$ cuadráticos de $p$.

**Ejercicios**

1. Encuentra todos los residuos cuadráticos de 3.

2. Encuentra todos los residuos cuadráticos de 13.

3. encontrar todos los residuos cuadráticos de 18.

4. Mostrar que si $p$ es primo y $p\geq 7$, entonces siempre hay dos residuos cuadráticos consecutivos de $p$. Pista: Mostrar que al menos uno de $2,5$ o 10 es un residuo cuadrático de $p$.

5. Mostrar que si $p$ es primo y $p\geq 7$, entonces siempre hay dos residuos cuadráticos de $p$ que difieren en 3.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.05 Símbolo Legendre

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.05%3A_S%C3%ADmbolo_Legendre>

En esta sección, definimos el símbolo Legendre que es una notación asociada a residuos cuadráticos y probamos teoremas relacionados.

> **Definición: Símbolo Legendre.** Sea $p\neq 2$ un primo y $a$ ser un entero tal que $p\nmid a$. El símbolo de Legendre $\left(\frac{a}{p}\right)$ está definido por
>
> $$\left(\frac{a}{p}\right)=\left\{\begin{array}{lcr} \ 1 &\mbox{if a is a quadratic residue of p} \\ \ -1 &\mbox{if a is a quadratic nonresidue of p}. \\ \end{array}\right.$$

Observe que usando el ejemplo anterior, vemos que

$$\begin{aligned} && \left(\frac{1}{7}\right)=\left(\frac{2}{7}\right)=\left(\frac{4}{7}\right)=1\\ && \left(\frac{3}{7}\right)=\left(\frac{5}{7}\right)=\left(\frac{6}{7}\right)=-1\end{aligned}$$

En el siguiente teorema, presentamos una manera de determinar si un entero es un residuo cuadrático de un primo.

> **Criterio de Euler.** Sea $p\neq 2$ un primo y sea $a$ un entero positivo tal que $p\nmid a$. Entonces
>
> $$\left(\frac{a}{p}\right)\equiv a^{\phi(p)/2}(mod \ p).$$

Asumir eso $\left(\frac{a}{p}\right)=1$. Entonces la congruencia $x^2\equiv a(mod \ p)$ tiene una solución digamos $x=x'$. Según el teorema de Fermat, vemos que

$$a^{\phi(p)/2}=((x')^2)^{\phi(p)/2}\equiv 1(mod\ p).$$

Ahora si $\left(\frac{a}{p}\right)=-1$, entonces no $x^2\equiv a(mod \ p)$ es solucionable. Así por el Teorema 26, tenemos que para cada entero k con $(k,p)=1$ hay un entero $l$ tal que $kl\equiv a(mod \ p)$. Observe que $i\neq j$ ya no $x^2\equiv a(mod \ p)$ tiene soluciones. Así podemos acoplar los enteros $1,2,...,p-1$ en $(p-1)/2$ pares, cada uno tiene producto $a$. Multiplicando estos pares juntos, nos enteramos de que

$$(p-1)!\equiv a^{\phi(p)/2}(mod \ p).$$

Usando el teorema de Wilson, obtenemos $$\left(\frac{a}{p}\right)=-1\equiv a^{(p-1)/2}(mod \ p).$$

Sean $p=13$ y $a=3$. Entonces $\left(\frac{3}{13}\right)=-1\equiv 3^{6}(mod \ 13).$

Ahora demostramos algunas propiedades del símbolo de Legendre.

$p\neq 2$ Sea primo. Sean $a$ y $b$ enteros tales que $p\nmid a$, $p\nmid b$ y $p\mid (a-b)$ luego $$\left(\frac{a}{p}\right)=\left(\frac{b}{p}\right).$$

Desde $p\mid (a-b)$ entonces $x^2\equiv a(mod \ p)$ tiene una solución si y sólo si $x^2\equiv b(mod \ p)$ tiene una solución. De ahí $$\left(\frac{a}{p}\right)=\left(\frac{b}{p}\right)$$

$p\neq 2$ Sea primo. Sean $a$ y $b$ enteros tales que $p\nmid a$, $p\nmid b$ entonces $$\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)=\left(\frac{ab}{p}\right)$$

Por criterio de Euler, tenemos $$\left(\frac{a}{p}\right)\equiv a^{\phi(p)/2}(mod \ p)$$ y $$\left(\frac{b}{p}\right)\equiv b^{\phi(p)/2}(mod \ p).$$ Así obtenemos Ahora $$\left(\frac{a}{p}\right)\left(\frac{b}{p}\right) \equiv (ab)^{\phi(p)/2}\equiv \left(\frac{ab}{p}\right)(mod \ p).$$ mostramos cuándo es $-1$ un residuo cuadrático de un primo $p$.

Si $p\neq 2$ es un, entonces $$\left(\frac{-1}{p}\right)=\left\{\begin{array}{lcr} \ 1 &{\mbox{if}\ p\equiv 1(mod \ 4)} \\ \ -1 &{\mbox{if}\ p\equiv -1(mod \ 4)}. \\ \end{array}\right.$$

Por criterio de Euler, sabemos que $$\left(\frac{a}{p}\right)=(-1)^{\phi(p)/2}(mod \ p)$$ si $4\mid (p-1)$, entonces $p=4m+1$ para algún entero $m$ y así obtenemos $$(-1)^{\phi(p)/2}=(-1)^{2m}=1.$$ y si $4\mid (p-3)$, entonces $p=4m+3$ para algún entero $m$ y también obtenemos $$(-1)^{\phi(p)/2}=(-1)^{2m+1}=-1.$$

Ahora determinamos cuándo $2$ es un residuo cuadrático de un primo $p$.

Por cada primo impar $p$ que tenemos

$$\left(\frac{2}{p}\right)=\left\{\begin{array}{lcr} \ 1 &{\mbox{if}\ p\equiv \pm1(mod \ 8)} \\ \ -1 &{\mbox{if}\ p\equiv \pm 3(mod \ 8)}. \\ \end{array}\right.$$

Considera las siguientes $(p-1)/2$ congruencias

$$\begin{aligned} p-1&\equiv& 1(-1)^1 \ \ \ (mod \ p)\\ 2&\equiv& 2(-1)^2 \ \ \ (mod \ p)\\ p-3&\equiv& 3(-1)^3 \ \ \ (mod \ p)\\ 4&\equiv& 4(-1)^4 \ \ \ (mod \ p)\\ &.& \\ &.& \\ &.& \\ r&\equiv& \frac{p-1}{2}(-1)^{(p-1)/2} \ \ \ (mod \ p),\\\end{aligned}$$

donde $r$ está $p-(p-1)/2$ o $(p-1)/2$. Multiplicando todas estas ecuaciones obtenemos,

$$2.4.6...(p-1)\equiv \left(\frac{p-1}{2}\right)!(-1)^{1+2+...+(p-1)/2} \ \ \ (mod \ p).$$

Esto nos da

$$2^{(p-1)/2}\left(\frac{p-1}{2}\right)! \equiv \left(\frac{p-1}{2}\right)!(-1)^{(p^2-1)/8} (mod \ p).$$

Ahora fíjate que $\left(\frac{p-1}{2}\right)!\not\equiv 0(mod \ p)$ y así conseguimos

$$2^{(p-1)/2}\equiv (-1)^{(p^2-1)/8}(mod \ p).$$

Tenga en cuenta también que por criterio de Euler, obtenemos

$$2^{\phi(p)/2}\equiv \left(\frac{2}{p}\right)(mod \ p),$$

y como cada miembro es 1 ó -1 los dos miembros son iguales.

Ahora presentamos un lema importante que determina si un entero es un residuo cuadrático de un primo o no.

> **Lema de Gauss.** Sea $p\neq 2$ un primo y $a$ un número entero relativamente primo a $p$. Si $k$ cuenta el número de residuos menos positivos de los números enteros $a, 2a,...,((p-1)/2)a$ que son mayores que $p/2$, entonces
>
> $$\left(\frac{a}{p}\right)=(-1)^k.$$

Sea $m_1,m_2,...,m_s$ esos enteros mayores que $p/2$ en el conjunto de los residuos menos positivos de los enteros $a, 2a,...,((p-1)/2)a$ y sean $n_1,n_2,...,n_t$ aquellos menores que $p/2$. Ahora demostramos que

$$p-m_1,p-m_2,...,p-m_k,p-n_1,p-n_2,...,p-n_t$$

son precisamente los enteros $$1,2,...,(p-1)/2,$$ en el mismo orden.

Entonces demostraremos que no hay dos enteros de estos son módulo congruente $p$, porque hay exactamente $(p-1)/2$ números en el conjunto, y todos son enteros positivos menores o iguales a $(p-1)/2$. Observe que $m_i\not\equiv m_j (\mod \ p)$ para todos $i\neq j$ y $n_i\not\equiv n_j (\mod \ p)$ para todos $i\neq j$. Si alguna de estas congruencias falla, entonces tendremos eso $r\equiv s(mod \ p)$ asumiendo eso $ra\equiv sa(mod \ p)$. También cualquiera de los enteros $p-m_i$ puede ser congruente con cualquiera $n_i$ de los s. porque si tal congruencia se mantiene, entonces tenemos $ra\equiv p-sa(mod \ p)$, así que eso $ra\equiv -sa(mod \ p)$. Porque $p\nmid a$, esto implica eso $r\equiv -s(mod \ p)$, lo cual es imposible. Concluimos que

$$\prod_{i=1}^k(p-m_i)\prod_{i=1}^tn_i\equiv \left(\frac{p-1}{2}\right)!(mod \ p),$$

lo que implica

$$(-1)^sm_1m_2...(p-m_k)n_1n_2...n_t\equiv \left(\frac{p-1}{2}\right)!(mod \ p),$$

Simplificando, obtenemos

$$m_1m_2...(p-m_k)n_1n_2...n_t\equiv a.2a...((p-1)/2)= a^{(p-1)/2}((p-1)/2)!(mod \ p).$$

Como resultado, tenemos que

$$a^{(p-1)/2}((p-1)/2)!\equiv ((p-1)/2)!(mod \ p)$$

Tenga en cuenta que desde $(p,((p-1)/2)!)=1$, obtenemos

$$(-1)^ka^{(p-1)/2}\equiv 1(mod \ p).$$

Así conseguimos

$$a^{(p-1)/2}\equiv(-1)^k(mod \ p).$$

Utilizando el criterio de Euler, el resultado sigue.

Para encontrar $\left(\frac{5}{13}\right)$ usando el lema de Gauss, calculamos

$$\sum_{i=1}^6[5i/13]=[5/13]+[10/13]+[15/13]+[20/13]+[25/13]+[30/13]=5$$ Así conseguimos $\left(\frac{5}{13}\right)=(-1)^5=-1$.

**Ejercicios**

1. Encuentra todos los residuos cuadráticos de 3

2. Encuentra todos los residuos cuadráticos de 19.

3. Encuentra el valor del símbolo Legendre $\left(\frac{j}{7}\right)$ para $j=1,2,3,4,5,6$.

4. Evaluar el símbolo Legendre $\left(\frac{7}{11}\right)$ utilizando el criterio de Euler.

5. Sean $a$ y $b$ enteros no divisibles por $p$. Mostrar que ya sea uno o los tres de los números enteros $a,b$ y $ab$ son residuos cuadráticos de $p$.

6. Sea $p$ un primo y $a$ ser un residuo cuadrático de $p$. Mostrar que si $p\equiv 1(mod \ 4)$, entonces también $-a$ es un residuo cuadrático de $p$, mientras que si $p\equiv 3(mod \ 4)$, entonces $-a$ es un no residuo cuadrático de $p$.

7. Mostrar que si $p$ es un primo impar y a es un entero no divisible para $p$ entonces $\left(\frac{a^2}{p}\right)=1$.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.06 La Ley de Reciprocidad Cuadrática

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.06%3A_La_Ley_de_Reciprocidad_Cuadr%C3%A1tica>

Dado eso $p$ y $q$ son primos impares. Supongamos que sabemos si $q$ es un residuo cuadrático de $p$ o no. La pregunta que esta sección responderá es si $p$ será un residuo cuadrático de $q$ o no. Antes de exponer la ley de reciprocidad cuadrática, presentaremos un Lema de Eisenstein el cual será utilizado en la prueba de la ley de reciprocidad. El siguiente lema relacionará el símbolo de Legendre con los puntos de celosía de conteo en el triángulo.

> **Lema de Eisenstein.** Si $p\neq 2$ es un primo y $a$ es un entero impar tal que $p\nmid a$, entonces
>
> $$\left(\frac{a}{p}\right)=(-1)^{\sum_{i=1}^{(p-1)/2}[ia/p]}.$$

Considerar los residuos menos positivos de los enteros $a, 2a,...,((p-1)/2)a$; sea $m_1,m_2,...,m_s$ enteros de este conjunto tal que $m_i>p/2$ para todos $i$ y sean $n_1,n_2,...,n_t$ aquellos enteros donde $n_i<p/2$. Usando el algoritmo de división, vemos que $$ia=p[ia/p]+r$$ donde $r$ está uno de los $m_i$ o $n_i$. Al sumar las $(p-1)/2$ ecuaciones, obtenemos

$$\label{qr1} \sum_{i=1}^{(p-1)/2}ia=\sum_{i=1}^{(p-1)/2}p[ia/p]+\sum_{i=1}^sm_i+\sum_{i=1}^tn_i.$$

Como en la prueba del Lema de Gauss, vemos que $$p-m_1,p-m_2,...,p-m_s,p-n_1,p-n_2,...,p-n_t$$ son precisamente los enteros $1,2,...,(p-1)/2$, en el mismo orden. Ahora obtenemos

$$\label{qr2} \sum_{i=1}^{(p-1)/2}i=\sum_{i=1}^s(p-m_i)+\sum_{i=1}^tn_i=ps-\sum_{i=1}^sm_i+\sum_{i=1}^tn_i.$$ Nos restamos $(\ref{qr2})$ de $(\ref{qr1})$ para obtener $$\sum_{i=1}^{(p-1)/2}ia-\sum_{i=1}^{(p-1)/2}i=\sum_{i=1}^{(p-1)/2}p[ia/p]-ps+2\sum_{i=1}^sm_i.$$

Ahora como estamos tomando los siguientes como exponentes para $-1$, basta con mirarlos módulo 2. Así

$$0\equiv \sum_{i=1}^{(p-1)/2}[ia/p]-s(mod \ 2).$$ $$\sum_{i=1}^{(p-1)/2}[ia/p]\equiv s(mod \ 2)$$ Usando el lema de Gauss, obtenemos

$$\left(\frac{a}{p}\right)=(-1)^s=(-1)^{\sum_{i=1}^{(p-1)/2}[ia/p]}.$$

> **La Ley de Reciprocidad Cuadrática.** Sean $p$ y $q$ primos impares distintos. Entonces
>
> $$\left(\frac{p}{q}\right)\left(\frac{q}{p}\right)=(-1)^{\frac{p-1}{2}.\frac{q-1}{2}}$$

Consideramos ahora los pares de enteros también conocidos como puntos de celosía $(x,y)$ con $$1\leq x\leq (p-1)/2 \mbox{and} \ \ 1\leq y\leq (q-1)/2.$$ El número de tales pares es $\frac{p-1}{2}.\frac{q-1}{2}$. Dividimos estos pares en dos grupos dependiendo de los tamaños de $qx$ y $py$. Tenga en cuenta que $qx\neq py$ para todos los pares porque $p$ y $q$ son primos distintos.

Ahora contamos los pares de enteros $(x,y)$ con $$1\leq x\leq (p-1)/2, \ \ 1\leq y\leq (q-1)/2 \mbox{and} \ \ qx>py.$$ Tenga en cuenta que estos pares son precisamente aquellos donde

$$1\leq x\leq (p-1)/2 \mbox{and} \ \ 1\leq y\leq qx/p.$$

Por cada valor fijo de $x$ con $1\leq x\leq (p-1)/2$, hay $[qx/p]$ enteros satisfactorios $1\leq y\leq qx/p$. En consecuencia, el número total de pares con son

$$1\leq x\leq (p-1)/2, \ \ 1\leq y\leq qx/p, \mbox{and} \ \ qx>py$$ es $$\sum_{i=1}^{(p-1)/2}[qi/p].$$

Consideremos ahora el par de enteros $(x,y)$ con

$$1\leq x\leq (p-1)/2, \ \ 1\leq y\leq (q-1)/2, \mbox{and} \ \ qx<py.$$

Del mismo modo, encontramos que el número total de tales pares de enteros es

$$\sum_{i=1}^{(q-1)/2}[pi/q].$$

Sumando los números de pares en estas clases, vemos eso $$\sum_{i=1}^{(p-1)/2}[qi/p]+ \sum_{i=1}^{(q-1)/2}[pi/q]=\frac{p-1}{2}.\frac{q-1}{2},$$ y de ahí usando Lemma 14, obtenemos eso

$$\left(\frac{p}{q}\right)\left(\frac{p}{q}\right)=(-1)^{\frac{p-1}{2}.\frac{q-1}{2}}$$

**Ejercicios**

1. Evaluar $\left(\frac{3}{53}\right)$.

2. Evaluar $\left(\frac{31}{641}\right)$.

3. Usando la ley de la reciprocidad cuadrática, mostrar que si $p$ es un primo impar, entonces $$\left(\frac{3}{p}\right)=\left\{\begin{array}{lcr} \ 1 &{\mbox{if}\ p\equiv \pm1(mod \ 12)} \\ \ -1 &{\mbox{if}\ p\equiv \pm 5(mod \ 12)}. \\ \end{array}\right.$$

4. Mostrar que si $p$ es un primo impar, entonces $$\left(\frac{-3}{p}\right)=\left\{\begin{array}{lcr} \ 1 &{\mbox{if}\ p\equiv 1(mod \ 6)} \\ \ -1 &{\mbox{if}\ p\equiv -1 (mod \ 6)}. \\ \end{array}\right.$$

5. Encuentra una congruencia describiendo todos los primos para los cuales 5 es un residuo cuadrático.

### Colaboradores y Atribuciones

- Template:ContribRaji

## 5.07 Símbolo Jacobi

Fuente: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)/05%3A_Ra%C3%ADces_Primitivas_y_Residuos_Cuadr%C3%A1ticos/5.07%3A_S%C3%ADmbolo_Jacobi>

En esta sección, definimos el símbolo jacobi que es una generalización del símbolo Legendre. El símbolo Legendre se definió en términos de primos, mientras que el símbolo Jacobi se generalizará para cualquier número entero impar y se dará en términos de símbolo de Legendre.

Let $n$ Ser un entero positivo impar con factorización prima

$$n=p_1^{a_1}p_2^{a_2}...p_m^{a_m}$$

y sea $a$ un número entero relativamente primo a $n$, entonces

$$\left(\frac{a}{n}\right)=\prod_{i=1}^m\left(\frac{a}{p_i}\right)^{c_i}.$$

Observe que a partir de la factorización primo de 45, obtenemos que $$\left(\frac{2}{55}\right)=\left(\frac{2}{5}\right)\left(\frac{2}{11}\right)=(-1)(-1)=1$$

Ahora probamos algunas propiedades para el símbolo jacobi que son similares a las propiedades del símbolo Legendre.

> **propiedades en Jacobi symbol.** Sea $n$ un entero positivo impar $a$ y let y $b$ ser enteros tales que $(a,n)=1$ y $(b,n)=1$. Entonces
>
> 1. si $n \mid (a-b)$, entonces $$\left(\frac{a}{n}\right)=\left(\frac{b}{n}\right).$$
>
> 2. $$\left(\frac{ab}{n}\right)=\left(\frac{a}{n}\right)\left(\frac{b}{n}\right).$$

> **Pruebas.** **Comprobante de 1**
>
> Tenga en cuenta que si $p$ está en la factorización prima de $n$, entonces tenemos eso $p\mid (a-b)$. De ahí que por el Teorema 70, obtenemos que
>
> $$\left(\frac{a}{p}\right)=\left(\frac{b}{p}\right).$$
>
> Como resultado, tenemos
>
> $$\left(\frac{a}{n}\right)=\prod_{i=1}^m\left(\frac{a}{p_i}\right)^{c_i}= \prod_{i=1}^{m}\left(\frac{b}{p_i}\right)^{c_i}$$
>
> **Comprobante de 2**
>
> Tenga en cuenta que por Teorema 71, tenemos $\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$ para cualquier primo $p$ que aparezca en la factorización prima de $n$. Como resultado, tenemos
>
> $$\begin{aligned} \left(\frac{ab}{n}\right)&=&\prod_{i=1}^m\left(\frac{ab}{p_i}\right)^{c_i}\\ &=&\prod_{i=1}^m\left(\frac{a}{p_i}\right)^{c_i}\prod_{i=1}^m\left(\frac{b}{p_i}\right)^{c_i} \\&=&\left(\frac{a}{n}\right)\left(\frac{b}{n}\right).\end{aligned}$$

En el siguiente teorema, determinamos $\left(\frac{-1}{n}\right)$ y $\left(\frac{2}{n}\right)$.

> **Nota.** Let $n$ Ser un entero positivo impar. Entonces
>
> 1. $$\left(\frac{-1}{n}\right)=(-1)^{(n-1)/2}.$$
>
> 2. $$\left(\frac{2}{n}\right)=(-1)^{(n^2-1)/8}.$$

> **Pruebas.** **Comprobante de 1**
>
> Si $p$ está en la factorización prima de $n$, entonces por el Corolario 3, vemos eso $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$. Así
>
> $$\begin{aligned} \left(\frac{-1}{n}\right)&=&\prod_{i=1}^m\left(\frac{-1}{p_i}\right)^{c_i}\\ \\ &=& (-1)^{\sum_{i=1}^mc_i(p_i-1)/2}.\end{aligned}$$
>
> Observe que ya que $p_i-1$ es par, tenemos
>
> $$p_i^{a_i}=(1+(p_i-1))^{c_i}\equiv 1+c_i(p_i-1)(mod \ 4)$$
>
> y de ahí obtenemos
>
> $$n=\prod_{i=1}^mp_i^{c_i}\equiv 1+\sum_{i=1}^mc_i(p_i-1)(mod \ 4).$$
>
> Como resultado, tenemos $$(n-1)/2\equiv \sum_{i=1}^mc_i(p_i-1)/2 \ (mod \ 2).$$
>
> **Comprobante de 2**
>
> Si $p$ es un primo, entonces por el Teorema 72 tenemos
>
> $$\left(\frac{2}{p}\right)=(-1)^{(p^2-1)/8}.$$ De ahí $$\left(\frac{2}{n}\right)=(-1)^{\sum_{i=1}^mc_i(p_i^2-1)/8}.$$
>
> Porque $8 \mid p_i^2-1$, vemos de manera similar que
>
> $$(1+(p_i^2-1))^{c_i}\equiv 1+c_i(p_i^2-1)(mod \ 64)$$ y por lo tanto $$n^2\equiv 1+\sum_{i=1}^mc_i(p_i^2-1) (mod \ 64),$$
>
> lo que implica que
>
> $$(n^2-1)/8\equiv \sum_{i=1}^mc_i(p_i^2-1)/8 (mod \ 8).$$

Ahora demostramos que la *ley de reciprocidad* sostiene para el símbolo jacobi.

Let $(a,b)=1$ Ser enteros positivos impares. Entonces

$$\left(\frac{b}{a}\right)\left(\frac{a}{b}\right)=(-1)^{\frac{a-1}{2}.\frac{b-1}{2}}.$$

Observe que desde $a=\prod_{j=1}^mp_i^{c_i}$ y $b=\prod_{i=1}^nq_i^{d_i}$ obtenemos

$$\left(\frac{b}{a}\right)\left(\frac{a}{b}\right)= \prod_{i=1}^n\prod_{j=1}^m\left[\left(\frac{p_j}{q_i}\right)\left(\frac{q_i}{p_j}\right)\right]^{c_jd_i}$$

Por la ley de la reciprocidad cuadrática, obtenemos

$$\left(\frac{b}{a}\right)\left(\frac{a}{b}\right)= (-1)^{\sum_{i=1}^n\sum_{j=1}^mc_j\left(\frac{p_j-1}{2}\right)d_i\left(\frac{q_i-1}{2}\right)}$$

Al igual que en la prueba de la parte 1 del Teorema 75, vemos que

$$\sum_{j=1}^mc_j\left(\frac{p_j-1}{2}\right)\equiv \frac{a-1}{2}(mod \ 2)$$

y

$$\sum_{i=1}^nd_i\left(\frac{q_i-1}{2}\right)\equiv \frac{b-1}{2}(mod \ 2).$$

Así concluimos que

$$\sum_{j=1}^mc_j\left(\frac{p_j-1}{2}\right)\sum_{i=1}^nd_i\left(\frac{q_i-1}{2}\right)\equiv \frac{a-1}{2}.\frac{b-1}{2}(mod \ 2).$$

**Ejercicios**

1. Evaluar $\left(\frac{258}{4520}\right)$.

2. Evaluar $\left(\frac{1008}{2307}\right)$.

3. ¿Para qué enteros positivos $n$ que son relativamente primos a 15 el símbolo jacobi $\left(\frac{15}{n}\right)$ equivale a 1?

4. Let $n$ Ser un entero positivo libre cuadrado impar. Demostrar que hay un entero $a$ tal que $(a,n)=1$ y $\left(\frac{a}{n}\right)=-1$.

### Colaboradores y Atribuciones

- Template:ContribRaji
