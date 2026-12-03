import Mathlib.Data.List.Basic

/-!
# Memory of uniformly random Dyck paths

Source: https://mathoverflow.net/questions/127029 (Alex R., CC BY-SA).
Credit: @skopf87

The uniform measure is encoded by counting words. The asymptotic question is
interpreted uniformly over extendable prefixes, for k/n and k/t tending to
zero. Steps are one-indexed in the theorem. The requested extension to regular
graphs and the question about a more explicit rate are not asserted here.
-/

namespace OMA.S_mo_127029

/-- All Boolean words of a given length, each listed once. -/
def words : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (words n).flatMap (fun w => [false :: w, true :: w])

/-- Test the Dyck condition from the given height. True is an up-step. -/
def balancedFrom : Nat → List Bool → Bool
  | h, [] => h == 0
  | h, true :: w => balancedFrom (h + 1) w
  | 0, false :: _ => false
  | h + 1, false :: w => balancedFrom h w

def dyckWords (n : Nat) : List (List Bool) :=
  (words (2 * n)).filter (balancedFrom 0)

def completions (n : Nat) (initial : List Bool) : List (List Bool) :=
  (dyckWords n).filter (fun w => w.take initial.length == initial)

def stepCount (ws : List (List Bool)) (t : Nat) (x : Bool) : Nat :=
  (ws.filter (fun w => w[t - 1]? == some x)).length

/-- Uniform asymptotic loss of dependence on the prescribed initial steps.
The two inequalities together say that the absolute difference of the
conditional and unconditional probabilities is at most 1/e. -/
theorem main :
    ∀ e : Nat, 0 < e → ∃ N R : Nat, 0 < R ∧
      ∀ (n t : Nat) (initial : List Bool) (x : Bool),
        N ≤ n → initial.length < t → t ≤ 2 * n →
        R * initial.length ≤ n → R * initial.length ≤ t →
        let all := dyckWords n
        let conditioned := completions n initial
        0 < conditioned.length →
        let a := stepCount conditioned t x * all.length
        let b := stepCount all t x * conditioned.length
        let denom := conditioned.length * all.length
        e * a ≤ e * b + denom ∧ e * b ≤ e * a + denom := by
  sorry

end OMA.S_mo_127029


