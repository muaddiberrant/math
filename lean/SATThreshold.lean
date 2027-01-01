import Mathlib.Data.Nat.Bitwise

/- AGOH-LOCK: statements elaborated before any author declaration. -/
namespace AgohLock
set_option autoImplicit false
def Path : Prop :=
  ∀ (N : Nat) (x : Nat → Bool),
    x 0 = false → x N = true →
    ∃ i : Nat, i < N ∧ x i = false ∧ x (i + 1) = true

def Clash : Prop :=
  ∀ (m : Nat) (a b : Nat → Bool),
    1 ≤ m →
    a 0 = false → a 1 = false → b 0 = false → b 1 = false →
    (∀ i : Nat, 1 ≤ i → i < m →
      a i = true ∨ a (i - 1) = true ∨ a (i + 1) = false) →
    (∀ i : Nat, 1 ≤ i → i < m →
      b i = true ∨ b (i - 1) = true ∨ b (i + 1) = false) →
    (a m = true ∨ a (m - 1) = true ∨ b m = true) → False

-- A path with its first rise on the edge from 1 to 2.
example : ∃ x : Nat → Bool,
    x 0 = false ∧ x 2 = true ∧ x 1 = false ∧ x (1 + 1) = true :=
  ⟨fun i : Nat => i == 2, rfl, rfl, rfl, rfl⟩

-- At m = 2, omitting b 1 = false lets both recurrences and the final clause hold.
example : ∃ a b : Nat → Bool,
    a 0 = false ∧ a 1 = false ∧ b 0 = false ∧ b 1 = true ∧
    (∀ i : Nat, 1 ≤ i → i < 2 →
      a i = true ∨ a (i - 1) = true ∨ a (i + 1) = false) ∧
    (∀ i : Nat, 1 ≤ i → i < 2 →
      b i = true ∨ b (i - 1) = true ∨ b (i + 1) = false) ∧
    (a 2 = true ∨ a (2 - 1) = true ∨ b 2 = true) := by
  refine ⟨fun _ : Nat => false, fun i : Nat => i != 0, rfl, rfl, rfl, rfl, ?_, ?_,
    Or.inr (Or.inr rfl)⟩
  · exact fun _ _ _ => Or.inr (Or.inr rfl)
  · intro i hi _
    cases i with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 hi)
    | succ _ => exact Or.inl rfl
end AgohLock

/- AGOH-SOURCE -/
namespace Threshold

-- Path bits begin with the zero source bit and end with the complement
-- of the zero terminal literal. A transition 0 to 1 falsifies a binary.
theorem path (N : Nat) (x : Nat → Bool) (start : x 0 = false) (stop : x N = true) :
    ∃ i : Nat, i < N ∧ x i = false ∧ x (i+1) = true := by
  induction N with
  | zero => rw [start] at stop; contradiction
  | succ n ih =>
    cases h : x n with
    | false => exact ⟨n, Nat.lt_succ_self n, h, stop⟩
    | true =>
      obtain ⟨i, hi, h0, h1⟩ := ih h
      exact ⟨i, Nat.lt_succ_of_lt hi, h0, h1⟩

-- Starting with two zeros forces all later bits up to the splice to zero.
theorem zeros (m : Nat) (a : Nat → Bool) (h0 : a 0 = false) (h1 : a 1 = false)
    (rule : ∀ i : Nat, 1 ≤ i → i < m →
      (a i = true ∨ a (i-1) = true ∨ a (i+1) = false)) :
    ∀ k : Nat, k ≤ m → a k = false := by
  intro k
  induction k using Nat.strongRecOn with
  | ind k ih =>
    intro hk
    cases k with
    | zero => exact h0
    | succ i =>
      by_cases hi : i = 0
      · subst i; exact h1
      have h := rule i (by omega) hk
      rw [ih i (by omega) (by omega), ih (i-1) (by omega) (by omega)] at h
      rcases h with h | h | h
      · contradiction
      · contradiction
      · exact h

theorem clash (m : Nat) (a b : Nat → Bool) (_hm : 1 ≤ m)
    (a0 : a 0 = false) (a1 : a 1 = false)
    (b0 : b 0 = false) (b1 : b 1 = false)
    (ra : ∀ i : Nat, 1 ≤ i → i < m →
      (a i = true ∨ a (i-1) = true ∨ a (i+1) = false))
    (rb : ∀ i : Nat, 1 ≤ i → i < m →
      (b i = true ∨ b (i-1) = true ∨ b (i+1) = false))
    (join : a m = true ∨ a (m-1) = true ∨ b m = true) : False := by
  have ha := zeros m a a0 a1 ra
  have hb := zeros m b b0 b1 rb
  rw [ha m (by omega), ha (m-1) (by omega), hb m (by omega)] at join
  rcases join with h | h | h <;> contradiction

end Threshold

/- AGOH-CHECK -/
theorem _root_.AgohLock.locked_Path : _root_.AgohLock.Path :=
  @_root_.Threshold.path
#print axioms _root_.AgohLock.locked_Path
theorem _root_.AgohLock.locked_Clash : _root_.AgohLock.Clash :=
  @_root_.Threshold.clash
#print axioms _root_.AgohLock.locked_Clash
