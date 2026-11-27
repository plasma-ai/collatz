---
name: theory/models_computation/L9492_regular_bounded_odd_height/_proof
title: "Regular numeral sets at bounded odd height are finite - proof"
desc: "Binary significands of a pumped mixed-radix lasso contradict a compact countable set forced by bounded odd height."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:31:36Z
---

# Regular numeral sets at bounded odd height are finite - proof

Standing: author argument. Let H_K be the positive ordinary integers whose
halted shortcut orbit reaches one using at most K odd steps. No assertion
that every integer belongs to some H_K is assumed.

## 1. A compact countable set of possible significands

Suppose n reaches one after t shortcut steps, of which r are odd. Write
j_0<...<j_(r-1) for their zero-based positions. Composing the actual affine
steps gives the exact integer identity

    3^r n = 2^t - sum_(s=0)^(r-1) 3^(r-1-s) 2^(j_s).       (1)

An odd step multiplies its positive source by at most two, and an even
step divides it by two. Consequently

    1 <= n 2^(2r-t),             t <= log_2(n)+2r.           (2)

For n in H_K multiply (1) by 3^(K-r), and put
L=floor(log_2(3^K n)). Its binary significand is

    3^K n / 2^L
      = 3^(K-r) 2^(t-L) -
        sum_(s=0)^(r-1) 3^(K-1-s) 2^(j_s-L).               (3)

This belongs to [1,2). There are at most K+1 terms. Each coefficient is
plus or minus 3^a with 0<=a<=K, and (2) bounds every exponent above by
2K+1. The slightly loose bound avoids dependence on n.

The set

    A_K = {0} union { plus or minus 3^a 2^j :
                     0<=a<=K, j an integer, j<=2K+1 }

is countable and compact in the real line: it is bounded and its only
possible accumulation point is zero, which is included. Its (K+1)-fold
sum S_K is also countable and compact, as the continuous image of the
finite product A_K^(K+1). Equation (3), padding with zero terms if needed,
puts every normalized 3^K n with n in H_K in S_K. In particular their
significands cannot be dense in an interval: a compact countable set
cannot contain an interval.

## 2. An infinite regular numeral language has a dense lasso

Let b>=2 be an integer that is not a power of two. Suppose a regular
language of canonical base-b positive numerals is infinite. Reading low
digit first loses no generality, since reversal preserves regularity.
An accepting path longer than the number of states has a nonempty loop.
Thus there are fixed words u,v,w, with p=length(v)>0, such that

    u v^k w

is a canonical accepted word for every k>=0. Their values have the form

    n_k = A b^(pk)+B,
    A = b^length(u) [value(w)+value(v)/(b^p-1)],
    B = value(u)-b^length(u) value(v)/(b^p-1).                (4)

Here A>0: A=0 would make v and w all zero and would contradict
canonicality for large k. The language therefore contains this whole
unbounded family, not just an unspecified subsequence of it.

The number alpha=p log_2(b) is irrational. If it were rational, an
integer power of b would be a power of two, forcing b itself to be a
power of two. For any fixed positive K,

    log_2(3^K n_k) = k alpha + log_2(3^K A)+o(1).            (5)

The same formula holds at K=0. Fractional parts of an irrational rotation
are dense on the circle, with infinitely many visits to each open arc.
For completeness, pigeonholing finitely many fractional parts produces a
nonzero multiple of alpha arbitrarily close to zero on the circle; its
successive multiples form an arbitrarily fine net. Translating this net
by any sufficiently late orbit point proves density for every tail.
An error tending to zero preserves these visits to smaller interior arcs.
It follows from (5) that the binary significands of 3^K n_k are dense in
[1,2], including both endpoints by one-sided limits.

If the accepted integers were all in H_K, section 1 would put this dense
family in the compact countable S_K, a contradiction. Hence every regular
base-b subset of H_K is finite whenever b is not a power of two.

This does not say that a particular lasso meets H_K only finitely often.
The contradiction uses membership for every repetition k. No theorem on
sparse subsequences of powers or on S-unit equations is used.

## 3. Consequence for nonnegative integer matrix readouts

Let h(n)=o M_(last digit)...M_(first digit) v, with finitely many
nonnegative integer digit matrices and nonnegative integer vectors.
For any integer B>=0 its sublevel language h(n)<=B is regular. Indeed,
truncate every coordinate at B+1 after each update. Truncation commutes
with addition and multiplication in the nonnegative integers, including
multiplication by zero. Thus the finite vector state in {0,...,B+1}^d
computes exactly min(h(n),B+1) at the final output. Canonical numerals and
the condition 3 not dividing n are regular filters.

Suppose h is weakly decreasing on every unit shortcut edge and decreases
by at least one on each odd unit edge. Along an orbit beginning with
h(n)<=B there can be at most B odd steps. Units remain units. After the
last odd step, a positive ordinary integer cannot undergo infinitely many
halvings without reaching one. Hence that entire unit sublevel is in H_B.
By section 2 it is finite for a radix not a power of two.

Therefore every such paying matrix readout is proper on the units:
for each B, only finitely many units have h(n)<=B. This is a necessary
condition, not an exclusion of all matrix readouts. A common denominator
in the final output row may be cleared before applying the statement;
arbitrary rational matrix entries are not covered by the truncation
argument.

## 4. Controls and scope

The radix assumption is necessary. In base two, the infinite regular
language 0^k 1 represents 2^k and lies in H_0. The same phenomenon occurs
in every radix that is a power of two. No bound on the number of even
steps is being smuggled into H_K.

The native 3n-1 cycles through 5 and 17 and 5n+1 cycles through 13 and 17
cannot satisfy any nonnegative scalar payment with a positive odd margin:
differences telescope around each cycle while the odd margins sum to a
positive number. A properness condition alone does not remove those cycles.

Integrality is used in the literal affine identity, the finite halving
tail, and the canonical pumping family. The dense significands belong
to actual ordinary integers; no orbit of a rational or an adic integer
replaces one of those integers. The conjecture remains open.
