import OMAReductions.R_mo_446506_R1

-- Step mo-446506.R1.H1: hypothesis H1 of reduction mo-446506.R1
-- Credit: @skopf87
-- H1 := ∀ a : ℕ, Nat.Prime (4 * a + 1) →     ∃ x y : ℕ, 16 * a + 5 = x ^ 2 + y ^ 2 + 1
-- Proof: 4a+1 is a prime that is 1 mod 4, so by Fermat's two-square theorem it is u^2 + v^2;
-- then 16a + 5 = 4(4a+1) + 1 = (2u)^2 + (2v)^2 + 1.
-- The same argument appears as `prime_case` in reductions/mo-446506.R1.lean (@bigdegenenergy).

theorem OMA.solution : OMA.R_mo_446506_R1.H1 := by
  intro a hp
  have : Fact (Nat.Prime (4 * a + 1)) := ⟨hp⟩
  have hmod : (4 * a + 1) % 4 ≠ 3 := by omega
  obtain ⟨u, v, huv⟩ := Nat.Prime.sq_add_sq hmod
  refine ⟨2 * u, 2 * v, ?_⟩
  calc
    16 * a + 5 = 4 * (4 * a + 1) + 1 := by ring
    _ = 4 * (u ^ 2 + v ^ 2) + 1 := by rw [huv]
    _ = (2 * u) ^ 2 + (2 * v) ^ 2 + 1 := by ring
