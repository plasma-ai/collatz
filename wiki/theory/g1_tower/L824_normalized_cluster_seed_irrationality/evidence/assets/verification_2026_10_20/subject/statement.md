[cut]

statement: |
  Let d_j,g_j>=1 be integers, r_0=0, r_{j+1}=r_j+d_j+g_j,
  and w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}....
  Put O_n=sum_{t<n}w_t, C_0=0,
  C_{n+1}=3^{w_n}C_n+w_n 2^n,
  Xhat_n=(3^{O_n}+C_n)/2^n,
  B_k=log_2(1+Xhat_{r_k}), and
  nu(w)=-sum_{t>=0}w_t 2^t/3^{O_{t+1}} in Z_2.
  Suppose Xhat_{r_k}->infinity.
  If nu(w) is rational, then for every fixed J>=1,
  limsup_{k->infinity}
  (r_{k+J}-r_k+d_{k+J})/B_k <= 1.
  In particular, for every sequence epsilon_j in {1,2},
  d_j=j+6 and g_j=floor((log_2(3)-1)d_j)-epsilon_j
  define a word with irrational seed. These words satisfy
  Xhat_n->infinity and TENDING: for every V there is N such that
  each t>=N with
  3 runDepth(t+s)-2s <= 3 runDepth(t) for all s>=0
  has runDepth(t)>V. Here runDepth(t) is the number of consecutive
  ones starting at position t, and is zero at a zero.
  Their all-one windows (t,L), with L>=1, satisfy
  floor(log_2(3^{O_t}+C_t))-t-L -> +infinity as t->infinity.
  In contrast, with d_j=floor(log_2(j+1))+6 and the same gap
  rule, every choice sequence still has DIV*, TENDING and that
  window-deficit conclusion, but the displayed cluster ratio
  tends to zero for every fixed J. No seed-value conclusion
  for this latter family is asserted.

[cut]

The proof also establishes DIV*, TENDING and strict subcriticality
directly for this family.
It does not exclude every DIV*/TENDING word or settle L527. It gives
irrationality, not transcendence, for the displayed family.
The logarithmic-depth family is an explicit surviving class:
TENDING alone cannot force this criterion's sufficient height margin.

[cut]
