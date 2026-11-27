---
name: theory/models_computation/L9242_density_one_companion_capture/_proof
title: "Proof of density-one companion capture"
desc: "Fix successful finite cylinders before transporting their measures to even parameters or odd ordinary originals."
tags: []
sources: []
created: 2026-10-28T07:13:30Z
updated: 2026-10-28T07:13:30Z
---

# Proof of density-one companion capture

***

## The normalized family

By [[theory/models_computation/L9240_haar_companion_absorption/_index|Haar absorption]], the increasing finite cylinder sets
\(E_B\) in \(4+8\mathbb Z_2\) on which the excess-one companion
absorbs within \(B\) bits have conditional Haar measures tending to one.
The coset just specifies a finite initial history, so the theorem for
every finite relative state applies.

The [[theory/models_computation/L9233_exact_cofactor_centers/_index|exact cofactor limit]] has
\(A_h\equiv L\pmod{2^B}\) whenever \(h\ge B-2\), and
\(L\equiv5\pmod8\). Thus for these \(h\),

\[
Z_h\equiv3^{h+2}L-1\pmod{2^B}.
\]

For fixed \(B\ge3\), the even residues of \(h\) modulo
\(2^{B-2}\) map bijectively to the residues 4 modulo 8 modulo \(2^B\).
Indeed 9 has exact order \(2^{B-3}\) modulo \(2^B\), by
\(v_2(9^{2^j}-1)=j+3\), and its powers comprise \(1+8\mathbb Z\)
modulo \(2^B\). Multiplication by the odd \(L\) and translation by
\(-1\) give the stated coset.

The natural relative density of parameters with \(Z_h\in E_B\) is
therefore exactly its conditional Haar measure; discarding the finitely
many \(h<B-2\) changes no density. Each successful prefix is an exact
coincidence on the actual cofactor: its finite guards and affine constants
depend only on that cylinder. The
[[theory/models_computation/L9241_normalized_companion_donors/_index|explicit donor prefix]] pays the unchanged \(n_h\)
at any tail depth. Fix \(B\) first, then let \(B\) tend to infinity.
The lower density of successful parameters is at least each of these
measures and hence is one. The upper density is at most one.

This argument never interchanges a growing precision with a fixed input.
It supplies no largest exception and no bound on an exceptional orbit's
waiting time.

## Odd originals and their half-size donors

Fix \(k=v_2(n+1)\ge1\), and write \(n=2^k w-1\) with \(w\) odd.
The post-run input \(x=3^k w-1\) is Haar on the even coset as \(w\)
ranges over odd 2-adic integers. L9240 therefore gives a conull union of
finite successful excess-one cylinders within this fixed \(k\) class.
The [[theory/models_computation/L9238_zero_head_companions/_index|ordinary initial-run consumer]] converts each of them to
a meeting with \((n-1)/2\).

Every finite union of these successful cylinders has the same conditional
natural density among the ordinary residue representatives. Their
conditional measures increase to one, so the successful ordinary inputs
have conditional natural density one in every fixed \(k\) class.
Among odd integers the union of classes \(1\le k\le K\) has relative
density \(1-2^{-K}\). The lower density of successful inputs is at least
that value for every \(K\), and hence is one. Neither assertion assumes
that a captured donor converges; neither supplies induction on exceptions.
