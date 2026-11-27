---
name: theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_proof
desc: "Proof of L8235, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_proof

***

The native word OOE OOOOEOOOEEE from n=27291 evaluates to
z=32788. Its affine calculation is the case r=1,w=5 of

    n=(2^(11r+3)w-47)/3,    z=3^(7r+1)w-17.

For the minimum assertion there are only 27290 possible positive
smaller heads. The evidence starts with the verified T-cycle {1,2}.
For each h=1,...,27290 it follows the actual integer trajectory until
it first reaches an already verified state. It rejects any visit to z,
any newly repeated state, and exhaustion of its traversal guard.
On reaching a verified tail, every state on the new finite path is
itself certified to converge without visiting z.

Induction on this procedure certifies all the smaller heads. The
complete calculation visits 43207 distinct settled states, adding
43205 transitions; the largest state is 53179010. Counts and maxima
are recomputed, not read as cached success. Since n itself reaches z,
it is the least positive ancestor of z.

The proof uses the finite set of candidate source integers, not a
bound on j in T^j(h)=z. Each source's entire later orbit is settled
by its verified tail. The traversal cap is a failure guard and cannot
silently certify an unfinished trajectory.

Finally direct arithmetic gives

    T(32788)=16394=T(10929),    10929<27291.

Thus the universal fixed-exit supplier fails, while a later meeting
repairs this exact instance. The computation does not settle any
unbounded family of source minima.
