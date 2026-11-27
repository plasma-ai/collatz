---
name: theory/g0_cycles/L2430_complete_short_return_fold/grammar
desc: "The complete enlarged tile grammar, its three down decorations, and an explicit context bound with both boundary states."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2430_complete_short_return_fold/grammar

The [fold](_proof.md) leaves the physical tiles P,Q,D,R,AB or turns
a P followed by a high t into D_t F_t, and a V followed by a high t
into A E_t F_t. Here t ranges over Q,D,R, and F_R is the same full
affine row as B. The other new up carries are 5 and 3. The down
carries of D_t and E_t are respectively 8delta_t and 8delta_t-30.
All these decorations must be retained.

Aggregate the tile states into 0 at a boundary, 1 after A, and 2 after
D_t or E_t. With binary letters U and D for the direction of a row,
the matrices are

    U=[[1,1,0],[1,0,0],[1,0,0]],
    D'=3 [[1,0,1],[0,0,1],[0,0,0]].                  (1)

The factor three accounts for all t choices. For a nonempty binary
word w, let M_w be its matrix product in order. The exact full-word
count in this abstract tile language is

    (1,1,0) M_w (1,1,1)^T     if w starts with D,
    (1,3,0) M_w (1,1,1)^T     if w starts with U.      (2)

For the second row, starts at F_Q and F_D add two distinct first full
labels; a start at F_R=B duplicates the B continuation after A. Starts
at the tile boundary have different first labels. These facts also
account for windows starting or ending inside a tile. The actual source
language is contained in this abstract language, with no converse
realization assertion. Direct counts include UDU=39 and UUD=42.

For v=(2,1,1)^T, direct multiplication gives

    D'U v<=(15/2)v, D'U^2 v<=12v,
    D'(1,1,1)^T<=3v.

A mechanical factor has the form U^s(D'U^r1)...(D'U^rk)D'^epsilon,
where s=0,1,2, every r_j is one or two, and epsilon is zero or one.
The factors are encoded by weights 8/5 on U and 75/16 on D'. The
initial coefficients in (2), divided by (8/5)^s, are at most
3,45/8,175/32 for s=0,1,2 respectively. The terminal D' contributes
an extra factor at most 3/(75/16)=16/25<1. Consequently a fixed
binary word with l letters and d downs has full count at most

    (45/8)(8/5)^(l-d)(75/16)^d.                     (3)

Mechanical balance gives d<=l/2+1. Since 16875/1024<17, (3) is
less than 17(15/2)^(l/2). There are at most l+1 binary factors, hence

    p(l)<17(l+1)(15/2)^(l/2).                       (4)

Every counted label identifies a full affine equation. Equal actual
contexts with J factors of three and total denominator exponent E
give 2^E(y-y')=3^J(x-x'). Primitive ordinary endpoints are distinct,
so their nonzero difference is divisible by 3^J. Mechanical balance
gives J>=2l+floor(9l/22). Together with Delta'<4m/27 this implies

    m>(27/4)3^(2l+floor(9l/22)) if p(l)<n.           (5)

This is a valid consumer of (4), but does not exclude every cycle.
The [remaining obstruction](consumer.md) is quantitative and includes
the full label count; no decoration is silently removed.
