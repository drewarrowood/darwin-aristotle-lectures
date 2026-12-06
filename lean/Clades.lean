/-!
# Genealogy gives a nested classification  (core Lean 4, no Mathlib)

`anc u x` means: u is x, or an ancestor of x. We assume only that it is transitive,
and the tree condition: any two ancestors of one organism (or lineage) are
comparable. That is what "each lineage has one parent lineage" gives.

The clade of `v` is `v` with all its descendants. Theorem `clades_nested_or_disjoint`:
any two clades are nested or disjoint (a laminar family). That is why a classification
by descent is a hierarchy of groups within groups, and why whatever is true of every
member of the larger group is true of every member of a smaller group inside it.

The last theorem shows the tree condition matters: with one hybrid of two
unrelated parent lineages, two clades overlap and neither contains the other.
-/

namespace DarwinLectures

/-- The clade of `v`: `v` together with all its descendants. -/
def clade {α : Type} (anc : α → α → Prop) (v : α) : α → Prop := fun x => anc v x

/-- Any two clades of a tree are nested or disjoint. -/
theorem clades_nested_or_disjoint {α : Type} (anc : α → α → Prop)
    (htrans : ∀ a b c, anc a b → anc b c → anc a c)
    (hchain : ∀ x u v, anc u x → anc v x → anc u v ∨ anc v u)
    (u v : α) :
    (∀ y, clade anc u y → clade anc v y) ∨
    (∀ y, clade anc v y → clade anc u y) ∨
    (∀ y, ¬ (clade anc u y ∧ clade anc v y)) :=
  Classical.byCases
    (fun h : ∃ x, anc u x ∧ anc v x =>
      match h with
      | ⟨x, hux, hvx⟩ =>
        match hchain x u v hux hvx with
        | Or.inl huv => Or.inr (Or.inl (fun y hy => htrans u v y huv hy))
        | Or.inr hvu => Or.inl (fun y hy => htrans v u y hvu hy))
    (fun h => Or.inr (Or.inr (fun y hy => h ⟨y, hy.1, hy.2⟩)))

/-- "Said of" carries down: if the clade of `man` lies inside the clade of `animal`,
whatever belongs to the first belongs to the second. -/
theorem said_of_carries_down {α : Type} (anc : α → α → Prop) {man animal x : α}
    (h : ∀ y, clade anc man y → clade anc animal y) (hx : clade anc man x) :
    clade anc animal x := h x hx

/-- A small network with a hybrid. Nodes: 0 = parent lineage A, 1 = parent lineage B,
2 = hybrid of A and B. `u` is ancestor-or-self of `x` iff `u = x` or `x = 2`. -/
def hybridAnc (u x : Nat) : Prop := u = x ∨ x = 2

/-- With a hybrid, the clades of A and B overlap (both contain the hybrid) and neither
contains the other: classification by descent is no longer a clean hierarchy. -/
theorem hybrid_breaks_nesting :
    ¬ (∀ y, clade hybridAnc 0 y → clade hybridAnc 1 y) ∧
    ¬ (∀ y, clade hybridAnc 1 y → clade hybridAnc 0 y) ∧
    (clade hybridAnc 0 2 ∧ clade hybridAnc 1 2) := by
  refine ⟨fun h => ?_, fun h => ?_, ⟨Or.inr rfl, Or.inr rfl⟩⟩
  · rcases h 0 (Or.inl rfl) with h | h <;> exact absurd h (by decide)
  · rcases h 1 (Or.inl rfl) with h | h <;> exact absurd h (by decide)

end DarwinLectures

#print axioms DarwinLectures.clades_nested_or_disjoint
#print axioms DarwinLectures.said_of_carries_down
#print axioms DarwinLectures.hybrid_breaks_nesting
