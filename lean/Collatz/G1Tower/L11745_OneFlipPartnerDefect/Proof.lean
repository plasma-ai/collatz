/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Proof.lean -- proof of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect (see Statement.lean
for the statement transcription; the card's _proof.md page carries the prose proof this
module renders).

Proof route:

* Autocorrelation (`Corr.lean`): character summation gives the cyclic correlation of the clean
  sign sequence, expanding the one flipped sign gives that of `epsilon`, and summing against
  `X^a` is `G G^* = T + 1 + K` (`corrIdentity_proof`).
* Covolume (`Det.lean`, `Lat.lean`, `Circ.lean`, `Covol.lean`): the pair lattice is the integer
  contact kernel (rank `R_k`, by claim L10758); a unimodular completion of any basis gives
  `det(A A^t) = gram * det(N)^2` with `4^(rho-1) | det(N)^2` (the entries of `A` are odd), and the
  circulant norm bound `2^k + 2` bounds `det(A A^t)`; the low convolution restoring `R` has
  squared norm at most `(h+1)^2` (`covolPart_proof`).
* Asymptotics (`Asym.lean`): `covolAsymptotic_proof`, a squeeze.
* Partner and window identities (`Cyc.lean`): `partnerIdentity_proof`, `windowIdentity_proof`.
* Finite leg (`Kron.lean`, `FiniteData.lean`, `FiniteRight.lean`, `FiniteLeft.lean`,
  `Finite.lean`): two certificates modulo `3`, checked by kernel evaluation of packed digit
  vectors, give the ranks and the trivial intersection (`finite255_proof`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Statement
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Corr
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Covol
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Asym
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Cyc
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Finite

namespace Collatz.L11745

theorem claim : statement := by
  refine ⟨fun k hk α hα => ⟨corrIdentity_proof k hk α hα, covolPart_proof k hk α hα,
    partnerIdentity_proof k hk α hα, windowIdentity_proof k hk α⟩,
    covolAsymptotic_proof, finite255_proof⟩

end Collatz.L11745
