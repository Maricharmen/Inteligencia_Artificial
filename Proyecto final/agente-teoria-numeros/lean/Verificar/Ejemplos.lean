-- Verificar/Ejemplos.lean — borrador generado a partir del apunte 08
-- Fuente: data/lean/08_ejemplos_lean.md (21 bloques `example`, secciones 8.01-8.07).
-- Compila con Lean 4 v4.37.0-rc2 / Mathlib v4.37.0-rc2 (verificado 2026-12-04).
-- Sin atajos prohibidos por el verificador del repo (ver apunte 08).

-- Solo los módulos de Mathlib que usan los ejemplos: `import Mathlib` completo
-- carga ~5.5 GB y no cabe en máquinas de 8 GB de RAM.
import Mathlib.Data.Nat.Prime.Infinite
import Mathlib.Data.Int.GCD
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Totient
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Wilson
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Tactic.Ring

-- La notación factorial `(n)!` es `scoped` en el espacio de nombres `Nat`;
-- sin esta línea el `!` de los ejemplos de Wilson no parsea.
open scoped Nat

-- 8.01 Primeros ejemplos: paridad y primalidad concreta

example (n : ℕ) : 2 ∣ n * (n + 1) := by
  rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · exact ⟨k * (n + 1), by rw [hk]; ring⟩
  · exact ⟨n * (k + 1), by rw [hk]; ring⟩

example : Nat.Prime 101 := by decide

example : ¬ Nat.Prime 1 := by decide

-- 8.02 Inducción: la suma de los primeros `n` naturales

example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    ring

-- 8.03 Primos: infinitud y divisibilidad

example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := Nat.exists_infinite_primes n

example {p a : ℕ} (hp : p.Prime) (h : p ∣ a ^ 2) : p ∣ a :=
  hp.dvd_of_dvd_pow h

example {p : ℕ} (hp : p.Prime) : ¬ p ∣ 1 := hp.not_dvd_one

-- 8.04 Máximo común divisor y Bézout

example (a b : ℕ) :
    (Nat.gcd a b : ℤ) = a * Nat.gcdA a b + b * Nat.gcdB a b :=
  Nat.gcd_eq_gcd_ab a b

example : Nat.gcd 4147 10672 = 29 := by decide

example (a b : ℕ) (h : Nat.Coprime a b) : Nat.gcd a b = 1 := h

-- 8.05 Congruencias y teorema chino del resto

-- Corregido respecto al apunte 08 (§8.05): 32 ≡ 2 [MOD 5] y 32 ≡ 4 [MOD 7]
-- (el apunte trae 1 y 3, que son falsos); así 32 es la solución x ≡ 32 [MOD 105].
example : (32 : ℕ) ≡ 2 [MOD 3] ∧ (32 : ℕ) ≡ 2 [MOD 5] ∧
    (32 : ℕ) ≡ 4 [MOD 7] := ⟨by decide, by decide, by decide⟩

-- `Nat.chineseRemainder` devuelve un subtipo `{ k // ... }`, no un existencial.
example : ∃ k : ℕ, k ≡ 2 [MOD 3] ∧ k ≡ 1 [MOD 5] := by
  obtain ⟨k, hk⟩ := Nat.chineseRemainder (show Nat.Coprime 3 5 by decide) 2 1
  exact ⟨k, hk⟩

example {a b : ℕ} (h : a ≡ b [MOD 7]) : a ^ 2 ≡ b ^ 2 [MOD 7] :=
  h.pow 2

-- 8.06 Fermat, Euler y Wilson

example (a : ℕ) (h : Nat.Coprime a 10) :
    a ^ Nat.totient 10 ≡ 1 [MOD 10] := Nat.ModEq.pow_totient h

example {p : ℕ} (hp : p.Prime) {n : ℕ} (h : n.Coprime p) :
    n ^ (p - 1) ≡ 1 [MOD p] := Nat.ModEq.pow_card_sub_one_eq_one hp h

example (p : ℕ) [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
    a ^ (p - 1) = 1 := ZMod.pow_card_sub_one_eq_one ha

example (p : ℕ) [Fact p.Prime] : ((p - 1)! : ZMod p) = -1 :=
  ZMod.wilsons_lemma p

example {p : ℕ} [Fact p.Prime] (hp : p % 4 ≠ 3) :
    ∃ a : ZMod p, a ^ 2 = -1 :=
  ⟨(((p - 1) / 2)! : ZMod p), ZMod.half_factorial_sq_eq_neg_one hp⟩

-- 8.07 Residuos cuadráticos y reciprocidad

example {p q : ℕ} [Fact p.Prime] [Fact q.Prime]
    (hp : p ≠ 2) (hq : q ≠ 2) (hpq : p ≠ q) :
    legendreSym q p * legendreSym p q = (-1) ^ (p / 2 * (q / 2)) :=
  legendreSym.quadratic_reciprocity hp hq hpq

example {p : ℕ} [Fact p.Prime] (hp : p ≠ 2) :
    IsSquare (2 : ZMod p) ↔ p % 8 = 1 ∨ p % 8 = 7 :=
  ZMod.exists_sq_eq_two_iff hp

example : IsSquare (2 : ZMod 7) := ⟨3, by decide⟩
