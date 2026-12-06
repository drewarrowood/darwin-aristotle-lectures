#!/usr/bin/env bash
# Rebuild every Lean check and print `#print axioms` for each theorem.
# 1. Core Lean, no Mathlib (Lean 4.36.0, pinned in lean/lean-toolchain):
#      Darapti.lean, Clades.lean
# 2. Mathlib (Lean 4.34.1 + Mathlib v4.34.1, pinned in lean/mathlib/):
#      mathlib/DarwinLectures/Selection.lean
#    Standalone: (cd mathlib && lake exe cache get && lake env lean DarwinLectures/Selection.lean)
set -uo pipefail
cd "$(dirname "$0")"
for f in Darapti Clades; do
  echo "== lean/$f.lean ($(elan run leanprover/lean4:v4.36.0 lean --version | cut -d, -f1))"
  elan run leanprover/lean4:v4.36.0 lean "$f.lean"; echo "exit=$?"
done
echo "== lean/mathlib/DarwinLectures/Selection.lean (Lean 4.34.1, Mathlib v4.34.1)"
if [ -n "${MATHLIB_PROJECT:-}" ]; then
  (cd "$MATHLIB_PROJECT" && lake env lean "$OLDPWD/mathlib/DarwinLectures/Selection.lean"); echo "exit=$?"
else
  (cd mathlib && lake env lean DarwinLectures/Selection.lean); echo "exit=$?"
fi
