/-!
# Darapti and the empty taxon  (core Lean 4, no Mathlib)

Darapti (third figure): All M are P; all M are S; therefore some S is P.
A term is read as a predicate on organisms (`α → Prop`), so "all M are P" is
`∀ x, M x → P x` and "some S is P" is `∃ x, S x ∧ P x`.

If M is empty (a taxon with no living members, or a class picked out by a character
no organism has), both premises are true and the conclusion can be false. Adding the
premise "some organism is M" makes the argument valid. Compare Russell's
`russell-lean-check/Baroco.lean` and `notes-baroco-darapti.md` on the house shelf.
-/

namespace DarwinLectures

/-- Darapti is valid once the middle term is known to have a member. -/
theorem darapti_of_nonempty {α : Type} (M S P : α → Prop) (hM : ∃ x, M x)
    (hMP : ∀ x, M x → P x) (hMS : ∀ x, M x → S x) : ∃ x, S x ∧ P x :=
  match hM with
  | ⟨x, hx⟩ => ⟨x, hMS x hx, hMP x hx⟩

/-- Without that premise Darapti fails: take every term empty. -/
theorem darapti_fails_without_import :
    ¬ ∀ (M S P : Nat → Prop), (∀ x, M x → P x) → (∀ x, M x → S x) → ∃ x, S x ∧ P x :=
  fun h =>
    match h (fun _ => False) (fun _ => False) (fun _ => False)
        (fun _ hx => hx) (fun _ hx => hx) with
    | ⟨_, hS, _⟩ => hS

/-- A biologist's version. Organisms are numbered. M = living trilobites, which has no
member. "Every living trilobite is S" and "every living trilobite is P" are both true
(vacuously) whatever S and P are; choose S and P with no member in common, and
"some S is P" is false. -/
theorem darapti_empty_taxon :
    ∃ (livingTrilobites S P : Nat → Prop),
      (∀ x, ¬ livingTrilobites x) ∧
      (∀ x, livingTrilobites x → P x) ∧ (∀ x, livingTrilobites x → S x) ∧
      ¬ ∃ x, S x ∧ P x :=
  ⟨fun _ => False, fun x => x = 0, fun x => x = 1,
   fun _ h => h, fun _ h => h.elim, fun _ h => h.elim,
   fun ⟨x, h0, h1⟩ => by subst h0; exact Nat.noConfusion h1⟩

end DarwinLectures

#print axioms DarwinLectures.darapti_of_nonempty
#print axioms DarwinLectures.darapti_fails_without_import
#print axioms DarwinLectures.darapti_empty_taxon
