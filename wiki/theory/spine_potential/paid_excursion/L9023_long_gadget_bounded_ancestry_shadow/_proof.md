---
name: theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow/_proof
desc: "Author proof of L9023 with complete native admission and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow/_proof

***

The explicit positive witness is

    x=1379671151,    y=128x+219=176597907547,
    z=181449523271.

The word W has 17 primitive letters, 24 odd and 31 total steps.
The alternative V has 24 odd and 38 total steps and every proper
suffix coefficient below one. Full affine composition verifies

    F_W(x)=F_V(128x+219).

The input residue for W is x modulo 2^31 as displayed. The resulting
alternative is native by the endpoint inverse congruence. This single
word already refutes an all-length classification containing only
1,110,111100,111110010.

The affine map J(x)=128x+219 has J(-1)=91. The complete positive
primitive ancestry at 91 is

    Anc(91)={27,31,47,63,71,91},      A(91)=6, D(91)=4.

Its edges are 27 --110--> 31 --1--> 47 --1--> 71 --111010--> 91,
and 63 --111111000--> 91. Both leaves are divisible by three.
The full ancestor words ending at 91 are, respectively,

    27: 11011111010; 31: 11111010; 47: 1111010;
    63: 111111000;   71: 111010.

Their largest odd count is eight. The evidence checks all 90 possible
smaller positive inputs until their first coefficient dip, each within
59 steps. A live ancestor must hit 91 before that first dip, and every
primitive ancestor is smaller than 91. This proves completeness of
the finite tree without assuming any infinite stopping theorem.

For a word U with at most r odd steps and affine data (P,Q,B), inverse
admission at endpoint z is exactly z=B Q^(-1) modulo P=3^o.
Consequently endpoints congruent modulo 3^r admit the same inverse
words in this range. From a positive endpoint, every admitted inverse
step remains positive. This is a word-admission statement, not a
bound on arbitrary-length ancestry.

CRT gives the stated positive x. The source of its r-step unary
ancestral chain is 2^r(x+1)/3^r-1>0, so D(x)>=r. Meanwhile
y=128x+219 is congruent to 91 modulo 3^r. The six affine lifts of
the displayed tree to y are admitted. A prospective extra edge with
at most K odd steps, after any complete tree suffix, uses at most
K+8<=r odd inverses. The congruence test therefore decides it
exactly as at 91. There is no extra such edge there, and the lifts
of the leaves are divisible by three. Every existing edge uses at
most six odd steps, so K>=6 includes the entire lifted tree.

These six lifts remain distinct for y>=91. In the ordered list of
values 27,31,47,63,71,91, their inverse slopes are respectively

    2048/6561, 256/729, 128/243, 512/729, 64/81, 1,

also strictly increasing. Hence their order is preserved as y grows.
The bounded closure therefore has exactly six vertices and depth four.
Taking K=r-8 also proves the necessary longer-edge assertion.

Exact CRT examples and full bounded closures are checked at
(r,K)=(16,8),(32,24),(64,32). These are moving finite originals,
used to refute a uniform transport rule. The unary repeats are
paid, so the construction does not contradict a rule restricted to
small repetition payment. Full A(y) and D(y), with no edge cutoff,
are not bounded here. The same ternary admissions and six-node
positive tree are not transferred to native five or to negative
sources.
