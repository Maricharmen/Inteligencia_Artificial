# 06. Tácticas de Lean 4 para teoría de números

> Apunte propio preparado para el corpus del agente (véase `data/FUENTES.md`).
> Recoge las tácticas de Lean 4 que se usan para formalizar los temas de los
> apuntes 01–05. Las demostraciones de este apunte no usan `sorry`, `admit`
> ni `axiom`: el verificador del agente (`app/tools/lean_check.py`) rechaza
> esos comandos, así que ninguna demostración de este apunte los contiene.
>
> Salvo que se diga lo contrario, los ejemplos usan solo Lean 4 básico.
> Las tácticas `ring`, `norm_num` y `exact?` necesitan `import Mathlib`.

## 6.01 Qué es una demostración por tácticas

En Lean 4, un teorema es un enunciado con su demostración. La demostración
puede escribirse como un término o como una secuencia de tácticas detrás de
`by`. Cada táctica transforma la meta actual hasta que no queda nada que
demostrar.

```lean
theorem suma_cero (n : ℕ) : n + 0 = n := rfl

theorem suma_cero_tactica (n : ℕ) : n + 0 = n := by
  rfl
```

La meta es lo que hay que demostrar. Las hipótesis son lo que ya se sabe.
El panel de metas muestra ambas cosas en cada paso: léelo siempre antes de
elegir la siguiente táctica. Si una táctica falla, Lean explica por qué; ese
mensaje es la pista principal para corregir la demostración.

**Definición.** Una táctica es un comando que actúa sobre la meta: la cierra,
la divide en submetas o la reescribe. Una demostración por tácticas es
correcta solo si todas las submetas quedan cerradas y no aparece `sorry`.

### Ejercicios

1. Escribe el enunciado `theorem cero_mas (n : ℕ) : 0 + n = n` y demuéstralo
   con `rfl`. ¿Funciona igual que `n + 0 = n`? ¿Por qué?
2. ¿Qué pasa si escribes `sorry` al final de una demostración? ¿Por qué el
   verificador del agente lo rechaza?

## 6.02 Tácticas básicas de cierre

Estas tácticas cierran la meta directamente, sin dejar submetas.

- `rfl`: la meta es una igualdad que vale por definición, como `n + 0 = n`.
- `exact h`: la hipótesis `h` (o el término que se escriba) es exactamente
  la meta.
- `assumption`: busca entre las hipótesis una que coincida con la meta.
- `decide`: la meta es una proposición decidible sobre números concretos y
  el cálculo la resuelve, como `Nat.Prime 101`.
- `trivial`: intenta `rfl`, `assumption` y otras de cierre sencillas.

```lean
example : (7 : ℕ) % 3 = 1 := by decide

example (h : 2 ≤ 5) : 2 ≤ 5 := by assumption

example (n : ℕ) (h : n = 3) : n = 3 := by exact h
```

`decide` evalúa la proposición. Sirve para casos concretos pequeños
(primalidad de 101, un resto, una congruencia numérica), pero se vuelve
lento con números grandes: ahí conviene `norm_num` o un lema de Mathlib.

### Ejercicios

1. Demuestra con `decide` que `Nat.Prime 17` y que `¬ Nat.Prime 1`.
2. Demuestra con `exact` que si `h : a ∣ b` entonces `a ∣ b`.
3. ¿Por qué `decide` no es buena idea para demostrar `Nat.Prime 1000003`?
   ¿Qué harías en su lugar?

## 6.03 Reescritura: `rw`, `simp` y `ring`

- `rw [h]`: reescribe la meta usando la igualdad `h` (o el si y solo si).
  Solo acepta igualdades y equivalencias, no congruencias.
- `simp`: simplifica la meta con un conjunto grande de lemas. `simp only [...]`
  simplifica solo con los lemas que se le dan.
- `ring`: cierra igualdades de anillos y semianillos, como `(a + b) ^ 2`.
  Necesita `import Mathlib`.
