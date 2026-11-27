---
name: theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_proof
title: "Bounds from the full cyclic inverse"
desc: "Author-recorded argument for L2732, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Bounds from the full cyclic inverse

***

Use the notation of L2731. In a run of letters one, the integer coordinates U
are successively multiplied by 3/2. At a letter e>1, t_i and d are odd, so
U_i is odd. Hence, for block i consisting of a_i-1 ones and a final 1+b_i,

    v_i = z_(start of block i)/2^(a_i-1) = rho c_i,

where c_i is a positive odd ordinary integer. This shared integer fact gives
rho<=v_i, and is not valid for arbitrary phasewise rational lattices.
Composing the entire block, including the adjacent block's normalization, gives

    2^(a_(i+1)+b_i) v_(i+1)=3^a_i v_i+(2^b_i-1).

Set beta=alpha-1, y_i=beta a_i-b_i. Their sum is -lambda<0. The recurrence is
v_(i+1)=r_i v_i+h_i, where

    r_i=2^(a_i-a_(i+1)+y_i),
    0<h_i=2^(-a_(i+1))(1-2^(-b_i))<2^(-a_(i+1)).

The full product of the r_i is 2^(-lambda). Solving around the circle yields

    v_i < F 2^(-a_i) sum_(t=0)^(m-1) 2^(y_(i-t)+...+y_(i-1)).

The term t=0 has exponent zero. Let R_i be the maximum of zero and the backward
sums of lengths 1 through m-1 ending before i. Since a full sum is negative,
R_(i+1)=max(0,R_i+y_i), and some R_s=0. One can take s at a minimum of the
prefix sums in a linear presentation; wrapped sums add the negative total.
Thus

    v_i < m F 2^(R_i-a_i).

Let c=max_i(a_i-R_i)>0. Then a_i<=R_i+c and
R_(i+1)<=alpha R_i+beta c. Starting at R_s=0 gives
R_(s+j)<=(alpha^j-1)c and a_(s+j)<=alpha^j c. Summing one full period proves
c>=K/(1+alpha+...+alpha^(m-1)). At an index attaining c, rho<=v_i gives the
first bound. The second follows from 3^5<2^8, so alpha<8/5.

For the run bound, put mu=E/K<2 and psi_j=S_j-j mu. Start at a maximum of psi.
The first letter must be one. If L ones precede the first big letter e, the
maximum property gives e-mu<=L(mu-1). Because e>=H+1 and mu<2, this forces
L>=H. Also Hm<=E-K<K, so m<K/H.

The first nonzero summand of T_0 has exact dyadic valuation L, and all later
summands have larger valuation. Consequently U_0=2^L c with c positive odd.
Using M t_j<2^(e_j-1) in the defining sum gives

    rho c < 2^(E-L-1)/D *
            sum_(e_j>1) 3^(K-1-j)/2^(E-S_(j+1))
          <= F 2^(-L-1) sum_(e_j>1) 2^(psi_(j+1)-psi_0)
          <= m F 2^(-L-1).

The middle inequality uses mu>alpha. All sums are over one closed word.

**Limits and controls.** The block bound is exponential in K for fixed m,
but C_m grows exponentially in m. It supplies no bound uniform in m. In
particular it does not force m to have order K/log K. Positivity and the
multiplier three enter the cyclic inverse and alpha. The multiplier-five
control (1,1,5) has shifted rho=5 and one-block bound 16/3, so the analogous
size argument preserves that cycle. The retained finite check covers 1623
words of lengths at most ten over {1,3,5} in 3^K<2^E<4^K, using exact powers.
The proof, not that finite check, warrants the quantified statement.
