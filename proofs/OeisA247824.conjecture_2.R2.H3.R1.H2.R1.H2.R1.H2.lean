import OMAReductions.R_OeisA247824_conjecture_2_R2_H3_R1_H2_R1_H2_R1

-- Step OeisA247824.conjecture_2.R2.H3.R1.H2.R1.H2.R1.H2: hypothesis H2 of the window split above it
-- Credit: @skopf87
-- H2 := ∀ k : ℕ, 321 < k → k ≤ 22 → ... (vacuous: no k has 321 < k ≤ 22)

theorem OMA.solution : OMA.R_OeisA247824_conjecture_2_R2_H3_R1_H2_R1_H2_R1.H2 := by
  intro _ h1 h2
  exfalso
  omega
