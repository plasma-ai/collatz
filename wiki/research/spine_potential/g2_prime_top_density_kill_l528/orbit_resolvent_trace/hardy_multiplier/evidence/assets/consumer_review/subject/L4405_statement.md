# L4405: statement

[cut]

Fix an odd integer a>=3, c in {-1,1}, and a positive integer n
whose whole orbit under T(x)=x/2 for even x and (a*x+c)/2 for odd x
stays positive. Put x_t=T^t(n), F_N(s,u)=sum_(t<N)s^t*u^(x_t),
and F=sum_(t>=0)s^t*u^(x_t). Use normalized circle measures.
The following are equivalent:
(i) the orbit is bounded;
(ii) F belongs to Q(u)(s);
(iii) along some N_j tending to infinity there are polynomials
      h_j(s,u), h_j(0,0)=1, with
      sup_j (||h_j||_(H^2(D^2))^2+||h_j*F_(N_j)||_(H^2(D^2))^2)<infinity;
(iv) liminf_(N->infinity) integral_(T^2) log(1+|F_N|^2)<infinity.
If the orbit has preperiod K and period p, the choice h=1-s^p
has total energy at most 2+2K+2p for every N>=1.

[cut]
