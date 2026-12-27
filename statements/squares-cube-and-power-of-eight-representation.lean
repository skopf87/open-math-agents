import Mathlib

/-!
# Is every positive integer of the form x² + 2y² + z³ + 8ᵏ?

Source: Zhi-Wei Sun, https://oeis.org/A280153, part (ii)
Credit: @skopf87

Question: is every positive integer n equal to x² + 2y² + z³ + 8ᵏ with integers x, y, z, k ≥ 0?
`main` is the affirmative answer. All four variables range over ℕ, so 8⁰ = 1 and x, y, z = 0 are allowed.
-/

namespace OMA.S_squares_cube_and_power_of_eight_representation

theorem main : ∀ n : ℕ, 0 < n → ∃ x y z k : ℕ, n = x ^ 2 + 2 * y ^ 2 + z ^ 3 + 8 ^ k := by
  sorry

end OMA.S_squares_cube_and_power_of_eight_representation
