---
name: theory/models_computation/annular_gluing/L12840_localized_native_kernel
title: "Localized native kernel and multiscale tail bound"
desc: "An explicit positive kernel excludes a finite native source under a coupled residue-separation condition; a multiscale count gives its exact tail price."
tags: []
sources: []
id: "L12840"
statement: "Let L>=1, M=8^L, H=4^L, and Z_L be the least nonnegative residues of binary length-L paths for 8y_next=9y+e. For each integer 1<=Y<M-1, sum K_H((Z-Y)/M)=H^(-2)|sum_{j=0}^{H-1} exp(2*pi*i*j*(Z-Y)/M)|^2 over Z in Z_L except 0 and M-1, obtaining E_L(Y). Let d be circular distance modulo M, D=2^(L-1), and A_L(Y)=sum min(1,D^2/d^2), with value 1 at d=0. If the minimum remaining distance delta_L(Y)>=8^k for some integer 0<=k<=L (empty minimum infinity), then E_L(Y)<=A_L(Y)<=(32/31)*2^(2L-5k). Every actual positive integer source Y in this interval surviving L steps has E_L(Y)>=1. Therefore the separation condition with 5k>=2L+1 excludes such a source."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T00:05:46Z
---

# Localized native kernel and multiscale tail bound

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12840_localized_native_kernel/_proof|_proof]]: Exact author argument with the finite evidence and application limits kept separate.

***

Let L>=1, M=8^L, H=4^L, and Z_L be the least nonnegative residues of binary length-L paths for 8y_next=9y+e. For each integer 1<=Y<M-1, sum K_H((Z-Y)/M)=H^(-2)|sum_{j=0}^{H-1} exp(2*pi*i*j*(Z-Y)/M)|^2 over Z in Z_L except 0 and M-1, obtaining E_L(Y). Let d be circular distance modulo M, D=2^(L-1), and A_L(Y)=sum min(1,D^2/d^2), with value 1 at d=0. If the minimum remaining distance delta_L(Y)>=8^k for some integer 0<=k<=L (empty minimum infinity), then E_L(Y)<=A_L(Y)<=(32/31)*2^(2L-5k). Every actual positive integer source Y in this interval surviving L steps has E_L(Y)>=1. Therefore the separation condition with 5k>=2L+1 excludes such a source.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence/_index|The exact executable evidence]]
checks the finite examples and constants; the universal conclusion rests on
the written proof. No native integer exclusion or whole original bank follows
without its additional hypotheses.

## Roadmap

The stated proposition is closed at author scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/_index|The native-input construction]] retains the positive-source
exclusion and arbitrary original-bank assembly as separate open obligations.
