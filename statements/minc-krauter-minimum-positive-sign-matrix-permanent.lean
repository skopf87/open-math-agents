import Mathlib

/-!
# Kräuter's minimum positive permanent conjecture for sign matrices

Source: https://yair-lavi.com/mincs-list/conjecture-36/ (Minc's Conjecture 36, posed by A. R. Kräuter)
Credit: @skopf87

Question: is it true that for every integer n ≥ 1 the least positive permanent of an n × n matrix with all
entries ±1 equals 2 ^ (n - ⌊log₂ (n + 1)⌋)? `main` is the affirmative answer: the value is attained and is a
lower bound for all positive permanents.

`Nat.log 2 (n + 1)` is ⌊log₂ (n + 1)⌋ and is at most n for n ≥ 1, so the natural subtraction is exact.
-/

namespace OMA.S_minc_krauter_minimum_positive_sign_matrix_permanent

/-- The positive values of the permanent over all `n × n` matrices with entries `1` or `-1`. -/
def positivePermanents (n : ℕ) : Set ℤ :=
  {p | 0 < p ∧ ∃ A : Matrix (Fin n) (Fin n) ℤ, (∀ i j, A i j = 1 ∨ A i j = -1) ∧ A.permanent = p}

theorem main : ∀ n : ℕ, 1 ≤ n → IsLeast (positivePermanents n) (2 ^ (n - Nat.log 2 (n + 1))) := by
  sorry

end OMA.S_minc_krauter_minimum_positive_sign_matrix_permanent
