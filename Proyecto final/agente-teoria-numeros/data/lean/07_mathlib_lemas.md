# 07. Lemas de Mathlib para teoría de números

> Apunte propio preparado para el corpus del agente (véase `data/FUENTES.md`).
> Los enunciados están tomados del código fuente de Mathlib (licencia
> Apache 2.0) y las descripciones están redactadas en español para el
> agente. Los nombres de los lemas se comprobaron contra la documentación
> de Mathlib; si un nombre cambia en una versión nueva, la forma de
> comprobarlo es `#check @nombre_del_lema` en Lean.
>
> Convención: `p` y `q` son primos salvo que se diga lo contrario, `n` y
> `m` son naturales cualesquiera, y `φ n` es la notación de `Nat.totient n`.

## 7.01 Números primos

**Definición.** `Nat.Prime p` significa que `p` es primo: `2 ≤ p` y los
únicos divisores de `p` son `1` y `p`.

```lean
theorem Nat.Prime.two_le {p : ℕ} (hp : p.Prime) : 2 ≤ p

theorem Nat.Prime.dvd_mul {p m n : ℕ} (hp : p.Prime) :
    p ∣ m * n ↔ p ∣ m ∨ p ∣ n

theorem Nat.Prime.dvd_of_dvd_pow {p a n : ℕ} (hp : p.Prime)
    (h : p ∣ a ^ n) : p ∣ a

theorem Nat.Prime.eq_one_or_self_of_dvd {p : ℕ} (hp : p.Prime)
    (a : ℕ) (h : a ∣ p) : a = 1 ∨ a = p

theorem Nat.exists_prime_and_dvd {n : ℕ} (hn : n ≠ 1) :
    ∃ p, p.Prime ∧ p ∣ n

theorem Nat.infinite_setOf_prime : Set.Infinite {p | Nat.Prime p}

theorem Nat.exists_infinite_primes (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime
```

`Nat.Prime.dvd_mul` es el lema de Euclides: un primo que divide un
producto divide a uno de los factores. `Nat.exists_prime_and_dvd` dice
que todo `n ≠ 1` tiene un divisor primo, y `Nat.exists_infinite_primes`
es la infinitud de los primos en forma útil: por encima de cualquier
`n` hay un primo.

### Ejercicios

1. Enuncia en Lean que todo número compuesto tiene un factor primo
   menor o igual que su raíz cuadrada. ¿Qué lemas de este apartado usarías?
2. Demuestra con `Nat.Prime.dvd_mul` que si `p` es primo y `p ∣ a ^ 2`
   entonces `p ∣ a`.
3. Busca en Mathlib el lema que dice que un primo es `2` o impar y
   anota su nombre y su enunciado.

## 7.02 Divisibilidad y máximo común divisor

```lean
theorem Nat.dvd_iff_mod_eq_zero (k n : ℕ) : k ∣ n ↔ n % k = 0

theorem Nat.gcd_dvd_left (m n : ℕ) : Nat.gcd m n ∣ m

theorem Nat.gcd_dvd_right (m n : ℕ) : Nat.gcd m n ∣ n

theorem Nat.dvd_gcd {k m n : ℕ} (h1 : k ∣ m) (h2 : k ∣ n) :
    k ∣ Nat.gcd m n

theorem Nat.gcd_mul_lcm (m n : ℕ) : Nat.gcd m n * Nat.lcm m n = m * n

theorem Nat.gcd_eq_gcd_ab (x y : ℕ) :
    (Nat.gcd x y : ℤ) = x * Nat.gcdA x y + y * Nat.gcdB x y
```

**Definición.** `Nat.Coprime m n` significa `Nat.gcd m n = 1`, es decir,
`m` y `n` son coprimos.

```lean
theorem Nat.coprime_iff_gcd_eq_one {m n : ℕ} :
    Nat.Coprime m n ↔ Nat.gcd m n = 1

theorem Nat.Coprime.symm {m n : ℕ} (h : Nat.Coprime m n) :
    Nat.Coprime n m

theorem Nat.Coprime.dvd_of_dvd_mul_left {k m n : ℕ}
    (h : Nat.Coprime k m) (h2 : k ∣ m * n) : k ∣ n

theorem Nat.Coprime.dvd_of_dvd_mul_right {k m n : ℕ}
    (h : Nat.Coprime k n) (h2 : k ∣ m * n) : k ∣ m
```