- `norm_num`: calcula con números concretos y simplifica expresiones
  numéricas. Necesita `import Mathlib`.

```lean
example (a b : ℕ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring

example : (2 : ℕ) * 3 + 4 = 10 := by norm_num

example (n : ℕ) : n + 0 = n := by simp
```

Un error típico es intentar `rw` con una congruencia `a ≡ b [MOD n]`:
`rw` no acepta congruencias. Para congruencias se usan los lemas de
`Nat.ModEq` (véase 6.06), no `rw` directo.

### Ejercicios

1. Demuestra `(a - b) * (a + b) = a ^ 2 - b ^ 2` para `a b : ℤ` con `ring`.
   ¿Funciona también para `a b : ℕ`? ¿Por qué?
2. Simplifica con `simp` la meta `2 * ∑ i ∈ Finset.range 1, i = 0`.
3. Explica por qué `rw [h]` falla si `h : a ≡ b [MOD 7]`.

## 6.04 Introducir y descomponer hipótesis

- `intro x` / `intro h`: introduce una variable o una hipótesis del `∀` o
  del `→` de la meta.
- `have h : P := by ...`: demuestra un hecho auxiliar y lo añade como
  hipótesis.
- `obtain ⟨x, hx⟩ := h`: descompone una hipótesis existencial o una
  conjunción en sus partes.
- `cases h` / `rcases h with ...`: divide la demostración según los casos
  de una disyunción o de una definición inductiva.
- `induction n with | zero => ... | succ k ih => ...`: inducción sobre
  un natural. En el caso `succ`, `ih` es la hipótesis de inducción.
- `constructor`: divide una meta que es una conjunción o una estructura
  en sus componentes.
- `by_cases h : P`: divide en dos casos, `P` y `¬ P`.
- `push_neg`: empuja una negación hacia dentro de la proposición.

Ejemplo: el producto de dos enteros consecutivos siempre es par.

```lean
example (n : ℕ) : 2 ∣ n * (n + 1) := by
  rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · exact ⟨k * (n + 1), by rw [hk]; ring⟩
  · exact ⟨n * (k + 1), by rw [hk]; ring⟩
```

En el primer caso `n = k + k`; en el segundo `n = 2 * k + 1`, así que
`n + 1 = 2 * (k + 1)`. En ambos casos se exhibe el testigo de la
divisibilidad y `ring` comprueba la igualdad.

Ejemplo: inducción sobre la suma de los primeros `n` naturales.

```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    ring
```

En el paso inductivo, `Finset.sum_range_succ` separa el último sumando,
`Nat.mul_add` distribuye el `2` y `ih` sustituye la suma hasta `k`.

### Ejercicios

1. Demuestra por inducción que `∑ i ∈ Finset.range (n + 1), (2 * i + 1) = (n + 1) ^ 2`.
2. Demuestra que si `n` es impar entonces `n ^ 2` es impar, con `rcases`
   sobre `Nat.even_or_odd n`.
3. Demuestra con `by_cases` que para todo `n : ℕ` se cumple
   `n % 2 = 0 ∨ n % 2 = 1`.

## 6.05 Cálculo y decisión: `decide`, `norm_num` y `omega`

- `decide`: decide proposiciones decidibles sobre valores concretos.
- `norm_num`: calcula y simplifica expresiones numéricas concretas.
- `omega`: resuelve metas de aritmética lineal sobre `ℕ` y `ℤ`, incluidas
  divisibilidades por constantes y restos. Es táctica básica de Lean 4.

```lean
example (a b : ℕ) (h : a ≤ b) : a + (b - a) = b := by omega

example (n : ℕ) : n % 2 = 0 ∨ n % 2 = 1 := by omega

example (n : ℕ) : (n + 1) ^ 2 = n ^ 2 + 2 * n + 1 := by ring
```

`omega` no maneja productos de variables (`n * (n + 1)` lo trata como un
bloque opaco), pero sí sumas, restas, multiplicación por constantes,
divisibilidad por constantes y restos. Cuando la meta tiene productos de
variables, primero hay que reescribirla con `rw` o con un lema, y luego
`omega` o `ring` cierran el resto.

