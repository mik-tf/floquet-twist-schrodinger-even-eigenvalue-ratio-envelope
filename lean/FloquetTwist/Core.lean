module

public import Mathlib

@[expose] public section

/-!
# Core Formalized Lemmas for Sharp Even-Index Floquet Eigenvalue Ratio Envelope

Proves with zero `sorry` and strictly standard axioms:
1. `sin_abs_mul_le` and `sin_abs_mul_lt`: integer sine domination and strictness off `πℤ`.
2. `prufer_subsolution_ineq`: pointwise modified Prüfer subsolution drift comparison.
3. `sl2_cover_identity_two` and `sl2_cover_identity`: exact `(n + 1)`-fold `SL(2, ℝ)`
   cover identity `M ^ (n + 1) = 1` for even `n ≥ 2` at `tr M = 2 cos(nπ / (n + 1))`.
4. `twist_envelope_lemma`: sharp real-analysis envelope theorem with strictness above `b_n`
   and strictness below `b_n` when the `b_n`-inequality is strict.
5. `odd_index_counterexample`: free-spectrum violation for `n = 3`.
-/

namespace FloquetTwist

open Real Matrix

theorem sin_abs_mul_le (n : ℕ) (t : ℝ) :
    |Real.sin ((n : ℝ) * t)| ≤ (n : ℝ) * |Real.sin t| := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hcast : ((n + 1 : ℕ) : ℝ) * t = (n : ℝ) * t + t := by push_cast; ring
    rw [hcast, Real.sin_add]
    have h1 : |Real.sin ((n : ℝ) * t) * Real.cos t + Real.cos ((n : ℝ) * t) * Real.sin t| ≤
        |Real.sin ((n : ℝ) * t) * Real.cos t| + |Real.cos ((n : ℝ) * t) * Real.sin t| :=
      abs_add_le _ _
    have h2 : |Real.sin ((n : ℝ) * t) * Real.cos t| =
        |Real.sin ((n : ℝ) * t)| * |Real.cos t| := abs_mul _ _
    have h3 : |Real.cos ((n : ℝ) * t) * Real.sin t| =
        |Real.cos ((n : ℝ) * t)| * |Real.sin t| := abs_mul _ _
    have h4 : |Real.sin ((n : ℝ) * t)| * |Real.cos t| ≤ |Real.sin ((n : ℝ) * t)| * 1 :=
      mul_le_mul_of_nonneg_left (Real.abs_cos_le_one t) (abs_nonneg _)
    have h5 : |Real.cos ((n : ℝ) * t)| * |Real.sin t| ≤ 1 * |Real.sin t| :=
      mul_le_mul_of_nonneg_right (Real.abs_cos_le_one ((n : ℝ) * t)) (abs_nonneg _)
    have hsum : ((n + 1 : ℕ) : ℝ) * |Real.sin t| = (n : ℝ) * |Real.sin t| + |Real.sin t| := by
      push_cast; ring
    linarith