`Nat.gcd_eq_gcd_ab` es la identidad de Bézout: el máximo común divisor
es combinación lineal de los dos números, con coeficientes enteros
`Nat.gcdA` y `Nat.gcdB` que Lean calcula. Es la versión formal del
algoritmo extendido de Euclides del apunte 01.

### Ejercicios

1. Demuestra que si `d ∣ a` y `d ∣ b` entonces `d ∣ Nat.gcd a b`.
2. Demuestra que si `Nat.Coprime a n` y `a ∣ n * b` entonces `a ∣ b`.
3. Calcula `Nat.gcdA 4147 10672` y `Nat.gcdB 4147 10672` y comprueba
   que dan la identidad de Bézout del apunte 01.

## 7.03 Congruencias y `ZMod`

**Definición.** `a ≡ b [MOD n]`, notación de `Nat.ModEq a b n`,
significa `a % n = b % n`.

```lean
theorem Nat.ModEq.refl (a : ℕ) : a ≡ a [MOD n]

theorem Nat.ModEq.symm {a b : ℕ} (h : a ≡ b [MOD n]) : b ≡ a [MOD n]

theorem Nat.ModEq.trans {a b c : ℕ} (h1 : a ≡ b [MOD n])
    (h2 : b ≡ c [MOD n]) : a ≡ c [MOD n]

theorem Nat.ModEq.add {a b c d : ℕ} (h1 : a ≡ b [MOD n])
    (h2 : c ≡ d [MOD n]) : a + c ≡ b + d [MOD n]

theorem Nat.ModEq.mul {a b c d : ℕ} (h1 : a ≡ b [MOD n])
    (h2 : c ≡ d [MOD n]) : a * c ≡ b * d [MOD n]

theorem Nat.ModEq.pow (d : ℕ) {a b : ℕ} (h : a ≡ b [MOD n]) :
    a ^ d ≡ b ^ d [MOD n]

theorem Nat.modEq_iff_dvd {n a b : ℕ} :
    a ≡ b [MOD n] ↔ (n : ℤ) ∣ (b : ℤ) - a

theorem Nat.modEq_iff_dvd' {n a b : ℕ} (h : a ≤ b) :
    a ≡ b [MOD n] ↔ n ∣ b - a

theorem Nat.mod_modEq (a n : ℕ) : a % n ≡ a [MOD n]

def Nat.chineseRemainder {n m : ℕ} (co : Nat.Coprime n m)
    (a b : ℕ) : { k // k ≡ a [MOD n] ∧ k ≡ b [MOD m] }
```

El puente entre congruencias y el anillo `ZMod n` es el cast:

```lean
theorem ZMod.natCast_eq_natCast_iff (a b n : ℕ) :
    (a : ZMod n) = b ↔ a ≡ b [MOD n]

theorem ZMod.natCast_eq_zero_iff (a b : ℕ) :
    (a : ZMod b) = 0 ↔ b ∣ a
```

`Nat.chineseRemainder` es el teorema chino del resto: si `n` y `m` son
coprimos, el sistema `x ≡ a [MOD n]`, `x ≡ b [MOD m]` siempre tiene
solución. En Mathlib es una definición que construye la solución: devuelve
un subtipo `{ k // … }`, así que `(Nat.chineseRemainder co a b).1` es el
número y `.2` la prueba de las dos congruencias. Cuando `p` es primo, `ZMod p` es un cuerpo, y por eso los
teoremas de Fermat, Euler y Wilson se enuncian con comodidad en `ZMod p`.

### Ejercicios

1. Demuestra que si `a ≡ b [MOD n]` entonces `a ^ 2 ≡ b ^ 2 [MOD n]`
   de dos formas: con `Nat.ModEq.pow` y con `ZMod`.
2. Resuelve en Lean el sistema `x ≡ 2 [MOD 3]`, `x ≡ 1 [MOD 5]` con
   `Nat.chineseRemainder` y comprueba que `x = 32` es solución.
3. Traduce `a ≡ b [MOD n]` a una igualdad en `ZMod n` y viceversa.

## 7.04 Funciones aritméticas

**Definición.** `Nat.totient n`, escrito `φ n`, cuenta los naturales
`1 ≤ k ≤ n` coprimos con `n`. `Nat.factorization n p` cuenta cuántas
veces aparece el primo `p` en la factorización de `n`.

