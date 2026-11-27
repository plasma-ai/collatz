---
name: theory/g2_divergence/L4908_chronological_source_correction/_proof
title: "A bounded source correction has exact bounded primitive quality: proof"
desc: An integral source correction repairs the pulse price but returns an explicit bounded original-completion quotient.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# A bounded source correction has exact bounded primitive quality: proof

***

Assume the arrival and row conventions of [[theory/g2_divergence/L4907_chronological_smooth_pulse_price/_index|L4907's literal pulse family]].

## The exact source correction

The integral image of the two independent zero rows on coordinates
(target,A/[2*3^(O-ell)]) has Hermite basis

```text
(1,1),       (0,3).
```

Indeed the two coefficient vectors(0,3,0,-1,0,-2,0) and
(0,-1,0,0,0,1,0) give these images. Conversely the source-coordinate row
minus the target row equals twice R1 modulo 3, so every image obeys
source=target mod 3. These two explicit vectors therefore generate the entire
image; no claim depends on an unretained lattice computation.

One bounded-coefficient correction is

```text
gamma_u=(0,-10,0,-1,0,11,0),       ||gamma_u||_1=22.
```

It gives actual rows0,0,0,1 and the complete pair

```text
Au=80*3^(O-ell),
Bu=80*(E+2^t)/3^ell.
```

The quotient in Bu is integral by the original source equation. Since O>ell,
its numerator divided by 3^ell is prime to 3. The complete content is 80, so
the primitive pair is exactly

```text
(3^(O-ell), (E+2^t)/3^ell).
```

Its evaluation is 7*2^(t+1); the odd decoder7 cannot be discarded. The exact
quality is

```text
Qu=2^(t+1)*3^ell/(3^O+E+2^t)
  =(P z0+E+2^t)/(7*(P+E+2^t))
  <=z0/7.
```

The first equality retains the entire original prefix. If the same source
diverges and has finite completion kappa, then E/P tends to kappa-z0 and
2^t/P tends to 0. Along any such occurrences,

```text
Qu -> kappa/[7*(1+kappa-z0)].
```

The corrected pulse therefore has bounded quality on that one source. A raw
target 8 version of this same source correction is merely 8*gamma_u and has
the identical primitive image. Target multiplication alone is not new
primitive precision. This does not rule out different higher-target fibres
with a separately controlled source approximation; that remains an open
construction, as does a genuinely growing chronological image index.


## Controls and integrality

The congruence image calculation and gcd use the integer original pair. Its
same-source limit is explicitly conditional on finite completion and divergence;
real convergence alone does not distinguish the quinary control. The bound
Q<=z_0/7 already prevents unbounded quality for one original source without
that premise. Varying ordinary realizers with increasing finite surplus are
compatible with this result. Neither a formal tape nor target multiplication
supplies a new primitive form. ∎
