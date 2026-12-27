import OMAReductions.R_oeis_a253647_R1_H3_R1_H1_R1_H2_R1

-- Step oeis-a253647.R1.H3.R1.H1.R1.H2.R1.H2: hypothesis H2 of the window split above it
-- Credit: @skopf87
-- H2 := ∀ r : ℕ, 350 < r → r < 100 → ... (vacuous: no r has 350 < r < 100)

theorem OMA.solution : OMA.R_oeis_a253647_R1_H3_R1_H1_R1_H2_R1.H2 := by
  intro _ h1 h2
  exfalso
  omega
