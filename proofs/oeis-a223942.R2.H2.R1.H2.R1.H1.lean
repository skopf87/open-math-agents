import OMAReductions.R_oeis_a223942_R2_H2_R1_H2_R1

-- Step oeis-a223942.R2.H2.R1.H2.R1.H1: hypothesis H1 of reduction oeis-a223942.R2.H2.R1.H2.R1
-- Credit: @skopf87
-- H1 := for primes p in (2791, 3091] with p % 4 = 3 and (p/2) not prime there is a prime q /= p,
--       primitive mod p, with q^2 <= 7p.
-- interval_cases p; non-primes, p % 4 /= 3 and prime p/2 are discarded by omega / norm_num. The
-- twelve remaining primes get an explicit q (2, 5, 11 or 13). orderOf (q : ZMod p) = p - 1 follows
-- from orderOf_eq_of_pow_and_pow_div_prime with the factorization of p - 1 given as a list of
-- primes, and each q ^ ((p - 1) / r) /= 1 checked by reduce_mod_char.

private lemma mem_of_prime_dvd_prod {r : ℕ} (hr : r.Prime) :
    ∀ L : List ℕ, (∀ x ∈ L, x.Prime) → r ∣ L.prod → r ∈ L
  | [], _, h => absurd (Nat.eq_one_of_dvd_one (by simpa using h)) hr.one_lt.ne'
  | (a :: L), hL, h => by
      rw [List.prod_cons] at h
      rcases (Nat.Prime.dvd_mul hr).mp h with h | h
      · exact List.mem_cons.mpr (Or.inl ((Nat.prime_dvd_prime_iff_eq hr (hL a (by simp))).mp h))
      · exact List.mem_cons_of_mem a
          (mem_of_prime_dvd_prod hr L (fun x hx => hL x (List.mem_cons_of_mem a hx)) h)

private lemma primroot (p q : ℕ) [hp : Fact p.Prime] (L : List ℕ) (hL : ∀ x ∈ L, x.Prime)
    (hprod : p - 1 = L.prod) (hq : (q : ZMod p) ≠ 0)
    (hd : ∀ r ∈ L, (q : ZMod p) ^ ((p - 1) / r) ≠ 1) : orderOf (q : ZMod p) = p - 1 := by
  apply orderOf_eq_of_pow_and_pow_div_prime
  · have := hp.out.two_le
    omega
  · exact ZMod.pow_card_sub_one_eq_one hq
  · intro r hr hrd
    exact hd r (mem_of_prime_dvd_prod hr L hL (hprod ▸ hrd))

theorem OMA.solution : OMA.R_oeis_a223942_R2_H2_R1_H2_R1.H1 := by
  intro p hp h1 h2 hnp h4
  interval_cases p <;> first | (exfalso; omega) | (norm_num at hp; done) | (norm_num at hnp; done) | skip
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 2803 2 [2, 3, 467] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 2843 2 [2, 7, 7, 29] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 2851 2 [2, 3, 5, 5, 19] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨5, (by norm_num), by norm_num, primroot 2887 5 [2, 3, 13, 37] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨5, (by norm_num), by norm_num, primroot 2927 5 [2, 7, 11, 19] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 2939 2 [2, 13, 113] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨11, (by norm_num), by norm_num, primroot 2971 11 [2, 3, 3, 3, 5, 11] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 3011 2 [2, 5, 7, 43] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 3019 2 [2, 3, 503] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 3067 2 [2, 3, 7, 73] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨13, (by norm_num), by norm_num, primroot 3079 13 [2, 3, 3, 3, 3, 19] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
  · have := Fact.mk hp
    refine ⟨2, Nat.prime_two, by norm_num, primroot 3083 2 [2, 23, 67] (by norm_num) (by norm_num) ?_ ?_, by norm_num⟩
    · norm_num
      reduce_mod_char
      decide
    · intro r hr
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hr
      rcases hr with rfl | rfl | rfl <;> norm_num <;> reduce_mod_char <;> decide
