[cut]
For T(n)=n/2 at even n and (3n+1)/2 at odd n, let x_0,...,x_L
 be pairwise distinct positive integers with x_(i+1)=T(x_i) for i<L.
 For every integer k>=0, #{i<=L:x_i<=2^k}<=4*2^(39k/40).
 If x_i>=M>=1 for every i, then sum_(i=0)^L 1/x_i<=K*M^(-1/40),
 where K=8/(1-2^(-1/40)). Consequently the logarithmic +1 carry
 of any such prefix is at most (K/3)*M^(-1/40). No assertion about
 the trajectory after L, or about a repeatedly traversed cycle, is made.
[cut]