### Ejercicios

1. Demuestra con `omega` que si `a ∣ b` y `b ∣ c` entonces `a ∣ c` para
   `a b c : ℕ` con `a ≠ 0`. Pista: usa `obtain` sobre las divisibilidades.
2. ¿Por qué `omega` no puede demostrar directamente
   `2 ∣ n * (n + 1)`? ¿Qué táctica del apartado 6.04 lo resuelve?
3. Calcula `Nat.totient 12` con `decide` y comprueba que da `4`.

## 6.06 Trabajar con congruencias

Las congruencias `a ≡ b [MOD n]` son la notación de `Nat.ModEq a b n`,
que significa `a % n = b % n`. No son igualdades, así que `rw` no las
acepta directamente: se combinan con los lemas de `Nat.ModEq`.

```lean
example {a b : ℕ} (h : a ≡ b [MOD 7]) : a ^ 2 ≡ b ^ 2 [MOD 7] :=
  h.pow 2

example (a : ℕ) : a % 7 ≡ a [MOD 7] := Nat.mod_modEq a 7

example (a b : ℕ) (h : a ≡ b [MOD 7]) : a + 14 ≡ b [MOD 7] := by
  have h2 : (14 : ℕ) ≡ 0 [MOD 7] := by decide
  have h3 := h.add h2
  rwa [Nat.add_zero] at h3
```

Para pasar de congruencias a igualdades en `ZMod n` se usa
`ZMod.natCast_eq_natCast_iff : (a : ZMod n) = b ↔ a ≡ b [MOD n]`, y
para pasar de `(a : ZMod n) = 0` a divisibilidad,
`ZMod.natCast_eq_zero_iff : (a : ZMod n) = 0 ↔ n ∣ a`.
Los lemas exactos están en el apunte 07.

### Ejercicios

1. Demuestra que si `a ≡ b [MOD n]` entonces `a + c ≡ b + c [MOD n]`.
2. Demuestra que `3 ^ 50 ≡ 49 [MOD 100]` con `Nat.ModEq.pow_totient`
   y un cálculo previo. Pista: `Nat.totient 100 = 40`.
3. Escribe la congruencia `x ≡ 2 [MOD 3]` como igualdad en `ZMod 3`.

## 6.07 Errores frecuentes y cómo leer la meta

1. **`sorry` o `admit` en la demostración.** Lean lo acepta, pero el
   verificador del agente lo rechaza y la demostración no cuenta.
   Si te atascas, deja el enunciado como ejercicio pendiente, no lo
   cierres con `sorry`.
2. **Confundir `=` con `≡ [MOD n]`.** La primera es igualdad; la segunda,
   congruencia. `rw` solo funciona con la primera.
3. **Reescribir con el lema al revés.** `rw [h]` usa `h` de izquierda a
   derecha; si necesitas el otro sentido, usa `rw [← h]`.
4. **Olvidar un `import`.** `ring`, `norm_num` y los lemas de Mathlib
   necesitan `import Mathlib` al inicio del archivo.
5. **No leer el panel de metas.** Después de cada táctica, la meta muestra
   exactamente qué queda por demostrar. Si la meta es `False`, hay una
   hipótesis contradictoria: usa `omega`, `simp at h` o `exact absurd h ...`.
6. **Buscar el lema adecuado.** Con el cursor sobre la meta, `exact?`
   sugiere lemas de Mathlib que la cierran. También se puede consultar
   el apunte 07, que lista los lemas por tema.

### Ejercicios

1. Escribe una demostración con un `sorry`, comprueba que Lean la acepta
   y explica por qué aun así no sirve para el agente.
2. Demuestra `a ≡ b [MOD n] → b ≡ a [MOD n]` de dos formas: con
   `Nat.ModEq.symm` y con tácticas.
3. Busca con `exact?` el lema que demuestra
   `Nat.Prime p → 2 ≤ p` y anota su nombre.
