-- Generado por scripts/generar_check_lemas.py a partir de
-- data/lean/07_mathlib_lemas.md. No editar a mano: editar el apunte y regenerar.
-- Si `lake build` falla aquí, ese lema no existe (o cambió de nombre) en la Mathlib instalada.

import Mathlib.Data.Nat.Prime.Infinite
import Mathlib.Data.Int.GCD
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.Factorization.Defs
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.NumberTheory.ArithmeticFunction.Totient
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Wilson
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases

open scoped Nat

#check @Nat.Prime.two_le
#check @Nat.Prime.dvd_mul
#check @Nat.Prime.dvd_of_dvd_pow
#check @Nat.Prime.eq_one_or_self_of_dvd
#check @Nat.exists_prime_and_dvd
#check @Nat.infinite_setOf_prime
#check @Nat.exists_infinite_primes
#check @Nat.dvd_iff_mod_eq_zero
#check @Nat.gcd_dvd_left
#check @Nat.gcd_dvd_right
#check @Nat.dvd_gcd
#check @Nat.gcd_mul_lcm
#check @Nat.gcd_eq_gcd_ab
#check @Nat.coprime_iff_gcd_eq_one
#check @Nat.Coprime.symm
#check @Nat.Coprime.dvd_of_dvd_mul_left
#check @Nat.Coprime.dvd_of_dvd_mul_right
#check @Nat.ModEq.refl
#check @Nat.ModEq.symm
#check @Nat.ModEq.trans
#check @Nat.ModEq.add
#check @Nat.ModEq.mul
#check @Nat.ModEq.pow
#check @Nat.modEq_iff_dvd
#check @Nat.modEq_iff_dvd'
#check @Nat.mod_modEq
#check @Nat.chineseRemainder
#check @ZMod.natCast_eq_natCast_iff
#check @ZMod.natCast_eq_zero_iff
#check @Nat.totient_prime
#check @Nat.totient_mul
#check @Nat.sum_totient
#check @Nat.factorization_mul
#check @Nat.Prime.factorization_pos_of_dvd
#check @ArithmeticFunction.isMultiplicative_totient
#check @ArithmeticFunction.isMultiplicative_moebius
#check @Nat.ModEq.pow_totient
#check @ZMod.pow_totient
#check @Nat.ModEq.pow_card_sub_one_eq_one
#check @ZMod.pow_card_sub_one_eq_one
#check @ZMod.wilsons_lemma
#check @Nat.prime_iff_fac_equiv_neg_one
#check @ZMod.half_factorial_sq_eq_neg_one
#check @legendreSym.eq_zero_iff
#check @legendreSym.eq_one_iff
#check @legendreSym.eq_neg_one_iff
#check @legendreSym.mul
#check @legendreSym.quadratic_reciprocity
#check @legendreSym.quadratic_reciprocity'
#check @legendreSym.quadratic_reciprocity_one_mod_four
#check @ZMod.exists_sq_eq_two_iff
