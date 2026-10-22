[cut]

statement: |
  For each integer i>=1 put L_i=2^(i+4), kappa_i=25(i+1),
  u_{i,0}=3L_i, and, while u_{i,k-1}>kappa_i, define
  D_{i,k}=floor((u_{i,k-1}-3)/5) and
  u_{i,k}=u_{i,k-1}-2D_{i,k}-2.
  Let R_i be the first k with u_{i,k}<=kappa_i.
  Concatenate, for i=1,2,..., the blocks
  0 1^{D_{i,R_i}} 0 1^{D_{i,R_i-1}} 0 ... 1^{D_{i,1}} 0 1^{L_i},
  with exactly one zero preceding each displayed one-run, to form w*.
  For O_t=sum_{s<t}w*_s, the seed
  nu(w*)=-sum_{t>=0} w*_t 2^t/3^{O_{t+1}} in Z_2 is irrational.
  Consequently it is not a nonnegative integer, and no nonnegative
  integer shortcut Collatz orbit has parity word w*.

[cut]

Only irrationality is asserted. The proof establishes neither
transcendence of this seed, a quantitative digit-growth rate, nor
exclusion of all DIV*/TENDING words. L527 remains open.

[cut]
