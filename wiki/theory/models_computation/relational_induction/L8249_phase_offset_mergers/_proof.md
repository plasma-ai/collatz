---
name: theory/models_computation/relational_induction/L8249_phase_offset_mergers/_proof
desc: "Two exact paired-word seeds extend to all longer initial V runs at the unchanged original price."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8249_phase_offset_mergers/_proof

***

Let V=OOOOEOOOEEE. The two entries of `formal_pumps` in
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`
are finite seed data (r0,c0,P,Q,R,d). Their coefficients can also be
written

    r0=22, c0=2^4*3^151;
    r0=29, c0=2^5*3^199.

Here P and Q are the literal `source_tail` and `head_tail`; R and d
specify a binary guard on a parameter Z. Exact affine composition gives

    T_P(3*2^(11r0)*Z-17)=T_Q(c0*Z-17).             (1)

The whole native guards of both words contain the class Z=R modulo
2^d. These are finite certificate statements, checked by independently
reconstructing each native residue and comparing full coefficients and
carries. They do not assert equality only at a single numeric Z.

For any r>=r0 write j=r-r0, take w positive odd, and impose

    2^(11r+3)*w=47 modulo 9,
    3^(7j)*w=R modulo 2^d.

Ordinary CRT supplies positive w. Define

    n=(2^(11r+3)*w-47)/3,
    h=2^(11j)*c0*w-17.

The native initial prefixes are OOE V^j on n and V^j on h.
They reach the two entries in (1) with Z=3^(7j)w. Consequently

    n --OOE V^j P--> x,
    h --V^j Q--> x.

The initial words are native from their powers of two, and (1) supplies
the complete remaining guards. The coefficient prices are respectively
3^152/2^241<1 and 3^200/2^317<1. Since the head anchor is
17>47/3, the full inequality h<n holds. Positivity follows already
at r=r0,w=1 and persists. Thus both are uniform original-price
merger clauses.

One related finite carry certificate is also retained: the r0=22
companion reaches (16/27)Y-17 at Y=3^(7r)w. The `second_blocks`
words give five transient B-paired states and a seven-state cycle with
coefficients and anchors

    (16/27,17), (16/9,41), (16/9,34), (2834352,1),
    (16,34), (16,10), (76527504,1), (314928,692432),
    (16,68), (16/3,5), (16,7), (48,91).

Every transition has the full source B guard and uses f(Y)=
3^34(9Y+19)/2^57; state 11 returns to state 5. Initially
3^154 divides Y; after a B block v3(Y)=34, so the denominators
up to 27 are always legitimate. These finite identities explain how
this companion can be carried further; the two merger clauses themselves
need only (1). No analogous periodicity assertion about an unresolved
rational anchor is consumed. Verification is author-recorded.
