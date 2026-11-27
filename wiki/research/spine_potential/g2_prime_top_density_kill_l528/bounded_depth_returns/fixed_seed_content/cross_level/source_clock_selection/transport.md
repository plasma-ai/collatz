---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/transport
title: Literal transport with complete original content
desc: |
  Partial-clearing normalization, endpoint driver, exact joint height and content persistence.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Literal transport with complete original content

***

**Standing.** Complete author derivations of the displayed identities. The
cofinal selection estimate is open. The scope is the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|one-original L528 sketch]], not an independently chosen family of words.

## Original pullback and the paid four-zero section

Write 2^T y=a z+E, a=3^k. For a primitive local pair (A,B), A odd,
u=Ay+B!=0, its original pullback is (Aa,AE+2^T B). Its whole gcd is

    gamma=3^min(k,v3(u)).

A prime outside a dividing both coordinates would divide both A and B.
If 3 divides A, then neither B nor u is divisible by 3, so gamma=1.
Otherwise the first coordinate has exactly k ternary factors, and the
second coordinate is 2^T u modulo 3^k. This proves the formula. It concerns
the primitive local pair; an additional local scalar may have other primes.

For [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_index|the uniform four-zero construction]],
put H=3^(r-3), p=4^r, y=2+2p*ell, H*ell=7 modulo 32 and
B=-2A+2p*d. With gcd(A,d)=1, A odd and A*ell+d!=0, its output is

    Lambda*(Aa,AE+2^T B), Lambda=9H(5+396H*ell),
    full content=Lambda*gamma,
    precision=T+2r+1+v2(A*ell+d),
    price<=|A|(25+810H*ell)+H|d|(630+11988H*ell).

The complete row and both original coefficients remain attached to this
formula. Dividing the coefficient row by its own odd gcd divides its price
and scalar together, without changing the primitive direction.

## Partial-row normalization and exact height

Use the literal rows defined in [[theory/g2_divergence/L10256_partial_clearing_clock_gate/_proof|the clock-gate proof]].
Let F_l=(3^s_l,C_l), W_l=2^(N_l+k_l)p_l at common q>0. Put

    g=gcd(p_i,p_j), alpha=p_i/g, beta=p_j/g,
    d=N_j+k_j-N_i-k_i, d_p=max(d,0), d_m=max(-d,0),
    O=s_j-s_i>0, L=N_j-N_i,
    C=(C_j-3^O C_i)/2^N_i,
    Delta=beta*2^d_p -alpha*2^d_m*3^O,
    A=3^s_i Delta, B=Delta C_i-alpha*2^(N_i+d_m)C.

The actual intervening deposit C is positive and prime to 3. The unnormalized cancellation differs
from (A,B) by a common positive integer. Since alpha,beta are coprime units
at 3, Delta is a ternary unit and is coprime to alpha. Consequently

    rho=min(s_i,v3(B)),
    gcd(A,B)=3^rho*gcd(Delta,2^(N_i+d_m)C).

This is the entire content, not its ternary part alone. Let
gamma be the odd part of gcd(Delta,C), v_l=v2(X_l), and

    eta=alpha*2^d_m*3^O/(beta*2^d_p), y_j=p_j/3^q,
    extra=0 if d!=L+v_j-v_i,
    extra=v2(beta X_i/2^v_i-alpha X_j/2^v_j) otherwise.

Require the same row to be nonzero. Direct evaluation and division by the
displayed full content gives its ordinary-n quality exactly as

    Q=(2^N_i/3^s_i) J,
    J=2^(extra+min(v_i,L-d+v_j))*3^(rho-q)*g*gamma
                        /(y_j*|1-eta|*(1+|B/A|)).

For example, the binary factor in the primitive value follows from
v2(A n+B)=N_i+min(d_p+v_i,d_m+L+v_j)+extra. Substitute
|A|=3^s_i beta*2^d_p|1-eta| and the whole gcd; the powers of two and
3^q give the formula above. At binary macro boundaries its outside factor
is (128/243)^i. A supplier must beat this cost on the SAME selected J.
For shifted quality replace the primitive constant B by B-A before computing
the norm; the ordinary and shifted norms must not be conflated.

## Moving an original endpoint

Fix one left row and q. Set P=(W_j F_i-W_i F_j)/3^q. Move the right
original endpoint through an actual prefix F_j'=hF_j+b(0,1), where
h=3^O and b=2^N_j C_move, then choose a literal new terminal at that q.
Its new weight W_j' includes its actual clearing clock. Direct expansion gives

    P'=hP+V,
    V=((W_j'-hW_j)F_i-W_i*b(0,1))/3^q,
    det(P,P')=W_i/3^(2q)*[(W_j'-hW_j)det(F_i,F_j)
                              -b(W_j*3^s_i-W_i*3^s_j)].

V is integral as a whole because both P and P' are integral; no separate
integrality or price is assigned to its summands. The product of the two
complete coefficient gcds divides this determinant. A zero determinant
records repeated primitive directions, not cumulative gain.

At n=4194303, left cut 22, q=18, move the right cut from 26 with offset
23 to 38 with offset 19. Here h=243, C_move=1985 and the actual original
gap is twelve steps, not a seven-step binary macro. The normalized level
contents change from 134217728 to 51405389824=383*134217728. The ordinary
qualities change from 33554432/666748950527 to 34359738368/8438759141.
This is a finite repair; the driver has no proved cofinal growth law.

## Which content persists

For m coprime to 6W_i, both coefficients of P_j vanish modulo m if and
only if

    C_i,j=0 mod m, W_j=3^(s_j-s_i)W_i mod m.

Indeed the leading coefficient first gives the weight congruence because
3^s_i is a unit. The constant coefficient then gives W_i*2^N_i C_i,j=0.
The converse follows by substitution. If m already divides the old content,
it persists at j' if and only if

    C_move=0 mod m, W_j'=hW_j mod m.

An original odd step has C_move=1 and destroys every such nontrivial old
factor. An even step still requires the weight congruence. A whole binary
macro has deposit 251 or 287; persistence through two different macros
would require m to divide their gcd, which is 1. Fresh factors may appear.
For the 383 example, all actual offsets at right cuts 26 through 48 retain
383 at 36,37,38 and none at 39. This is replenishment, not monotone content.
