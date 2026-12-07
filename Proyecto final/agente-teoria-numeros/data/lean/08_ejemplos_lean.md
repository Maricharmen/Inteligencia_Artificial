# 08. Ejemplos Lean

> Apunte propio preparado para el corpus del agente (véase `data/FUENTES.md`).
> Los ejemplos siguen el estilo de *Mathematics in Lean*, cap. 5 (licencia
> Apache 2.0), adaptados a los temas de los apuntes 01–05. Todos los ejemplos
> asumen `import Mathlib` al inicio del archivo.
>
> **Nota importante:** estos ejemplos ya se compilaron el 2026-12-04 en el
> proyecto Lean del repositorio (véase `lean/LEEME.md`): están en
> `Verificar/Ejemplos.lean` y `lake build Verificar.Ejemplos` termina sin
> errores (Lean 4 v4.37.0-rc2 / Mathlib v4.37.0-rc2). Todos los ejemplos
> asumen `import Mathlib` y `open scoped Nat` al inicio del archivo
> (la notación factorial `!` es `scoped` en el espacio de nombres `Nat`).
> Los enunciados usan lemas de Mathlib cuyos nombres se comprobaron contra
> su documentación (véase el apunte 07). Al copiarlos, si alguno falla,
> hay que corregir el ejemplo, no el enunciado matemático.
>
> Los ejemplos no usan `sorry`, `admit` ni `axiom`: el verificador del
> agente (`app/tools/lean_check.py`) los rechaza.

## 8.01 Primeros ejemplos: paridad y primalidad concreta

El producto de dos enteros consecutivos siempre es par. La demostración
distingue si `n` es par o impar y exhibe el testigo en cada caso.

```lean
example (n : ℕ) : 2 ∣ n * (n + 1) := by
  rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · exact ⟨k * (n + 1), by rw [hk]; ring⟩
  · exact ⟨n * (k + 1), by rw [hk]; ring⟩
```

La primalidad de un número concreto pequeño se decide por cálculo:

```lean
example : Nat.Prime 101 := by decide

example : ¬ Nat.Prime 1 := by decide
```

`decide` evalúa la proposición. Para números grandes es lento; ahí
conviene `norm_num` o un lema de Mathlib.

### Ejercicios

1. Demuestra con `decide` que `Nat.Prime 17` y que `¬ Nat.Prime 91`.
2. Demuestra que `2 ∣ n ^ 2 + n` para todo `n : ℕ`.
3. Demuestra que `Nat.Prime 2` con `decide` y con `Nat.prime_two`.

## 8.02 Inducción: la suma de los primeros `n` naturales

La fórmula `1 + 2 + ⋯ + n = n * (n + 1) / 2` se demuestra por inducción.
Para evitar la división, se demuestra la forma multiplicada por `2`.

```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    ring
```

En el paso inductivo, `Finset.sum_range_succ` separa el último sumando,
`Nat.mul_add` distribuye el `2` y la hipótesis de inducción `ih`
sustituye la suma hasta `k`. En Mathlib v4.37.0-rc2 la notación `∑`
funciona sin `open scoped BigOperators`.

### Ejercicios

1. Demuestra por inducción que
   `∑ i ∈ Finset.range (n + 1), (2 * i + 1) = (n + 1) ^ 2`.
2. Demuestra por inducción que `n ! ≤ n ^ n` para todo `n : ℕ`.
3. Demuestra por inducción fuerte que todo `n ≥ 2` tiene un divisor primo.
   Pista: usa `Nat.exists_prime_and_dvd` o haz la inducción a mano.

## 8.03 Primos: infinitud y divisibilidad

La infinitud de los primos, en la forma útil para el agente: por encima
de cualquier `n` hay un primo.

```lean
example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := Nat.exists_infinite_primes n
```

El lema de Euclides: un primo que divide un producto divide a uno de
los factores.

```lean
example {p a : ℕ} (hp : p.Prime) (h : p ∣ a ^ 2) : p ∣ a :=
  hp.dvd_of_dvd_pow h
```

Y un primo no divide a `1`:

```lean
example {p : ℕ} (hp : p.Prime) : ¬ p ∣ 1 := hp.not_dvd_one
```

### Ejercicios

1. Demuestra que hay infinitos primos de la forma `4 * n + 3` usando
   el teorema correspondiente de Mathlib. ¿Cómo se llama?
2. Demuestra que si `p` es primo y `p ∣ a * b * c` entonces
   `p ∣ a ∨ p ∣ b ∨ p ∣ c`.
3. Demuestra que `Nat.Prime 101` usando `norm_num` en vez de `decide`.

## 8.04 Máximo común divisor y Bézout

