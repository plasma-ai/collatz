---
name: theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law/_proof
desc: "Adjacent-11 parity mixes independently of any finite digit group by an exact Fourier energy identity. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law/_proof

## The adjacent-pair action and its endpoint law

Consider four states (q,last) in C2 x {0,1}, with digit b acting by

    (q,last) -> (q+last*b modulo 2,b).

Starting with q=last=0, its group coordinate is the parity of the number
of overlapping occurrences of 11. A nonempty word w acts by

    (q,last) -> (q+last*first(w)+h(w),last(w)),

where h(w) is its internal adjacent-11 parity. There are exactly eight
nonempty transformations, each of rank two. Their coordinates
(first,h,last) multiply with sandwich entry last*first' in C2. The
sandwich matrix is nonconstant, unlike the reset-pair example.
All letter products have 0/1 entries and no product is zero. The exact
test enumerates this formula through word length 8 and checks all eight
transformations.

Let epsilon(w)=(-1)^h(w). For ANY unitary digit representation rho, form
the unnormalized Fourier matrix sums on padded n-bit words,

    F_n(theta)=sum_w epsilon(w) rho(A(w)) e(theta val(w)),
    H_n(theta)=sum_w (-1)^last(w) epsilon(w) rho(A(w)) e(theta val(w)).

Here e(x)=exp(2*pi*i*x), U=rho(u), V=rho(v), and the empty word starts
with last bit 0, so F_0=H_0=I. A fixed prefix instead initializes the
last bit with the prefix's actual final bit.

Appending a bit gives the exact recurrences

    F_(n+1)(theta)=F_n(2theta) U+e(theta)H_n(2theta)V,
    H_(n+1)(theta)=F_n(2theta) U-e(theta)H_n(2theta)V.

The parallelogram identity in Frobenius norm and unitarity give

    ||F_(n+1)||_F^2+||H_(n+1)||_F^2
      =2(||F_n(2theta)||_F^2+||H_n(2theta)||_F^2)
      =2^(n+2) dim(rho).

Thus each normalized signed sum has norm at most
sqrt(2 dim(rho))*2^(-n/2), uniformly in theta. A fixed leading prefix
changes F_0 to a signed unitary and H_0 to plus or minus that same matrix,
so the identity survives. A fixed final bit selects F or H and multiplies
by a unitary, so fixed parity also survives. Dyadic interval decomposition
and the progression Fourier filter give signed bias

    O_G(q / sqrt(|I|)),   q=3^M,

on a fixed-relative-length interval (and an analogous bound with its free
bit length). This is a proof, not a sampled contraction claim.

The unsigned terms are the group law from L1221. Fourier inversion
therefore proves that, on each actual arithmetic reader fiber, h(X) is
asymptotically uniform in C2 and independent of the finite digit group.
The last bit is fixed if the progression fixes parity. This closes the
endpoint-law obligation for this nontrivial Rees action, including its
joint action with S3 or with the other permutation blocks.

The finite test uses the actual progression X=2*3^7 V+1,
2^16<=V<2^17, and records all twelve S3/adjacent-11 counts separately
by bit length. It also checks 32 Gaussian-integer instances of the exact
energy identity and 24 Fourier recurrences against direct word sums,
including phase doubling and matrix order. These checks are diagnostic;
the displayed identity is the uniform warrant.

## Positional window law

Under fair independent input bits, the driving state is

    (g,h,l) --b--> (g*g_b,h+l*b,b).

Uniform measure on its 4|G| states is stationary: each state has two
incoming edges with weight 1/2. It is the unique stationary class.
One way to prove the latter without assuming aperiodicity is to use
the signed energy identity above. It makes every nontrivial
phase Fourier coefficient tend to zero, uniformly for every starting
state. The unsigned coefficient with last bit b is one half the
ordinary group-walk law at time n-1, followed by g_b. The Cesaro law
of that irreducible finite group walk is uniform. Thus from every
starting state the Cesaro limit of the joint walk is uniform on all
4|G| states; this proves irreducibility. Periodicity is harmless.

The Poisson-equation martingale proof in L1222 therefore applies
to this chain and its fixed-window extension. A decoration at position t is
(g_(t-1),H_(t-1),e_(t-1),e_t...e_(t+ell-1)). Every such decoration has rate

    a_c=1/(4|G|*2^ell),                                  (RS-DP)

with expected squared maximum prefix discrepancy O_(G,ell)(N),
uniformly over starting states. The two-piece argument for the actual
arithmetic tops applies unchanged with this larger finite state.
After conditioning on the common leading interval, every required
window count has prefix error at most epsilon R at every endpoint,
outside an event of probability tending to zero. No endpoint
independence and no iid assumption about the rational tail is used.
