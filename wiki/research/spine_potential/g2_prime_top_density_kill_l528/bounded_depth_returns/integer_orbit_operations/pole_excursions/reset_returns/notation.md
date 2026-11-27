---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/notation
title: "Exact words, original guards and completion conventions"
desc: "The 206 original companion, paired words, whole-future depths and explicit convergent input completions."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-31T21:28:12Z
---

# Exact words, original guards and completion conventions

***

Use the shortcut map $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$. Its rational extension uses numerator parity after reducing to odd denominator. For a binary word $W$ of length $L$ and weight $O$, define its carry by

$$T_W(x)=\frac{3^O x+C(W)}{2^L}.$$

Starting from carry zero, at position $i$ an odd bit replaces $C$ by $3C+2^i$ and an even bit leaves it unchanged. The literal cylinder is the residue $-C(W)3^{-O}\pmod{2^L}$.

For an ordinary orbit put $P_n(t)=3^{O_n(t)}/2^t$, $K_n(t)=(T^t(n)+1)/P_n(t)$, $d(x)=v_2(x+1)$ and

$$D_n(t)=\max_{s\ge0}\{3d(T^{t+s}(n))-2s\}.$$

Full depth includes the entire future. Along an even step $K$ increases by $1/P$ at that step; along an odd step it is constant. On a divergent ordinary orbit its finite limit is $\kappa(n)$, by L3924. The exact finite cutoff follows from

$$3d(T^s x)-2s\le 3\log_2(x+1)-s\log_2(32/27).$$

In particular $13\,\operatorname{bitlength}(x+1)$ is safe. The smaller coefficient $12.2$ is not justified by this bound.

## Fixed original acquisition

The input starts with $B$, of length 36 and weight 23. Take one positive integer $n\equiv6\pmod {103}$ in the indicated literal cylinder, and fix

$$m=A(T^{36}(n)),\qquad A(x)=-17+\frac{9(x+17)}{206},\qquad
\gamma=\frac9{206}\frac{3^{23}}{2^{36}}<\frac3{50}.$$

The cylinder supplies the factor two and the original residue supplies the factor 103 in $x+17$. At aligned clocks $t=s+36$ write

$$y_s+1=\frac{3^J}{206}(x_t-c),\qquad C=206y_s-3^J(x_t+1).$$

For $J\ge0$, $C$ is an integer and

$$c+1=-\frac{C+206}{3^J},\qquad \beta=c+\frac{206}{3^J}=-1-\frac C{3^J}.$$

The zero root $\beta$ follows its own input itinerary while the actual output is even. Throughout an aligned history,

$$K_m(s)=\gamma K_n(t)-\frac{\gamma(c+1)}{P_n(t)}.$$

Changing a word or padding chooses a different original pair. Within a displayed history $n,m$ never change.

## Exact words

The owned asset `evidence/assets/words.json` retains these words and the two complete ordinary source witnesses. $B,U,E_i,I$ are the original constructor of L4617; $E_o,Z_I$ are their paired outputs; $W_{19},Z_{19}$ are the expanding return of L4619. $W_z$ is forced by 47 output zeros, and $V$ follows pole $-200$ to $-17$.

| Name | Literal word |
|---|---|
| B | `111111111111010010101001001110111000` |
| U | `11110111000` |
| EI | `1100011111010101111111111011010101000101001110110001001010011110011000` |
| I | `1011010110110110110110110110110110110110110110110110111111001111100110110110100` |
| EO | `1000111101110001111011100011110111000111101110001111011100011110111000` |
| ZI | `0001111111111111111111111111111111111111111111111111100101100101001011001000000` |
| W19 | `011111110101100110010110010111110111` |
| Z19 | `110111111110111111111111111111111111` |
| Wz | `00100111000100101110000000011010101110111100011` |
| V | `0001110111000` |

The paired prefixes for any number $r\ge0$ of common $U$ blocks are

$$W_r=B U^r E_i U^{12}I W_{19},\qquad Z_r=U^r E_o U^{12}Z_I Z_{19}.$$

They have respective lengths $353+11r,317+11r$, weights $223+7r,220+7r$, and terminal state $(J,c)=(22,-10)$. Each assertion about their occurrence retains literal binary guards; coefficient identities alone do not assert occurrence. The common $U$ multiplier is $\mu=2187/2048>1$ and

$$T_U(x)+17=\mu(x+17).$$

The G entrance is the cut immediately before $I$, at input time
$t_G=|B U^r E_i U^{12}|$ and output time $t_G-36$. A paired state follows the literal exponent
update $J_{s+1}=J_s+f_s-e_s$, where $e_s,f_s$ are the input and output bits.

## Ordinary convergent input completion

For the two parametric families used below, append five input ones and let $L,O,C_W$ be the whole input word's data. Its terminal target residues are

$$ (3^O6+C_W)2^{-L}\equiv341\pmod {103},\qquad
C_W2^{-L}\equiv341\pmod9.$$

These identities hold for every parameter: at the preceding $-17$ phase the residue modulo 103 is $-17$, $U$ fixes that residue, and the last five ones send it to $341$ modulo 103. Five terminal ones give $-1=341$ modulo 9. The fixed prefixes are checked directly.

Two has order $2\cdot3^{O-1}$ modulo $3^O$. Thus

$$341\,2^{L+M}\equiv C_W\pmod{3^O}$$

determines $M$ modulo that order. The residue modulo 9 forces $M\equiv0\pmod6$. The order of two modulo 103 is 51, and $\gcd(2\cdot3^{O-1},51)=3$, so this exponent class is compatible with $M\equiv0\pmod{51}$. There are arbitrarily large such $M$. Set

$$n=\frac{341\,2^{L+M}-C_W}{3^O}.$$

This is a positive ordinary integer for large $M$, has the whole literal word, has the original residue 6 modulo 103, and ends at $341\,2^M$. Since $341\mapsto512\mapsto\cdots\mapsto1$ and $D(341)=3$, its terminal full depth is zero for $M\ge2$. Taking $M>3L+30$ also gives $n>2^L$ and all price bounds used below. No convergence assertion for the companion follows from this input completion.

This is the explicit specialization of [[theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_index|L4613's original guarded completion method]]. The universal constructions use the proof, not extrapolation from the finite exponent tests.
