import OMAReductions.R_Erdos376_erdos_376_R2

-- Credit: @skopf87

theorem OMA.solution : OMA.R_Erdos376_erdos_376_R2.H3 := by
  rintro ⟨S, hS, h⟩
  apply hS.mono
  intro n hn
  obtain ⟨h3, h5, h7⟩ := h n hn
  have c3 : n.centralBinom.Coprime 3 :=
    (Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm
  have c5 : n.centralBinom.Coprime 5 :=
    ((by decide : Nat.Prime 5).coprime_iff_not_dvd.mpr h5).symm
  have c7 : n.centralBinom.Coprime 7 :=
    ((by decide : Nat.Prime 7).coprime_iff_not_dvd.mpr h7).symm
  simpa using (c3.mul_right c5).mul_right c7