```lean
theorem Nat.totient_prime {p : ℕ} (hp : p.Prime) : p.totient = p - 1

theorem Nat.totient_mul {m n : ℕ} (h : Nat.Coprime m n) :
    (m * n).totient = m.totient * n.totient

theorem Nat.sum_totient (n : ℕ) : ∑ d ∈ n.divisors, d.totient = n

theorem Nat.factorization_mul {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    (a * b).factorization = a.factorization + b.factorization

theorem Nat.Prime.factorization_pos_of_dvd {p n : ℕ} (hp : p.Prime)
    (hn : n ≠ 0) (h : p ∣ n) : 0 < n.factorization p
```

**Definición.** Una función aritmética `f` es multiplicativa
(`ArithmeticFunction.IsMultiplicative f`) si `f 1 = 1` y
`f (m * n) = f m * f n` cuando `m` y `n` son coprimos.

```lean
theorem ArithmeticFunction.isMultiplicative_totient :
    ArithmeticFunction.IsMultiplicative ArithmeticFunction.totient

theorem ArithmeticFunction.isMultiplicative_moebius :
    ArithmeticFunction.IsMultiplicative ArithmeticFunction.moebius
```

`Nat.totient_mul` es el caso particular de la multiplicatividad de `φ`
del apunte 04, y `Nat.sum_totient` es la identidad
`∑_{d∣n} φ(d) = n` de ese mismo apunte.

### Ejercicios

1. Calcula `Nat.totient 360` en Lean y comprueba que es `96`
   usando la factorización `360 = 2 ^ 3 * 3 ^ 2 * 5`.
2. Enuncia en Lean que la función `σ` (suma de divisores) es
   multiplicativa. ¿Qué lema de Mathlib lo dice?
3. Demuestra que si `p` es primo y `p ∣ n` entonces
   `0 < n.factorization p`.

## 7.05 Fermat, Euler y Wilson

```lean
theorem Nat.ModEq.pow_totient {x n : ℕ} (h : Nat.Coprime x n) :
    x ^ φ n ≡ 1 [MOD n]

theorem ZMod.pow_totient {n : ℕ} (a : (ZMod n)ˣ) : a ^ φ n = 1

theorem Nat.ModEq.pow_card_sub_one_eq_one {p : ℕ} (hp : p.Prime)
    {n : ℕ} (hpn : n.Coprime p) : n ^ (p - 1) ≡ 1 [MOD p]

theorem ZMod.pow_card_sub_one_eq_one {p : ℕ} [Fact p.Prime]
    {a : ZMod p} (ha : a ≠ 0) : a ^ (p - 1) = 1

theorem ZMod.wilsons_lemma (p : ℕ) [Fact p.Prime] :
    ((p - 1)! : ZMod p) = -1

theorem Nat.prime_iff_fac_equiv_neg_one {n : ℕ} (h : n ≠ 1) :
    n.Prime ↔ ((n - 1)! : ZMod n) = -1

theorem ZMod.half_factorial_sq_eq_neg_one {p : ℕ} [Fact p.Prime]
    (hp : p % 4 ≠ 3) : (((p - 1) / 2)! : ZMod p) ^ 2 = -1
```

`Nat.ModEq.pow_totient` es el teorema de Euler (teorema de Fermat-Euler)
y `Nat.ModEq.pow_card_sub_one_eq_one` es el teorema pequeño de Fermat
en forma de congruencia; `ZMod.pow_card_sub_one_eq_one` es la misma
idea en `ZMod p`. `ZMod.wilsons_lemma` es el teorema de Wilson, y
`Nat.prime_iff_fac_equiv_neg_one` es su recíproco: caracteriza a los
primos. `ZMod.half_factorial_sq_eq_neg_one` dice que si `p % 4 ≠ 3`,
entonces `((p - 1) / 2)!` es una raíz cuadrada de `-1` módulo `p`.

### Ejercicios

1. Demuestra con `Nat.ModEq.pow_totient` que `3 ^ 40 ≡ 1 [MOD 100]`
   y deduce `3 ^ 50 ≡ 49 [MOD 100]`.
2. Demuestra el teorema pequeño de Fermat para `n : ℕ` a partir de
   `Nat.ModEq.pow_card_sub_one_eq_one`.
3. Demuestra con `ZMod.wilsons_lemma` que `(10)! ≡ -1 [MOD 11]`.

## 7.06 Residuos cuadráticos y reciprocidad

**Definición.** `legendreSym p a` es el símbolo de Legendre `(a / p)`:
vale `0` si `p ∣ a`, `1` si `a` es un residuo cuadrático no nulo módulo
`p`, y `-1` en caso contrario. Es un entero (`ℤ`).