La identidad de Bézout: el máximo común divisor es combinación lineal
de los dos números, con coeficientes que Lean calcula.

```lean
example (a b : ℕ) :
    (Nat.gcd a b : ℤ) = a * Nat.gcdA a b + b * Nat.gcdB a b :=
  Nat.gcd_eq_gcd_ab a b
```

El ejemplo numérico del apunte 01, `gcd(4147, 10672) = 29`, se comprueba
por cálculo:

```lean
example : Nat.gcd 4147 10672 = 29 := by decide
```

Y la coprimalidad es directamente la definición de `Nat.Coprime`:

```lean
example (a b : ℕ) (h : Nat.Coprime a b) : Nat.gcd a b = 1 := h
```

### Ejercicios

1. Calcula `Nat.gcdA 4147 10672` y `Nat.gcdB 4147 10672` y comprueba
   que `29 = 175 * 4147 - 68 * 10672`.
2. Demuestra que si `d ∣ a` y `d ∣ b` entonces `d ∣ Nat.gcd a b`.
3. Demuestra que `Nat.gcd a b = Nat.gcd b a` de dos formas: con
   `Nat.gcd_comm` y con tácticas.

## 8.05 Congruencias y teorema chino del resto

La solución del ejemplo del apunte 03, `x ≡ 32 [MOD 105]`, se comprueba
por cálculo:

```lean
example : (32 : ℕ) ≡ 2 [MOD 3] ∧ (32 : ℕ) ≡ 2 [MOD 5] ∧
    (32 : ℕ) ≡ 4 [MOD 7] := ⟨by decide, by decide, by decide⟩
```

Los residuos son 2, 2 y 4 (32 mod 5 = 2 y 32 mod 7 = 4); la versión
anterior de este apunte traía 1 y 3, que son falsos.

El teorema chino del resto garantiza la solución sin calcularla:

```lean
example : ∃ k : ℕ, k ≡ 2 [MOD 3] ∧ k ≡ 1 [MOD 5] := by
  obtain ⟨k, hk⟩ := Nat.chineseRemainder (show Nat.Coprime 3 5 by decide) 2 1
  exact ⟨k, hk⟩
```

`Nat.chineseRemainder` no devuelve un existencial sino un subtipo
`{ k // k ≡ a [MOD n] ∧ k ≡ b [MOD m] }`: hay que desempaquetarlo
con `obtain` antes de usarlo como testigo del existencial.

Y las congruencias se elevan a potencias con `Nat.ModEq.pow`:

```lean
example {a b : ℕ} (h : a ≡ b [MOD 7]) : a ^ 2 ≡ b ^ 2 [MOD 7] :=
  h.pow 2
```

### Ejercicios

1. Resuelve con `Nat.chineseRemainder` el sistema `x ≡ 2 [MOD 3]`,
   `x ≡ 3 [MOD 5]`, `x ≡ 2 [MOD 7]` y comprueba una solución concreta.
2. Demuestra que si `a ≡ b [MOD n]` entonces `a + c ≡ b + c [MOD n]`.
3. Demuestra que `24 * x ≡ 13 [MOD 33]` tiene 4 soluciones módulo 33
   y exhíbelas.

## 8.06 Fermat, Euler y Wilson

El teorema de Euler: si `a` y `n` son coprimos, `a ^ φ(n) ≡ 1 [MOD n]`.

```lean
example (a : ℕ) (h : Nat.Coprime a 10) :
    a ^ Nat.totient 10 ≡ 1 [MOD 10] := Nat.ModEq.pow_totient h
```

El teorema pequeño de Fermat en forma de congruencia:

```lean
example {p : ℕ} (hp : p.Prime) {n : ℕ} (h : n.Coprime p) :
    n ^ (p - 1) ≡ 1 [MOD p] := Nat.ModEq.pow_card_sub_one_eq_one hp h
```

Y en `ZMod p`, donde `p` primo hace que `ZMod p` sea un cuerpo:

```lean
example (p : ℕ) [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
    a ^ (p - 1) = 1 := ZMod.pow_card_sub_one_eq_one ha
```

El teorema de Wilson:

La notación factorial `(n)!` es `scoped` en el espacio de nombres `Nat`:
sin `open scoped Nat` tras el `import Mathlib`, el `!` no parsea.

```lean
example (p : ℕ) [Fact p.Prime] : ((p - 1)! : ZMod p) = -1 :=
  ZMod.wilsons_lemma p
```

Y el caso concreto del apunte 03, `10! ≡ -1 [MOD 11]`, como
consecuencia inmediata con `p = 11`.

