---
name: theory/models_computation/L12009_incoming_odd_root_coordinates/_proof
title: "Exact incoming odd-root coordinates for unit ranks: proof"
desc: "An explicit native root and odd clock conjugate the even-unit graph to a weighted root graph; height and odd-clock features alone fail."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Exact incoming odd-root coordinates for unit ranks: proof

***

Let T be the shortcut 3x+1 map halted at 1, and h(x)=bitlen(x).
For a positive ternary unit x define A(x) to be the smallest unit on
its finite incoming chain of consecutive odd steps, with the halted
guard. There is an explicit formula. Set A(1)=1. For x>1 let

```text
t=v3(x+1), a_t=2^t*(x+1)/3^t-1.
```

If a_t is a unit greater than 1, take A(x)=a_t and depth p=t.
If a_t is a nonunit or equals 1, take p=t-1 and
A(x)=2^p*(x+1)/3^p-1. The exceptional raw value 1 occurs only at
x=2, t=1, where p=0 preserves the halt guard. When t=0 no correction
is needed. All shorter odd predecessors are larger, and the penultimate
one after a nonunit is a unit. Thus this is exactly the stated minimum.

The root domain A(r)=r is

```text
r=1 mod3, or r=5 mod9, or r=2.
```

Let J(x)=v2(x+1) for x>1 and J(1)=0. Let E(x) be the terminal
even point of its odd run, with E(1)=1. Then the actual incoming
depth p proves

```text
x=T^p(A(x)), J(A(x))=p+J(x), E(A(x))=E(x).
```

Every nonhalted odd edge preserves A and reduces J by one. The map
r -> E(r) bijects nonterminal roots with even ternary units; its inverse
is A on those even units. Thus these coordinates are an exact
reparametrization of the existing even-unit interface, not a smaller
problem claimed to be easier.

For a root r>1 set

```text
y=E(r)/2, G(r)=A(y), c(r)=1+J(y).
```

A total natural F on roots gives a total natural unit reserve

```text
S(x)=F(A(x))+J(x)
```

paying every native unit edge if and only if

```text
F(r)>=F(G(r))+c(r)   for every root r>1.
```

Odd edges pay exactly one. On an even x, r=A(x) has E(r)=x,
so the displayed inequality is precisely the needed even-edge payment.
The existing finite nonunit-exit clock then extends S to all inputs.

This weighted-root target follows from C: conditionally on C, take
F(r)=sigma(E(r)), with F(1)=0. The actual segment from E(r) through
y to E(G(r)) has length c(r), so equality holds. Conversely any such
natural F gives descent and hence C. Root-orbit termination is likewise
equivalent to C by this even-state conjugacy. This is only a logical
interface: the conditional stopping-time expression is not an
unconditionally total construction and is not used to prove C.

The first explicit trial F(r)=h(r)^2 fails at root edge 7->13 of
weight 2, corresponding to even-unit edge 26->20: its margin is -9.
The attempted enlargement F=h^2+lambda*J^2 cannot repair the pair
14->7 (weight 4), 7->13 (weight 2), which require respectively
lambda<=1/3 and lambda>=9/8. More strongly, every readout using only
(h(r),J(r)) fails at

```text
root edge 187->211, weight 3,
even-unit edge 422->476,
(h(187),J(187))=(h(211),J(211))=(8,2).
```

Both endpoints are actual unit roots. No function of just those two
features, polynomial or guarded, can pay a positive cost between equal
features. This refutes that restricted synthesis class, not the original
full profile, source-ordered K, or a rank with additional actual data.

The nonunit extension is explicit: for n=2^b m with odd m divisible
by 3, set R(n)=b+1+S((3m+1)/2); on units set R=S. Each
nonunit edge pays one, so there is no separate unproved exit premise.
Conversely C gives the conditional finite stopping time used above.

The finite-root feature failure does not obstruct all root functions.
The control maps must use their own actual even-return graphs: signed
3x-1 has cycles of total costs 3 and 11 through 5 and 17; quinary
5x+1 has cycles of costs 7 and 7 through 13 and 17. Summing positive
costs around a cycle is inconsistent with strict descent. The formula
for A is specific to native 3x+1 and is not transplanted to the controls.
