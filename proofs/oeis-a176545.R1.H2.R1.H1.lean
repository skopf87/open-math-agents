import OMAReductions.R_oeis_a176545_R1_H2_R1

-- Step oeis-a176545.R1.H2.R1.H1: hypothesis H1 of reduction oeis-a176545.R1.H2.R1
-- Credit: @skopf87
-- For odd k in (45, 100], p = 2k^2 + 14k + 5 is prime only for k = 47, 59, 77, 87, 89
-- (p = 5081, 7793, 12941, 16361, 17093); the other odd k give a composite p (norm_num).
-- For each prime p an explicit proper divisor d of 2^p - 1 is given, with (2 : ZMod d)^p = 1
-- checked by reduce_mod_char. The divisors of 2^5081 - 1 and 2^17093 - 1 are the factors recorded
-- on factordb.com; the others were found by trial division over d = 2 j p + 1.

private lemma mersenne_not_prime (p d K : ℕ) (hd : (2 : ZMod d) ^ p = 1) (h1 : 1 < d)
    (hK : d + 1 < 2 ^ K) (hKp : K ≤ p) : ¬ (2 ^ p - 1).Prime := by
  intro hP
  have hle : 1 ≤ 2 ^ p := Nat.one_le_two_pow
  have hKp' : 2 ^ K ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) hKp
  have hdvd : d ∣ 2 ^ p - 1 := by
    have hz : ((2 ^ p - 1 : ℕ) : ZMod d) = 0 := by
      rw [Nat.cast_sub hle]
      push_cast
      rw [hd]
      ring
    exact (ZMod.natCast_eq_zero_iff _ _).mp hz
  have := hP.eq_one_or_self_of_dvd d hdvd
  omega

theorem OMA.solution : OMA.R_oeis_a176545_R1_H2_R1.H1 := by
  intro k h45 h100 hodd hp
  interval_cases k <;> first | (exfalso; omega) | (norm_num at hp; done) | skip
  · rw [show 2 * 47 ^ 2 + 14 * 47 + 5 = 5081 by norm_num]
    exact mersenne_not_prime 5081 40911503911841 46
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · rw [show 2 * 59 ^ 2 + 14 * 59 + 5 = 7793 by norm_num]
    exact mersenne_not_prime 7793 4847218054303 43
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · rw [show 2 * 77 ^ 2 + 14 * 77 + 5 = 12941 by norm_num]
    exact mersenne_not_prime 12941 103529 17
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · rw [show 2 * 87 ^ 2 + 14 * 87 + 5 = 16361 by norm_num]
    exact mersenne_not_prime 16361 9816601 24
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · rw [show 2 * 89 ^ 2 + 14 * 89 + 5 = 17093 by norm_num]
    exact mersenne_not_prime 17093 8522244301146113 53
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
