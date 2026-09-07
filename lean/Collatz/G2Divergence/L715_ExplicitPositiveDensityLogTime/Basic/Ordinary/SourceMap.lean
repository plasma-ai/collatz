import Mathlib.Algebra.Ring.Parity
import Mathlib.Logic.Function.Iterate

/-!
# L715 support: Basic.Ordinary.SourceMap

Adapted from The Formal Conjectures Authors (2025), as distributed in Lech Mazur's 2026 release,
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `FormalConjectures/Wikipedia/CollatzConjecture.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/


/-
Copyright 2025 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/


/-!
# Ordinary Collatz map

This release retains the canonical map definition from Formal Conjectures.
The separate, unproved universal conjecture is intentionally not declared.

*References:*
* [Wikipedia](https://en.wikipedia.org/wiki/Collatz_conjecture)
* [erdosproblems.com/1135](https://www.erdosproblems.com/1135)
* [Gu04] Guy, Richard K., Unsolved problems in number theory. (2004), xviii+437.
* [La10] Lagarias, Jeffrey C., The {$3x+1$} problem: an overview. (2010), 3--29.
* [La16] Lagarias, Jeffrey C., Erdős, Klarner, and the {$3x+1$} problem. Amer. Math. Monthly
  (2016), 753--776.
* [La85] Lagarias, Jeffrey C., The {$3x+1$} problem and its generalizations. Amer. Math. Monthly
  (1985), 3--23.
-/

namespace Collatz.L715.SourceMap

/--
Consider the following operation on the natural numbers:
If the number is even, divide it by two.
If the number is odd, triple it and add one.
-/
def collatzStep (n : Nat) : Nat :=
  if Even n then n / 2 else 3 * n + 1

end Collatz.L715.SourceMap
