[cut]

statement: |
  Let W_0,...,W_4 and N_0,...,N_4 be positive integers, and extend
  both sequences by U_{j+5}=U_{j+1}+U_j. Put
  d_j=W_{j+1}-W_j, g_j=N_{j+1}-N_j-d_j,
  Q_j=3d_{j+1}-2g_j, D_j=5d_j-Q_j, and h_j=3W_j-2N_j.
  Suppose each of the six streams d_j, g_j, D_j, Q_j,
  Q_{j+1}-Q_j, h_{j+1}-h_j is strictly positive for j=0,...,4.
  Define the literal word w=product_{j>=0} 1^{d_j}0^{g_j}.
  For O_t=sum_{s<t} w_s, put S_t=sum_{s<t} w_s 2^s/3^{O_{s+1}},
  P_t=3^{O_t}/2^t, and nu(w)=-lim_t S_t in Z_2. Define a_t
  as the number of consecutive ones starting at t (zero at a zero),
  B_t=3a_t-2t, and pd(t) by B_t>=B_s for all s>=t.
  Then P_t(1+S_t) tends to infinity in R, and for every integer V>=0
  there is K>=0 such that t>=K and pd(t) imply a_t>V. There are infinitely many
  pd anchors. The seed nu(w) is transcendental over Q; in particular
  it has infinitely many nonzero binary digits.

  More precisely, let M act on columns by
  M(u_0,...,u_4)^t=(u_1,u_2,u_3,u_4,u_0+u_1)^t, and let
  T=diag(M,M) act monomially on z=(x_1,...,x_5,y_1,...,y_5).
  For q_j=e_1^t M^j set F_1(z)=sum_{j>=0} x^{q_j} and
  F_2(z)=sum_{j>=0} y^{q_j}. For 0<=i<=4 put
  alpha_{i+1}=2^{N_{i+1}}/3^{W_{i+1}} and
  alpha_{i+6}=2^{N_i+d_i}/3^{W_{i+1}}.
  These functions converge in the open unit polydisc over C_2;
  1,F_1,F_2 are linearly independent over Qbar(z), and
  1,F_1(alpha),F_2(alpha) are linearly independent over Qbar in C_2.
  The exact identity is
  -nu(w)=1+(3^{W_0}/2^{N_0})(F_1(alpha)-F_2(alpha)).
  The six finite positivity tests hold for
  W=(30,35,41,48,56), N=(40,47,55,64,75), and for every simultaneous
  positive integer multiple of these two initial vectors.

[cut]

The conclusion is TIF* for a specified, infinite family of Perron schedules.
The proof establishes the stronger conclusion that their 2-adic seeds are
transcendental. The literal word starts with the displayed first run; no
unstated prefix or rescaling of its seed is used.

[cut]

This is not a theorem about every Perron schedule or the full L527 horn.
There is no asserted realization by a nonnegative integer: transcendence
excludes that realization.

[cut]

No project claim is a proof premise. L601 supplies the name TIF* and
L577(E) supplies the comparison with the TENDING clearance formulation;
the seed and word-level clearance arguments are proved directly here.
Their wider equivalence and realized-orbit theorems are not needed.

[cut]
