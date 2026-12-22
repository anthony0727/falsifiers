/-
Falsifiers 002. Exhaustive cut certificate for Atlas 166 before and after
adding edge (2,5). Uses only Lean core. No matrix or curvature claims.
-/
import Std

namespace Falsifiers.Atlas166

abbrev Edges := List (Nat × Nat)

def before : Edges :=
  [(0,1), (0,3), (0,4), (0,5), (1,2), (1,5), (2,3), (3,4), (3,5)]

def after : Edges := (2,5) :: before

-- Fix vertex 5 outside the cut. Masks 1,...,31 cover all nonempty
-- subsets of vertices 0,...,4, once per complementary pair.
abbrev Cut := Fin 31
def inside (c : Cut) (v : Nat) : Bool := (c.val + 1).testBit v

def boundary (g : Edges) (c : Cut) : Nat :=
  (g.filter fun (u,v) => inside c u != inside c v).length

def volume (g : Edges) (c : Cut) : Nat :=
  (g.map fun (u,v) => (inside c u).toNat + (inside c v).toNat).sum

def smaller (g : Edges) (c : Cut) : Nat :=
  min (volume g c) (2 * g.length - volume g c)

-- Cross multiplication: every cut has ratio >= n/d, and the specified
-- witness attains n/d. The denominator is required to be positive.
def realizes (g : Edges) (n d : Nat) (w : Cut) : Prop :=
  0 < d ∧
  (∀ c : Cut, 0 < smaller g c ∧ n * smaller g c ≤ d * boundary g c) ∧
  n * smaller g w = d * boundary g w

def side034 : Cut := ⟨24, by decide⟩  -- mask 25 = 1 + 8 + 16

set_option maxRecDepth 8192
set_option maxHeartbeats 1000000

theorem before_min : realizes before 1 2 side034 := by
  unfold realizes
  decide +kernel

theorem after_min : realizes after 2 5 side034 := by
  unfold realizes
  decide +kernel

theorem decrease :
    (2,5) ∉ before ∧ realizes before 1 2 side034 ∧
    realizes after 2 5 side034 ∧ 2 * 2 < 1 * 5 :=
  ⟨by decide, before_min, after_min, by decide⟩

#print axioms decrease
end Falsifiers.Atlas166
