---
name: theory/g0_cycles/L12548_native_all_height_inverse_separation/_proof
desc: "Proof and exact scope of L12548."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12548_native_all_height_inverse_separation/_proof

The retained words are complete inputs. Recompute their affine numerators,
least integral forcings, exact literal rows and final seams. In each case the two counts are coprime, so the word is primitive. The first
word is nonbinary of rank \((179,178)\); the second is binary. The
replay verifies their stated counts and content one, positivity of all
canonical predecessors and \(3x_i+c>100c\) at every phase.

The formulas of [[theory/g0_cycles/L12547_minimal_predecessor_retraction/_index|L12547]]
apply algebraically with forcing \(c\); here positivity is an additional
checked hypothesis. Put
\[
 b_i=3x_i+c,\quad e_i=a_i+2k_i,\quad
 B=\max_i\operatorname{bitlength}(b_i),\quad
 n_i=\left\lfloor\frac{B-\operatorname{bitlength}(b_i)}2\right\rfloor,
 \quad v_i=4^{n_i}b_i.
\]
For \(L=2^{B-2}\), one has \(L\le v_i<4L\). Relative to \(x_i\),
all inverse levels with the same successor are
\[
 z_i(\ell)=(4^\ell b_i-c)/3,\qquad \ell\ge-k_i.
\]
A potential edge into that predecessor has a source phase \(x_j\) as
its endpoint. Its strict window condition is exactly
\[
 |4^\ell b_i-b_j|<6c
 \iff
 |4^{\ell+n_j+1-n_i}v_i-4v_j|<24c4^{n_j}.
\]
The relative radius is \(6c/b_j<0.06\). Write
\(t=\ell+n_j+1-n_i\). If \(t\le-1\), the left representative is
less than \(L\), while the center is at least \(4L\). If \(t\ge3\),
it is at least \(64L\), while the center is below \(16L\). Both
are outside the window. It suffices to sort exactly three copies
\(v_i,4v_i,16v_i\) and query the strict interval for each \(j\).
Every query result is checked again for its admissible integer level,
actual inverse image, positivity and strict distance. This is an
all-height reduction, with no assumed height or orbit-length cutoff.

The only query results are \(i=j,\ell=0\). The exact counts are:

| Word counts | Scaled copies | Near candidates | Inverse members below \(M+2c\) |
| --- | ---: | ---: | ---: |
| \((306,485)\) | 918 | 306 original phases | 1001 |
| \((15601,24727)\) | 46803 | 15601 original phases | 5610005 |

For the last column, let \(M=\max C\) and \(p_i=3R_c(x_i)+c\).
Count the integers \(k\ge0\) with \(4^k p_i<3M+7c\), using bit
length followed by exact boundary comparisons. No omitted member above
this bound can be within \(2c\) of a source phase. On the smaller word,
a separate direct enumeration reconstructs all 1001 members, confirms
that 695 are off-source, and checks their least distance is greater
than \(231c\).

Every positive-length prefix from this family has its endpoint on the
original source. Since only source phases lie in its near window, a
closed chain uses the original cycle and repetitions, as in L12547.
Thus neither complete graph supplies a strict original-rank target.
This refutes that forcing-uniform graph supplier on the explicit inputs;
it says nothing against a theorem using ordinary unit forcing or a
larger family that includes arithmetic differences.
