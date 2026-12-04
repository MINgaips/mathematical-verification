import Mathlib

set_option warningAsError true

theorem algebra_smoke (x y : ℝ) : (x + y)^2 = x^2 + 2*x*y + y^2 := by ring

theorem rational_smoke : (3 : ℚ) / 4 + 1 / 4 = 1 := by norm_num

#print axioms algebra_smoke
#print axioms rational_smoke