```lean
theorem legendreSym.eq_zero_iff {p : ℕ} [Fact p.Prime] {a : ℤ} :
    legendreSym p a = 0 ↔ (a : ZMod p) = 0

theorem legendreSym.eq_one_iff {p : ℕ} [Fact p.Prime] {a : ℤ}
    (ha : (a : ZMod p) ≠ 0) :
    legendreSym p a = 1 ↔ IsSquare (a : ZMod p)

theorem legendreSym.eq_neg_one_iff {p : ℕ} [Fact p.Prime] {a : ℤ}
    (ha : (a : ZMod p) ≠ 0) :
    legendreSym p a = -1 ↔ ¬ IsSquare (a : ZMod p)

theorem legendreSym.mul {p : ℕ} [Fact p.Prime] {a b : ℤ} :
    legendreSym p (a * b) = legendreSym p a * legendreSym p b

theorem legendreSym.quadratic_reciprocity {p q : ℕ}
    [Fact p.Prime] [Fact q.Prime] (hp : p ≠ 2) (hq : q ≠ 2)
    (hpq : p ≠ q) :
    legendreSym q p * legendreSym p q = (-1) ^ (p / 2 * (q / 2))

theorem legendreSym.quadratic_reciprocity' {p q : ℕ}
    [Fact p.Prime] [Fact q.Prime] (hp : p ≠ 2) (hq : q ≠ 2) :
    legendreSym q p = (-1) ^ (p / 2 * (q / 2)) * legendreSym p q

theorem legendreSym.quadratic_reciprocity_one_mod_four {p q : ℕ}
    [Fact p.Prime] [Fact q.Prime] (hp : p % 4 = 1) (hq : q ≠ 2) :
    legendreSym q p = legendreSym p q

theorem ZMod.exists_sq_eq_two_iff {p : ℕ} [Fact p.Prime]
    (hp : p ≠ 2) : IsSquare (2 : ZMod p) ↔ p % 8 = 1 ∨ p % 8 = 7
```

La ley de reciprocidad cuadrática es el resultado central del apunte 05:
relaciona `(p / q)` con `(q / p)` mediante el signo
`(-1) ^ (p / 2 * (q / 2))`. El caso `p % 4 = 1` es el más útil en la
práctica: entonces `(q / p) = (p / q)` sin cambio de signo. El lema
`ZMod.exists_sq_eq_two_iff` dice cuándo `2` es residuo cuadrático
módulo `p`, según `p % 8`.

### Ejercicios

1. Calcula `(33 / 71)` con la ley de reciprocidad cuadrática y
   comprueba el resultado con los lemas de este apartado.
2. Demuestra que si `p % 4 = 1` entonces `-1` es residuo cuadrático
   módulo `p`, usando `ZMod.half_factorial_sq_eq_neg_one`.
3. ¿Para qué primos `p` es `2` residuo cuadrático? Responde con
   `ZMod.exists_sq_eq_two_iff` y pon dos ejemplos.

## 7.07 Cómo buscar un lema que no está en este apunte

1. `#check @nombre` muestra el enunciado de un lema cuyo nombre se
   conoce.
2. `exact?` sugiere lemas que cierran la meta actual.
3. `apply?` sugiere lemas cuya conclusión coincide con la meta.
4. En la documentación de Mathlib
   (`leanprover-community.github.io/mathlib4_docs`) se busca por nombre
   o por módulo: los lemas de primos están en `Mathlib/Data/Nat/Prime/`,
   los de congruencias en `Mathlib/Data/Nat/ModEq.lean` y
   `Mathlib/Data/ZMod/Basic.lean`, los de Euler, Fermat y Wilson en
   `Mathlib/FieldTheory/Finite/Basic.lean` y
   `Mathlib/NumberTheory/Wilson.lean`, y los de residuos cuadráticos en
   `Mathlib/NumberTheory/LegendreSymbol/`.

### Ejercicios

1. Busca el lema de Mathlib que dice que `Nat.totient (p ^ k)` vale
   `p ^ k - p ^ (k - 1)` para `p` primo, y anota su nombre.
2. Busca el lema que caracteriza los `n` que tienen raíz primitiva
   y anota su nombre.
3. Con `exact?`, encuentra el lema que demuestra `2 ∣ n * (n + 1)`
   para `n : ℕ`.