Si `p % 4 ≠ 3`, el medio factorial da una raíz cuadrada de `-1`:

```lean
example {p : ℕ} [Fact p.Prime] (hp : p % 4 ≠ 3) :
    ∃ a : ZMod p, a ^ 2 = -1 :=
  ⟨(((p - 1) / 2)! : ZMod p), ZMod.half_factorial_sq_eq_neg_one hp⟩
```

### Ejercicios

1. Demuestra con `Nat.ModEq.pow_totient` que `3 ^ 40 ≡ 1 [MOD 100]`
   y deduce `3 ^ 50 ≡ 49 [MOD 100]`.
2. Calcula `Nat.totient 360` en Lean y comprueba que es `96`.
3. Demuestra que `(10)! ≡ -1 [MOD 11]` a partir de
   `ZMod.wilsons_lemma 11`.

## 8.07 Residuos cuadráticos y reciprocidad

La ley de reciprocidad cuadrática, el resultado central del apunte 05:

```lean
example {p q : ℕ} [Fact p.Prime] [Fact q.Prime]
    (hp : p ≠ 2) (hq : q ≠ 2) (hpq : p ≠ q) :
    legendreSym q p * legendreSym p q = (-1) ^ (p / 2 * (q / 2)) :=
  legendreSym.quadratic_reciprocity hp hq hpq
```

Cuándo `2` es residuo cuadrático módulo `p`:

```lean
example {p : ℕ} [Fact p.Prime] (hp : p ≠ 2) :
    IsSquare (2 : ZMod p) ↔ p % 8 = 1 ∨ p % 8 = 7 :=
  ZMod.exists_sq_eq_two_iff hp
```

Un residuo cuadrático concreto, con el testigo explícito
(`3 ^ 2 = 9 ≡ 2 [MOD 7]`):

```lean
example : IsSquare (2 : ZMod 7) := ⟨3, by decide⟩
```

El cálculo de `(33 / 71)` del apunte 05 se hace así: como
`71 % 4 = 3` y `33 % 4 = 1`, la reciprocidad no cambia el signo al
intercambiar, y `(33 / 71) = (71 / 33) = (5 / 33)` porque
`71 % 33 = 5`. Después `(5 / 33) = (33 / 5)` por reciprocidad
(`33 % 4 = 1`), y `33 % 5 = 3`, así que `(33 / 5) = (3 / 5) = -1`
porque `3` no es cuadrado módulo `5`. Cada paso de este cálculo es
una aplicación de `legendreSym.quadratic_reciprocity` o de
`legendreSym.mul`.

### Ejercicios

1. Demuestra que si `p % 4 = 1` entonces `-1` es residuo cuadrático
   módulo `p`, usando `ZMod.half_factorial_sq_eq_neg_one`.
2. Calcula `(2 / 7)` de dos formas: con `ZMod.exists_sq_eq_two_iff`
   y con el testigo `3`.
3. Demuestra que `IsSquare ((-1 : ℤ) : ZMod 5)` no vale para `p = 5`
   y sí para `p = 13`. Pista: usa el apartado 8.06.

## 8.08 Cómo pasar estos ejemplos a `Verificar/Ejemplos.lean`

> Hecho el 2026-12-04: el proyecto se creó con Lean 4 v4.37.0-rc2 /
> Mathlib v4.37.0-rc2 y los ejemplos compilan en `Verificar/Ejemplos.lean`.

Cuando se cree el proyecto Lean (véase `lean/LEEME.md`), los ejemplos
de este apunte deben copiarse a `Verificar/Ejemplos.lean` y compilarse:

1. Crear el proyecto una sola vez en cada máquina, con el paquete
   llamado `Verificar` (no `lean`).
2. Copiar cada bloque `example` de este apunte a
   `Verificar/Ejemplos.lean`, con `import Mathlib` al inicio.
3. Ejecutar `lake build` y corregir los errores que aparezcan.
4. Si un ejemplo falla por el nombre de un lema, buscar el nombre
   actual con `#check` o en la documentación de Mathlib (véase 7.07)
   y actualizar el ejemplo y, si hace falta, el apunte 07.

Los archivos `.lake/` (Mathlib, varios GB) y `tmp/` no se suben al
repositorio.

### Ejercicios

1. Crea el proyecto Lean siguiendo `lean/LEEME.md` y compila
   `Verificar/Ejemplos.lean` con los ejemplos de este apunte.
2. Añade a `Verificar/Ejemplos.lean` un ejemplo propio de cada
   apartado y comprueba que compila.
3. Escribe un ejemplo que falle a propósito (por ejemplo, con `sorry`)
   y comprueba que `app/tools/lean_check.py` lo rechaza.
