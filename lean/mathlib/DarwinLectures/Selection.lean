import Mathlib

/-!
# Lecture I: a regular result from unguided variation

One haploid locus, two alleles, an infinitely large population, constant fitnesses
`w₁ > w₂ > 0`. If the favoured allele has frequency `p`, its frequency after one
round of selection is `p w₁ / (p w₁ + (1 - p) w₂)`.

The iteration and the limit (frequency rises every generation and tends to 1) are
already proved in `drewarrowood/darwin-lean-selection` (`haploidIter_strict_step`,
`haploidIter_tendsTo_one`) in the form `p (1 + s) / (1 + s p)`. This file proves the
step in the two-fitness form and shows the two forms agree with `s = w₁ / w₂ - 1`, so
those results apply. It also proves the iterated rise over the reals with Mathlib.
-/

namespace DarwinLectures

/-- Frequency of the favoured allele after one round of selection. -/
noncomputable def step (w₁ w₂ p : ℝ) : ℝ := p * w₁ / (p * w₁ + (1 - p) * w₂)

theorem step_denom_pos {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) : 0 < p * w₁ + (1 - p) * w₂ := by
  have : 0 < 1 - p := by linarith
  have : 0 < w₁ := by linarith
  positivity

/-- One round of selection raises the favoured allele's frequency. -/
theorem selection_raises_frequency {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) : p < step w₁ w₂ p := by
  have hD := step_denom_pos h₂ h₁ hp hp1
  unfold step
  rw [lt_div_iff₀ hD]
  have : 0 < p * (1 - p) * (w₁ - w₂) := by
    have : 0 < 1 - p := by linarith
    have : 0 < w₁ - w₂ := by linarith
    positivity
  nlinarith

/-- The new frequency stays strictly below 1: the other allele is not lost in finite time. -/
theorem step_lt_one {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) : step w₁ w₂ p < 1 := by
  have hD := step_denom_pos h₂ h₁ hp hp1
  unfold step
  rw [div_lt_one hD]
  have : 0 < (1 - p) * w₂ := by
    have : 0 < 1 - p := by linarith
    positivity
  linarith

