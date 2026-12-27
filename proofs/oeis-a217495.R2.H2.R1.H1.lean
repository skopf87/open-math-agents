import OMAReductions.R_oeis_a217495_R2_H2_R1

-- Step oeis-a217495.R2.H2.R1.H1: hypothesis H1 of reduction oeis-a217495.R2.H2.R1
-- Credit: @skopf87
-- The odd n in (20, 100] with n % 3 = 2 are 23, 29, ..., 95. For 35, 41, 47, 53, 65, 71, 77, 83, 89
-- the value f n is composite. For n = 23, 29, 59, 95 (f n = 2137, 3037, 9697, 22441) an explicit
-- proper divisor d of 2 ^ f n - 1 is given, with (2 : ZMod d) ^ f n = 1 checked by reduce_mod_char.
-- The 63-digit divisor of 2 ^ 2137 - 1 is the ECM factor recorded on factordb.com; the other three
-- were found by trial division over d = 2 k p + 1.

open OMA.S_oeis_a217495

private lemma mersenne_not_prime (p d k : ℕ) (hd : (2 : ZMod d) ^ p = 1) (h1 : 1 < d)
    (hk : d + 1 < 2 ^ k) (hkp : k ≤ p) : ¬ (2 ^ p - 1).Prime := by
  intro hP
  have hle : 1 ≤ 2 ^ p := Nat.one_le_two_pow
  have hkp' : 2 ^ k ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) hkp
  have hdvd : d ∣ 2 ^ p - 1 := by
    have hz : ((2 ^ p - 1 : ℕ) : ZMod d) = 0 := by
      rw [Nat.cast_sub hle]
      push_cast
      rw [hd]
      ring
    exact (ZMod.natCast_eq_zero_iff _ _).mp hz
  have := hP.eq_one_or_self_of_dvd d hdvd
  omega

theorem OMA.solution : OMA.R_oeis_a217495_R2_H2_R1.H1 := by
  intro n h20 h100 h3 hodd hp
  have hodd' : n % 2 = 1 := Nat.odd_iff.mp hodd
  interval_cases n <;> first | (exfalso; omega) | skip
  · rw [show f 23 = 2137 by unfold f; norm_num]
    exact mersenne_not_prime 2137 434527865148151913428610180914321766584011558417928142522774921 209
      (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · rw [show f 29 = 3037 by unfold f; norm_num]
    exact mersenne_not_prime 3037 18223 15 (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · rw [show f 59 = 9697 by unfold f; norm_num]
    exact mersenne_not_prime 9697 724126946527 40 (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · exact absurd hp (by unfold f; norm_num)
  · rw [show f 95 = 22441 by unfold f; norm_num]
    exact mersenne_not_prime 22441 6030053068889 43 (by reduce_mod_char) (by norm_num) (by norm_num) (by norm_num)
