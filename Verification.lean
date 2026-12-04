import Mathlib

-- EN: A warning must not silently turn an unfinished proof into a passing test.
-- FR : Un avertissement ne doit pas transformer une preuve inachevée en test réussi.
set_option warningAsError true

/-- EN: Check a familiar polynomial identity over the real numbers.
    FR : Vérifie une identité polynomiale classique dans les réels. -/
theorem algebra_smoke (x y : ℝ) :
    (x + y)^2 = x^2 + 2*x*y + y^2 := by
  ring

/-- EN: Check an exact rational calculation, without floating-point rounding.
    FR : Vérifie un calcul rationnel exact, sans arrondi numérique. -/
theorem rational_smoke : (3 : ℚ) / 4 + 1 / 4 = 1 := by
  norm_num

-- EN: Display the logical assumptions used by each public example.
-- FR : Affiche les hypothèses logiques utilisées par chaque exemple public.
#print axioms algebra_smoke
#print axioms rational_smoke
