import Mathlib

/-!
# A373687: every positive integer is a practical number plus two pentagonal numbers

Source: https://oeis.org/A373687; Somu and Tran, Conjecture 14, pentagonal case
Credit: @skopf87

A positive integer p is practical if every integer from 1 to p is a sum of distinct positive divisors of p.
Question: is every positive integer n equal to p + x(3x-1)/2 + y(3y-1)/2 with p practical and x, y ≥ 0?
`main` is the affirmative answer.

In ℕ the expression x * (3 * x - 1) / 2 is exact: it is 0 for x = 0, and x(3x-1) is even.
-/

namespace OMA.S_oeis_a373687

/-- `p` is practical: positive, and each `m` with `1 ≤ m ≤ p` is a sum of distinct divisors of `p`. -/
def IsPractical (p : ℕ) : Prop :=
  0 < p ∧ ∀ m : ℕ, 1 ≤ m → m ≤ p → ∃ s ⊆ p.divisors, ∑ d ∈ s, d = m

theorem main : ∀ n : ℕ, 0 < n → ∃ p x y : ℕ,
    IsPractical p ∧ n = p + x * (3 * x - 1) / 2 + y * (3 * y - 1) / 2 := by
  sorry

end OMA.S_oeis_a373687
