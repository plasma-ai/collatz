---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation
title: "Words, clocks and original guards"
desc: "Exact source conventions, residual recurrences and owned word inputs."
tags: []
sources: []
created: "2026-10-27T16:30:00Z"
updated: 2026-10-27T16:56:07Z
---

# Words, clocks and original guards

***

Use the shortcut map $T(x)=(3x+1)/2$ on odd integers and $x/2$ on even integers. Put $P_n(t)=3^{O_n(t)}/2^t$, $K_n(t)=(T^t(n)+1)/P_n(t)$, and $D_n(t)=\max_{u\ge0}(3v_2(T^{t+u}(n)+1)-2u)$. Bounded subsequential full $D$ is H2. Every full future in a finite fixture is computed to its ordinary 1,2 cycle.

The original prefix and words B,U,EI,I,EO,ZI,W19,Z19,Wz are those of [[theory/g2_divergence/pole_excursions/L4636_paid_cleared_residual_return/_index|L4636's guarded cleared-residual construction]], retained here in `evidence/assets/words.json`. The input prefix is B U^(65+p) EI U^12 I W19 Wz; its companion output is U^(65+p) EO U^12 ZI Z19 0^47. The input prefix is longer by36.



    n = 6 mod 103,  m = -17 + 9(T^36(n)+17)/206,
    gamma = 3^25/(206*2^36),  U = 11110111000,
    mu = 3^7/2^11 = 2187/2048 > 1.

The original source and companion remain fixed within every history. At clocks
t=s+36 the state is y_s+1=(3^J/206)(x_t-c). For J>=0 put
C=206y-3^J(x+1). Then

    e = 1-(C mod 2),
    J' = J+f-e,
    C' = (3^f C + 206f - (1-e)3^(J+f))/2.

Here f is the actual output bit. Prescribing f constructs a guarded finite
cylinder; it does not let an already fixed ordinary pair choose a bit.

For an input word W of length L and weight O, define its nonnegative affine
carry C_W by T_W(x)=(3^O*x+C_W)/2^L. The empty carry is zero; reading
a bit e at position i replaces C_W by 3*C_W+2^i when e=1 and leaves
it unchanged when e=0. The pole residual C is distinct from C_W. Their
relations to the pole and zero root are

    c+1=-(C+206)/3^J,    beta=c+206/3^J=-1-C/3^J.

The original normalized price identity at paired clocks is

    K_m(s)=gamma*(K_n(t)-(c+1)/P_n(t)).

The full-depth envelope obeys D(t)=max(3*d(t),D(t+1)-2). The actual
cycle 1,2 gives D(1)=3 and D(2)=1; these terminal values are used when
replaying a complete ordinary convergent future.
