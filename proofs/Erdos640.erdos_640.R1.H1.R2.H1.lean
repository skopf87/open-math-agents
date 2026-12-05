import OMAReductions.R_Erdos640_erdos_640_R1_H1_R2

/-! The threshold-three path step of Erdős 640. -/

-- Credit: @skopf87
-- The following cycle helpers are adapted from the Apache-2.0 public proof:
-- Source: https://github.com/AItoBit/formal-conjectures/blob/0e6191e205ebdc112d8d5c8ec8ff9a3f7f1b0616/proofs/erdos640/Erdos640.lean
-- Copyright 2026 The Formal Conjectures Authors.

open SimpleGraph Erdos640

namespace OMA.Erdos640Path

theorem exists_odd_cycle_of_odd_loop {V : Type*} {G : SimpleGraph V}
    {v : V} (p : G.Walk v v) (hp : Odd p.length) :
    ∃ w, ∃ q : G.Walk w w, q.IsCycle ∧ Odd q.length := by
  classical
  induction hn : p.length using Nat.strongRecOn generalizing v with
  | ind n ih =>
    cases p with
    | nil => simp at hp
    | @cons v u v h q =>
      by_cases hq : q.IsPath
      · refine ⟨v, q.cons h, ?_, hp⟩
        apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
        refine ⟨by simpa using hq, ?_⟩
        have hne : (q.cons h).length ≠ 1 := by
          intro he
          have hzero : q.length = 0 := by simpa using he
          have huv := Walk.eq_of_length_eq_zero hzero
          exact h.ne huv.symm
        have hodd := hp
        rw [Nat.odd_iff] at hodd
        omega
      · rw [Walk.isPath_iff_isSubwalk_imp_nil] at hq
        push Not at hq
        obtain ⟨w, r, hr, hrnil⟩ := hq
        obtain ⟨a, b, heq⟩ := hr
        have hlen := congrArg Walk.length heq
        simp only [Walk.length_append] at hlen
        have hrpos : 0 < r.length := by
          exact Nat.pos_of_ne_zero (fun hz => hrnil (Walk.length_eq_zero_iff.mp hz))
        by_cases hro : Odd r.length
        · exact ih r.length (by simp only [Walk.length_cons] at hn; omega) r hro rfl
        · let s := (a.append b).cons h
          have hslen : s.length = a.length + b.length + 1 := by simp [s]
          have hso : Odd s.length := by
            rw [Nat.odd_iff] at hp ⊢
            rw [Nat.odd_iff] at hro
            simp only [Walk.length_cons] at hp
            omega
          exact ih s.length (by simp only [Walk.length_cons] at hn; omega) s hso rfl

theorem length_induce {V : Type*} {G : SimpleGraph V} {s : Set V}
    {u v : V} (p : G.Walk u v) (hp : ∀ x ∈ p.support, x ∈ s) :
    (p.induce s hp).length = p.length := by
  induction p with
  | nil => rfl
  | cons h p ih => simp only [Walk.induce_cons, Walk.length_cons, ih]

theorem three_le_chromaticNumber_induce_support {V : Type*} {G : SimpleGraph V}
    {v : V} (p : G.Walk v v) (hp : Odd p.length) :
    (3 : ℕ∞) ≤ (G.induce {x | x ∈ p.support}).chromaticNumber := by
  let q := p.induce {x | x ∈ p.support} (fun _ hx => hx)
  have hlen : q.length = p.length := length_induce p _
  exact q.three_le_chromaticNumber_of_odd_loop (hlen ▸ hp)

theorem hasHighChromaticOddCycle_three {V : Type*} (G : SimpleGraph V)
    (hG : (3 : ℕ∞) ≤ G.chromaticNumber) : HasHighChromaticOddCycle G 3 := by
  have hn : ¬G.Colorable 2 := by
    intro hc
    have hbad := hG.trans hc.chromaticNumber_le
    norm_cast at hbad
  obtain ⟨v, p, hp⟩ : ∃ v, ∃ p : G.Walk v v, Odd p.length := by
    by_contra h
    apply hn
    rw [two_colorable_iff_forall_loop_even]
    intro v p
    apply Nat.not_odd_iff_even.mp
    intro hp
    exact h ⟨v, p, hp⟩
  obtain ⟨v, p, hc, ho⟩ := exists_odd_cycle_of_odd_loop p hp
  exact ⟨v, p, hc, ho, three_le_chromaticNumber_induce_support p ho⟩

end OMA.Erdos640Path

theorem OMA.solution : OMA.R_Erdos640_erdos_640_R1_H1_R2.H1 := by
  intro k hk
  subst k
  refine ⟨3, ?_⟩
  intro V _ G hG
  obtain ⟨v, p, hc, ho, hχ⟩ :=
    OMA.Erdos640Path.hasHighChromaticOddCycle_three G hG
  cases p with
  | nil => simp at ho
  | @cons v u v h q =>
    have hq : q.IsPath := by simpa using hc.isPath_tail
    have hs : {x | x ∈ (q.cons h).support} = {x | x ∈ q.support} := by
      ext x
      simp only [Walk.support_cons, List.mem_cons, Set.mem_ofPred_eq]
      constructor
      · rintro (rfl | hx)
        · exact q.end_mem_support
        · exact hx
      · exact Or.inr
    refine ⟨u, v, q, hq, ?_⟩
    rw [← hs]
    exact hχ