theorem sin_abs_mul_lt (n : ℕ) (t : ℝ) (hn : 2 ≤ n) (hsin : Real.sin t ≠ 0) :
    |Real.sin ((n : ℝ) * t)| < (n : ℝ) * |Real.sin t| := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le' hn
  have hcast : ((m + 2 : ℕ) : ℝ) * t = ((m + 1 : ℕ) : ℝ) * t + t := by push_cast; ring
  rw [hcast, Real.sin_add]
  have hsin_pos : 0 < |Real.sin t| := abs_pos.mpr hsin
  have hcos_sq : (Real.cos t) ^ 2 < 1 := by
    have hsq := Real.sin_sq_add_cos_sq t
    have hsp : 0 < (Real.sin t) ^ 2 := sq_pos_of_ne_zero hsin
    linarith
  have hcos_lt : |Real.cos t| < 1 := by
    rw [← sq_lt_one_iff_abs_lt_one]
    exact hcos_sq
  have hm1_pos : (0 : ℝ) < ((m + 1 : ℕ) : ℝ) := by positivity
  have hle : |Real.sin (((m + 1 : ℕ) : ℝ) * t)| ≤ ((m + 1 : ℕ) : ℝ) * |Real.sin t| :=
    sin_abs_mul_le (m + 1) t
  have hterm1 : |Real.sin (((m + 1 : ℕ) : ℝ) * t)| * |Real.cos t| <
      ((m + 1 : ℕ) : ℝ) * |Real.sin t| := by
    calc |Real.sin (((m + 1 : ℕ) : ℝ) * t)| * |Real.cos t|
        ≤ (((m + 1 : ℕ) : ℝ) * |Real.sin t|) * |Real.cos t| :=
          mul_le_mul_of_nonneg_right hle (abs_nonneg _)
      _ < (((m + 1 : ℕ) : ℝ) * |Real.sin t|) * 1 :=
          mul_lt_mul_of_pos_left hcos_lt (mul_pos hm1_pos hsin_pos)
      _ = ((m + 1 : ℕ) : ℝ) * |Real.sin t| := mul_one _
  have h1 : |Real.sin (((m + 1 : ℕ) : ℝ) * t) * Real.cos t +
      Real.cos (((m + 1 : ℕ) : ℝ) * t) * Real.sin t| ≤
      |Real.sin (((m + 1 : ℕ) : ℝ) * t)| * |Real.cos t| +
      |Real.cos (((m + 1 : ℕ) : ℝ) * t)| * |Real.sin t| := by
    calc |Real.sin (((m + 1 : ℕ) : ℝ) * t) * Real.cos t +
          Real.cos (((m + 1 : ℕ) : ℝ) * t) * Real.sin t|
        ≤ |Real.sin (((m + 1 : ℕ) : ℝ) * t) * Real.cos t| +
          |Real.cos (((m + 1 : ℕ) : ℝ) * t) * Real.sin t| := abs_add_le _ _
      _ = |Real.sin (((m + 1 : ℕ) : ℝ) * t)| * |Real.cos t| +
          |Real.cos (((m + 1 : ℕ) : ℝ) * t)| * |Real.sin t| := by simp [abs_mul]
  have h2 : |Real.cos (((m + 1 : ℕ) : ℝ) * t)| * |Real.sin t| ≤ 1 * |Real.sin t| :=
    mul_le_mul_of_nonneg_right (Real.abs_cos_le_one _) (abs_nonneg _)
  have hsum : ((m + 2 : ℕ) : ℝ) * |Real.sin t| = ((m + 1 : ℕ) : ℝ) * |Real.sin t| + |Real.sin t| := by
    push_cast; ring
  linarith

theorem prufer_subsolution_ineq (n : ℕ) (V k t : ℝ)
    (hn : 1 ≤ n) (hV : 0 ≤ V) (hk : 0 < k) :
    (n : ℝ) * (k - (V / k) * (Real.sin t) ^ 2) ≤
      (n : ℝ) * k - (V / ((n : ℝ) * k)) * (Real.sin ((n : ℝ) * t)) ^ 2 := by
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (by omega)
  have hsin_le : |Real.sin ((n : ℝ) * t)| ≤ (n : ℝ) * |Real.sin t| := sin_abs_mul_le n t
  have hsq_le : (Real.sin ((n : ℝ) * t)) ^ 2 ≤ (n : ℝ) ^ 2 * (Real.sin t) ^ 2 := by
    have h1 : (Real.sin ((n : ℝ) * t)) ^ 2 = |Real.sin ((n : ℝ) * t)| ^ 2 := (sq_abs _).symm
    have h2 : ((n : ℝ) * |Real.sin t|) ^ 2 = (n : ℝ) ^ 2 * (Real.sin t) ^ 2 := by
      rw [mul_pow, sq_abs]
    rw [h1, ← h2]
    exact sq_le_sq' (by linarith [abs_nonneg (Real.sin ((n : ℝ) * t)), mul_nonneg hn_pos.le (abs_nonneg (Real.sin t))]) hsin_le
  have hcoeff : 0 ≤ V / ((n : ℝ) * k) := div_nonneg hV (mul_pos hn_pos hk).le
  have hmul : (V / ((n : ℝ) * k)) * (Real.sin ((n : ℝ) * t)) ^ 2 ≤
      (V / ((n : ℝ) * k)) * ((n : ℝ) ^ 2 * (Real.sin t) ^ 2) :=
    mul_le_mul_of_nonneg_left hsq_le hcoeff
  have heq : (n : ℝ) * (k - (V / k) * (Real.sin t) ^ 2) =
      (n : ℝ) * k - (V / ((n : ℝ) * k)) * ((n : ℝ) ^ 2 * (Real.sin t) ^ 2) := by
    field_simp [hn_pos.ne', hk.ne']
  linarith

private lemma cayley_hamilton_two (M : Matrix (Fin 2) (Fin 2) ℝ) :
    M ^ 2 = M.trace • M - M.det • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;>
    ring