/-- With equal fitnesses nothing changes: selection needs a difference in fitness. -/
theorem step_neutral {w p : ℝ} (hw : 0 < w) : step w w p = p := by
  unfold step
  have : p * w + (1 - p) * w = w := by ring
  rw [this, mul_div_assoc, div_self hw.ne', mul_one]

/-- The two-fitness form equals the `1 + s` form of `darwin-lean-selection`, with
`s = w₁ / w₂ - 1`. -/
theorem step_eq_relative {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) :
    step w₁ w₂ p = p * (1 + (w₁ / w₂ - 1)) / (1 + (w₁ / w₂ - 1) * p) := by
  unfold step
  have h₂' : w₂ ≠ 0 := h₂.ne'
  have e1 : p * (1 + (w₁ / w₂ - 1)) = (p * w₁) / w₂ := by field_simp; ring
  have e2 : 1 + (w₁ / w₂ - 1) * p = (p * w₁ + (1 - p) * w₂) / w₂ := by field_simp; ring
  rw [e1, e2, div_div_div_cancel_right₀ h₂']

/-- Frequency after `n` generations. -/
noncomputable def iter (w₁ w₂ p : ℝ) : ℕ → ℝ
  | 0 => p
  | n + 1 => step w₁ w₂ (iter w₁ w₂ p n)

theorem iter_bounds {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) (n : ℕ) : 0 < iter w₁ w₂ p n ∧ iter w₁ w₂ p n < 1 := by
  induction n with
  | zero => exact ⟨hp, hp1⟩
  | succ n ih =>
    exact ⟨lt_trans ih.1 (selection_raises_frequency h₂ h₁ ih.1 ih.2),
      step_lt_one h₂ h₁ ih.1 ih.2⟩

/-- Every generation the frequency rises: the result is regular, though the variant
arose by chance. -/
theorem iter_strictMono {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) : StrictMono (iter w₁ w₂ p) := by
  apply strictMono_nat_of_lt_succ
  intro n
  have b := iter_bounds h₂ h₁ hp hp1 n
  exact selection_raises_frequency h₂ h₁ b.1 b.2

/-- Distance to fixation shrinks by a fixed factor each generation, after the first. -/
theorem one_sub_step {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) :
    1 - step w₁ w₂ p = (1 - p) * w₂ / (p * w₁ + (1 - p) * w₂) := by
  have hD := step_denom_pos h₂ h₁ hp hp1
  unfold step
  field_simp
  ring

/-- The frequency tends to 1. -/
theorem iter_tendsto_one {w₁ w₂ p : ℝ} (h₂ : 0 < w₂) (h₁ : w₂ < w₁)
    (hp : 0 < p) (hp1 : p < 1) :
    Filter.Tendsto (iter w₁ w₂ p) Filter.atTop (nhds 1) := by
  -- contraction factor r = w₂ / (p w₁ + (1-p) w₂) < 1, uniform since iterates ≥ p
  set D := p * w₁ + (1 - p) * w₂ with hDdef
  have hD : 0 < D := step_denom_pos h₂ h₁ hp hp1
  set r := w₂ / D with hr
  have hr0 : 0 ≤ r := by positivity
  have hDw : w₂ < D := by
    have : 0 < p * (w₁ - w₂) := by have : 0 < w₁ - w₂ := by linarith
                                   positivity
    nlinarith
  have hr1 : r < 1 := by rw [hr, div_lt_one hD]; exact hDw
  have key : ∀ n, 1 - iter w₁ w₂ p n ≤ r ^ n * (1 - p) := by
    intro n
    induction n with
    | zero => simp [iter]
    | succ n ih =>
      have b := iter_bounds h₂ h₁ hp hp1 n
      have hmono : p ≤ iter w₁ w₂ p n :=
        (iter_strictMono h₂ h₁ hp hp1).monotone (Nat.zero_le n)
      set q := iter w₁ w₂ p n with hq
      have hDq : 0 < q * w₁ + (1 - q) * w₂ := step_denom_pos h₂ h₁ b.1 b.2
      have hDle : D ≤ q * w₁ + (1 - q) * w₂ := by
        have : 0 ≤ (q - p) * (w₁ - w₂) := by
          apply mul_nonneg <;> linarith
        nlinarith
      show 1 - step w₁ w₂ q ≤ r ^ (n + 1) * (1 - p)
      rw [one_sub_step h₂ h₁ b.1 b.2]
      have h1q : 0 ≤ 1 - q := by linarith [b.2]
      calc (1 - q) * w₂ / (q * w₁ + (1 - q) * w₂)
          ≤ (1 - q) * w₂ / D := by
            apply div_le_div_of_nonneg_left (by positivity) hD hDle
        _ = r * (1 - q) := by rw [hr]; ring
        _ ≤ r * (r ^ n * (1 - p)) := by apply mul_le_mul_of_nonneg_left ih hr0
        _ = r ^ (n + 1) * (1 - p) := by ring
  have hlim : Filter.Tendsto (fun n => r ^ n * (1 - p)) Filter.atTop (nhds 0) := by
    have := (tendsto_pow_atTop_nhds_zero_of_lt_one hr0 hr1).mul_const (1 - p)
    simpa using this
  have hup : ∀ n, iter w₁ w₂ p n ≤ 1 := fun n => (iter_bounds h₂ h₁ hp hp1 n).2.le
  have hlow : ∀ n, 1 - r ^ n * (1 - p) ≤ iter w₁ w₂ p n := fun n => by linarith [key n]
  have hl : Filter.Tendsto (fun n => 1 - r ^ n * (1 - p)) Filter.atTop (nhds 1) := by
    simpa using (tendsto_const_nhds (x := (1:ℝ))).sub hlim
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le hl tendsto_const_nhds hlow hup

end DarwinLectures

#print axioms DarwinLectures.selection_raises_frequency
#print axioms DarwinLectures.step_lt_one
#print axioms DarwinLectures.step_neutral
#print axioms DarwinLectures.step_eq_relative
#print axioms DarwinLectures.iter_strictMono
#print axioms DarwinLectures.iter_tendsto_one
