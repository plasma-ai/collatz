# L5335: statement and mathematical conventions

Let F,T be finite nonnegative real square matrices, alpha a nonzero nonnegative row and beta a strictly positive column. Assume every row of T is nonzero. Delete states not reachable from alpha by words in F,T. If W(n)=alpha*A_b(n)*beta satisfies W(n)>=W(C(n)) for every n>=2, then the spectral radius of F+T on the retained states is at most 2. In particular no tuple satisfying the L5327 criterion, including its strict row-growth condition, exists in any finite dimension.

## Statement and consequence

Use row products in actual most-significant-first order, with F for 0,
T for 1, and b(n) omitting the leading 1. The theorem requires positive
beta and no zero row of T, but no carry relation, irreducibility,
invertibility, rank bound or growth premise. If strict row growth
F1,T1>=lambda1 with lambda>1 is imposed, the reachable block sum has
radius at least 2lambda. Thus L5327 has no model.

This rules out the nonnegative carry-construction branch, including its
singular and reducible strata. It leaves polynomial properness at radius
2 and terminal columns with zeros outside its conclusion. It does not
exclude all nonnegative rational series or prove boundedness.

Reachability is essential: F=T=diag(1,100), alpha=(1,0), beta=(1,1)^T
gives W=1 while the untrimmed radius is 200. Terminal positivity is also
essential: W(n)=1+n*1_(3 divides n) is weak and nonnegative rational,
with block-sum radius 4 in its natural representation and zeros in the
terminal column. It is not proper on units. The proof describes that
representation and the [[research/models_computation/weak_proper_interpretations/inverse_period_boundaries|boundary examples]]
record the false shortcuts that the proof avoids.