theorem sl2_cover_identity_two (M : Matrix (Fin 2) (Fin 2) ℝ)
    (hdet : M.det = 1) (htr : M.trace = -1) :
    M ^ 2 + M + 1 = 0 ∧ M ^ 3 = 1 := by
  have hch := cayley_hamilton_two M
  rw [hdet, htr] at hch
  have hquad : M ^ 2 + M + 1 = 0 := by
    ext i j
    have hij := congrFun (congrFun hch i) j
    simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, Matrix.one_apply,
      Matrix.add_apply, Matrix.zero_apply] at hij ⊢
    linarith
  refine ⟨hquad, ?_⟩
  calc M ^ 3 = M ^ 2 * M := by noncomm_ring
    _ = (-M - 1) * M := by
      have hsq : M ^ 2 = -M - 1 := by
        calc M ^ 2 = (M ^ 2 + M + 1) - M - 1 := by abel
          _ = 0 - M - 1 := by rw [hquad]
          _ = -M - 1 := by abel
      rw [hsq]
    _ = -(M ^ 2) - M := by noncomm_ring
    _ = -(-M - 1) - M := by
      have hsq : M ^ 2 = -M - 1 := by
        calc M ^ 2 = (M ^ 2 + M + 1) - M - 1 := by abel
          _ = 0 - M - 1 := by rw [hquad]
          _ = -M - 1 := by abel
      rw [hsq]
    _ = 1 := by abel

