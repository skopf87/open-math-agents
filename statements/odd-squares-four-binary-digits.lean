import Mathlib

/-!
# Odd squares with exactly four nonzero binary digits

Source: Bennett, Bugeaud, Mignotte, Perfect powers with few binary digits and related Diophantine problems, II,
as quoted by https://lefttosolve.com/p/odd-squares-four-binary-digits (Conjecture 2 of Aloui et al.)
Credit: @skopf87

Question: with s₂(m) the number of ones in the binary expansion of m, does every odd positive integer n with
s₂(n²) = 4 belong to {13, 15, 47, 111}? `main` is the affirmative answer.

The binary digits of m are `Nat.digits 2 m`, each 0 or 1, so their sum is s₂(m). `Odd n` forces n > 0.
-/

namespace OMA.S_odd_squares_four_binary_digits

theorem main : ∀ n : ℕ, Odd n → (Nat.digits 2 (n ^ 2)).sum = 4 → n ∈ ({13, 15, 47, 111} : Finset ℕ) := by
  sorry

end OMA.S_odd_squares_four_binary_digits