private lemma sl2_chebyshev_step (k : ℕ) (θ : ℝ) (M : Matrix (Fin 2) (Fin 2) ℝ)
    (hdet : M.det = 1) (htr : M.trace = 2 * Real.cos θ) :
    Real.sin θ • M ^ (k + 1) =
      Real.sin (((k + 1 : ℕ) : ℝ) * θ) • M -
        Real.sin ((k : ℝ) * θ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  induction k with
  | zero =>
    simp
  | succ k ih =>
    have hch : M ^ 2 = (2 * Real.cos θ) • M - (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
      have hc := cayley_hamilton_two M
      rwa [hdet, htr, one_smul] at hc
    have htrig : Real.sin (((k + 2 : ℕ) : ℝ) * θ) + Real.sin ((k : ℝ) * θ) =
        2 * Real.sin (((k + 1 : ℕ) : ℝ) * θ) * Real.cos θ := by
      have ha : ((k + 2 : ℕ) : ℝ) * θ = ((k + 1 : ℕ) : ℝ) * θ + θ := by push_cast; ring
      have hb : (k : ℝ) * θ = ((k + 1 : ℕ) : ℝ) * θ - θ := by push_cast; ring
      rw [ha, hb, Real.sin_add, Real.sin_sub]
      ring
    calc Real.sin θ • M ^ (k + 2)
        = (Real.sin θ • M ^ (k + 1)) * M := by
          rw [pow_succ, smul_mul_assoc]
      _ = (Real.sin (((k + 1 : ℕ) : ℝ) * θ) • M -
            Real.sin ((k : ℝ) * θ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) * M := by
          rw [ih]
      _ = Real.sin (((k + 1 : ℕ) : ℝ) * θ) • M ^ 2 -
            Real.sin ((k : ℝ) * θ) • M := by
          rw [sub_mul, smul_mul_assoc, smul_mul_assoc, one_mul, ← sq]
      _ = Real.sin (((k + 1 : ℕ) : ℝ) * θ) • ((2 * Real.cos θ) • M - 1) -
            Real.sin ((k : ℝ) * θ) • M := by
          rw [hch]
      _ = (2 * Real.sin (((k + 1 : ℕ) : ℝ) * θ) * Real.cos θ - Real.sin ((k : ℝ) * θ)) • M -
            Real.sin (((k + 1 : ℕ) : ℝ) * θ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
          rw [smul_sub, smul_smul]
          ext i j
          simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, Matrix.one_apply]
          ring
      _ = Real.sin (((k + 2 : ℕ) : ℝ) * θ) • M -
            Real.sin (((k + 1 : ℕ) : ℝ) * θ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
          have hcoef : 2 * Real.sin (((k + 1 : ℕ) : ℝ) * θ) * Real.cos θ - Real.sin ((k : ℝ) * θ) =
              Real.sin (((k + 2 : ℕ) : ℝ) * θ) := by linarith
          rw [hcoef]

theorem sl2_cover_identity (n : ℕ) (M : Matrix (Fin 2) (Fin 2) ℝ)
    (hn : 2 ≤ n) (heven : Even n) (hdet : M.det = 1)
    (htr : M.trace = 2 * Real.cos ((n : ℝ) * Real.pi / ((n : ℝ) + 1))) :
    M ^ (n + 1) = 1 := by
  set θ : ℝ := (n : ℝ) * Real.pi / ((n : ℝ) + 1)
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
  have hn1_pos : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hθ_pos : 0 < θ := div_pos (mul_pos hn_pos Real.pi_pos) hn1_pos
  have hθ_lt : θ < Real.pi := by
    rw [div_lt_iff₀ hn1_pos]
    nlinarith [Real.pi_pos]
  have hsin_ne : Real.sin θ ≠ 0 := (Real.sin_pos_of_pos_of_lt_pi hθ_pos hθ_lt).ne'
  have hstep := sl2_chebyshev_step n θ M hdet htr
  have hmul_np1 : ((n + 1 : ℕ) : ℝ) * θ = (n : ℝ) * Real.pi := by
    dsimp [θ]
    push_cast
    field_simp [hn1_pos.ne']
  have hmul_n : (n : ℝ) * θ = (n : ℝ) * Real.pi - θ := by
    dsimp [θ]
    field_simp [hn1_pos.ne']
    ring
  have hsin_np1 : Real.sin (((n + 1 : ℕ) : ℝ) * θ) = 0 := by
    rw [hmul_np1]
    exact Real.sin_nat_mul_pi n
  have hsin_n : Real.sin ((n : ℝ) * θ) = -Real.sin θ := by
    rw [hmul_n, Real.sin_sub, Real.sin_nat_mul_pi, Real.cos_nat_mul_pi]
    obtain ⟨k, rfl⟩ := heven
    have hpow : (-1 : ℝ) ^ (k + k) = 1 := by
      rw [← two_mul, pow_mul]
      norm_num
    rw [hpow]
    ring
  rw [hsin_np1, hsin_n, zero_smul, zero_sub, neg_smul, neg_neg] at hstep
  exact smul_right_injective (Matrix (Fin 2) (Fin 2) ℝ) hsin_ne (by simpa using hstep)

theorem twist_envelope_lemma (n : ℕ) (L : ℝ) (f g : ℝ → ℝ)
    (hn : 2 ≤ n) (hL : 0 < L)
    (hf_pos : ∀ t ∈ Set.Ioo 0 Real.pi, 0 < f t)
    (hg_pos : ∀ t ∈ Set.Ioo 0 Real.pi, 0 < g t)
    (hf_mono : StrictMonoOn f (Set.Ioo 0 Real.pi))
    (hg_anti : StrictAntiOn g (Set.Ioo 0 Real.pi))
    (hg_lip : ∀ t ∈ Set.Ioo 0 Real.pi,
      g t ≤ g ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) + |t - (n : ℝ) * Real.pi / ((n : ℝ) + 1)| / L)
    (hf_div : ∀ t ∈ Set.Ioo 0 Real.pi, t ≤ (n : ℝ) * Real.pi / ((n : ℝ) + 1) →
      f ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) / ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) ≤ f t / t)
    (hf_b : (n : ℝ) * Real.pi / ((n : ℝ) + 1) / L ≤ f ((n : ℝ) * Real.pi / ((n : ℝ) + 1)))
    (hg_b : g ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) ≤ (n : ℝ) * f ((n : ℝ) * Real.pi / ((n : ℝ) + 1))) :
    (∀ t ∈ Set.Ioo 0 Real.pi,
      (g t / f t) ^ 2 ≤ max ((n : ℝ) ^ 2) ((((n : ℝ) * Real.pi - t) / t) ^ 2)) ∧
    (∀ t ∈ Set.Ioo ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) Real.pi,
      (g t / f t) ^ 2 < (n : ℝ) ^ 2) ∧
    (g ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) < (n : ℝ) * f ((n : ℝ) * Real.pi / ((n : ℝ) + 1)) →
      ∀ t ∈ Set.Ioc 0 ((n : ℝ) * Real.pi / ((n : ℝ) + 1)),
        (g t / f t) ^ 2 < (((n : ℝ) * Real.pi - t) / t) ^ 2) := by
  set b : ℝ := (n : ℝ) * Real.pi / ((n : ℝ) + 1)
  have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
  have hn1_pos : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hb_pos : 0 < b := div_pos (mul_pos hn_pos Real.pi_pos) hn1_pos
  have hb_lt : b < Real.pi := by
    rw [div_lt_iff₀ hn1_pos]
    nlinarith [Real.pi_pos]
  have hb_mem : b ∈ Set.Ioo 0 Real.pi := ⟨hb_pos, hb_lt⟩
  have hfb_pos : 0 < f b := hf_pos b hb_mem
  have hnb_eq : ((n : ℝ) + 1) * b = (n : ℝ) * Real.pi := by
    dsimp [b]; field_simp [hn1_pos.ne']
  have habove : ∀ t ∈ Set.Ioo b Real.pi, (g t / f t) ^ 2 < (n : ℝ) ^ 2 := by
    intro t ht
    have ht_mem : t ∈ Set.Ioo 0 Real.pi := ⟨lt_trans hb_pos ht.1, ht.2⟩
    have hft_pos : 0 < f t := hf_pos t ht_mem
    have hgt_pos : 0 < g t := hg_pos t ht_mem
    have h1 : f b < f t := hf_mono hb_mem ht_mem ht.1
    have h2 : g t < g b := hg_anti hb_mem ht_mem ht.1
    have hratio : g t / f t < (n : ℝ) := by
      rw [div_lt_iff₀ hft_pos]
      have hmul : (n : ℝ) * f b < (n : ℝ) * f t := mul_lt_mul_of_pos_left h1 hn_pos
      linarith
    have hratio_pos : 0 < g t / f t := div_pos hgt_pos hft_pos
    exact sq_lt_sq' (by linarith) hratio
  have hbelow_strict : g b < (n : ℝ) * f b → ∀ t ∈ Set.Ioc 0 b,
      (g t / f t) ^ 2 < (((n : ℝ) * Real.pi - t) / t) ^ 2 := by
    intro hstrict t ht
    have ht_mem : t ∈ Set.Ioo 0 Real.pi := ⟨ht.1, lt_of_le_of_lt ht.2 hb_lt⟩
    have hft_pos : 0 < f t := hf_pos t ht_mem
    have hgt_pos : 0 < g t := hg_pos t ht_mem
    have h1L : 1 / L ≤ f b / b := by
      rw [div_le_div_iff₀ hL hb_pos]
      have : b / L ≤ f b := hf_b
      rw [div_le_iff₀ hL] at this
      linarith
    have habs : |t - b| = b - t := by
      rw [abs_of_nonpos (sub_nonpos.mpr ht.2)]
      ring
    have hlip := hg_lip t ht_mem
    rw [habs] at hlip
    have hb_sub : 0 ≤ b - t := sub_nonneg.mpr ht.2
    have hstep1 : g t < (n : ℝ) * f b + (b - t) / L := by linarith
    have hstep2 : (b - t) / L ≤ (b - t) * (f b / b) := by
      have : (b - t) / L = (b - t) * (1 / L) := by ring
      rw [this]
      exact mul_le_mul_of_nonneg_left h1L hb_sub
    have hstep3 : (n : ℝ) * f b + (b - t) * (f b / b) = ((n : ℝ) * Real.pi - t) * (f b / b) := by
      have : (n : ℝ) * b + (b - t) = (n : ℝ) * Real.pi - t := by linarith
      calc (n : ℝ) * f b + (b - t) * (f b / b)
          = ((n : ℝ) * b + (b - t)) * (f b / b) := by field_simp [hb_pos.ne']
        _ = ((n : ℝ) * Real.pi - t) * (f b / b) := by rw [this]
    have hnum_pos : 0 < (n : ℝ) * Real.pi - t := by
      have : t < (n : ℝ) * Real.pi := by nlinarith [ht.2, hb_lt]
      linarith
    have hdiv := hf_div t ht_mem ht.2
    have hstep4 : ((n : ℝ) * Real.pi - t) * (f b / b) ≤ ((n : ℝ) * Real.pi - t) * (f t / t) :=
      mul_le_mul_of_nonneg_left hdiv hnum_pos.le
    have hgt_lt : g t < ((n : ℝ) * Real.pi - t) * (f t / t) := by linarith
    have hratio : g t / f t < ((n : ℝ) * Real.pi - t) / t := by
      rw [div_lt_iff₀ hft_pos]
      have : ((n : ℝ) * Real.pi - t) * (f t / t) = (((n : ℝ) * Real.pi - t) / t) * f t := by
        field_simp [ht.1.ne', hft_pos.ne']
      linarith
    have hratio_pos : 0 < g t / f t := div_pos hgt_pos hft_pos
    exact sq_lt_sq' (by linarith) hratio
  have hbelow_le : ∀ t ∈ Set.Ioc 0 b,
      (g t / f t) ^ 2 ≤ (((n : ℝ) * Real.pi - t) / t) ^ 2 := by
    intro t ht
    rcases eq_or_lt_of_le hg_b with heq | hlt
    · have ht_mem : t ∈ Set.Ioo 0 Real.pi := ⟨ht.1, lt_of_le_of_lt ht.2 hb_lt⟩
      have hft_pos : 0 < f t := hf_pos t ht_mem
      have hgt_pos : 0 < g t := hg_pos t ht_mem
      have h1L : 1 / L ≤ f b / b := by
        rw [div_le_div_iff₀ hL hb_pos]
        have : b / L ≤ f b := hf_b
        rw [div_le_iff₀ hL] at this
        linarith
      have habs : |t - b| = b - t := by
        rw [abs_of_nonpos (sub_nonpos.mpr ht.2)]
        ring
      have hlip := hg_lip t ht_mem
      rw [habs, heq] at hlip
      have hb_sub : 0 ≤ b - t := sub_nonneg.mpr ht.2
      have hstep2 : (b - t) / L ≤ (b - t) * (f b / b) := by
        have : (b - t) / L = (b - t) * (1 / L) := by ring
        rw [this]
        exact mul_le_mul_of_nonneg_left h1L hb_sub
      have hstep3 : (n : ℝ) * f b + (b - t) * (f b / b) = ((n : ℝ) * Real.pi - t) * (f b / b) := by
        have : (n : ℝ) * b + (b - t) = (n : ℝ) * Real.pi - t := by linarith
        calc (n : ℝ) * f b + (b - t) * (f b / b)
            = ((n : ℝ) * b + (b - t)) * (f b / b) := by field_simp [hb_pos.ne']
          _ = ((n : ℝ) * Real.pi - t) * (f b / b) := by rw [this]
      have hnum_pos : 0 < (n : ℝ) * Real.pi - t := by
        have : t < (n : ℝ) * Real.pi := by nlinarith [ht.2, hb_lt]
        linarith
      have hdiv := hf_div t ht_mem ht.2
      have hstep4 : ((n : ℝ) * Real.pi - t) * (f b / b) ≤ ((n : ℝ) * Real.pi - t) * (f t / t) :=
        mul_le_mul_of_nonneg_left hdiv hnum_pos.le
      have hgt_le : g t ≤ ((n : ℝ) * Real.pi - t) * (f t / t) := by linarith
      have hratio : g t / f t ≤ ((n : ℝ) * Real.pi - t) / t := by
        rw [div_le_iff₀ hft_pos]
        have : ((n : ℝ) * Real.pi - t) * (f t / t) = (((n : ℝ) * Real.pi - t) / t) * f t := by
          field_simp [ht.1.ne', hft_pos.ne']
        linarith
      have hratio_pos : 0 < g t / f t := div_pos hgt_pos hft_pos
      exact sq_le_sq' (by linarith) hratio
    · exact (hbelow_strict hlt t ht).le
  refine ⟨?_, habove, hbelow_strict⟩
  intro t ht
  rcases le_or_gt t b with htb | hbt
  · exact le_trans (hbelow_le t ⟨ht.1, htb⟩) (le_max_right _ _)
  · exact le_trans (habove t ⟨hbt, ht.2⟩).le (le_max_left _ _)

theorem odd_index_counterexample (θ : ℝ) (h0 : 0 < θ) (hpi : θ < Real.pi) :
    (9 < ((2 * Real.pi + θ) / θ) ^ 2) ∧
    (Real.pi / 2 < θ → ((3 * Real.pi - θ) / θ) ^ 2 < ((2 * Real.pi + θ) / θ) ^ 2) := by
  refine ⟨?_, ?_⟩
  · have hratio : (3 : ℝ) < (2 * Real.pi + θ) / θ := by
      rw [lt_div_iff₀ h0]
      linarith
    have hsq : (3 : ℝ) ^ 2 < ((2 * Real.pi + θ) / θ) ^ 2 :=
      sq_lt_sq' (by linarith) hratio
    norm_num at hsq
    exact hsq
  · intro hhalf
    have hnum : (3 * Real.pi - θ) / θ < (2 * Real.pi + θ) / θ := by
      rw [div_lt_div_iff_of_pos_right h0]
      linarith
    have hpos : 0 < (3 * Real.pi - θ) / θ := by
      apply div_pos _ h0
      linarith
    exact sq_lt_sq' (by linarith) hnum

end FloquetTwist
