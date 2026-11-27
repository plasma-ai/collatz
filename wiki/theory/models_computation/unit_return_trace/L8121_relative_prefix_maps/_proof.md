---
name: theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/_proof
title: "Legal-prefix binary maps and integral relative return pairs — proof"
desc: "Literal cubical halving and unit addition retain phases, denominators and maximum integer height, but do not yield a cycle separator."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Legal-prefix binary maps and integral relative return pairs — proof

***

Premises: [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]]. The uses are identified below.

### Literal prefix complex

For a nonnegative source \(s\), the vertices of \(X_s\) are

\[
 \Lambda_s=\{v\in\mathbb Z^r:0\le v\le u(s),\ Lv\le s\}.
\]

These are actual legal prefixes. To see this, take a complete legal execution and label its \(k\)-th firing at site \(i\) by \((i,k)\). That event requires its predecessor at the same site and at least \(\max(0,\lceil(Q_i k-s_i)/m\rceil)\) events at site \(i-1\). These relations form a finite acyclic poset because the chosen complete legal execution orders them. A count vector \(0\le v\le u(s)\) specifies an ideal exactly when \(Lv\le s\). Every linear extension of an ideal is legal. Conversely every legal word is such an ideal. A cube \((v,I)\) performs distinct
enabled sites \(I\), with the ordinary oriented cubical boundary. Such
firings commute legally since each only helps a different site's chips.
The complex is finite and contractible: remove maximal events one at a
time; removing a maximal event from an ideal never invalidates a remaining
event, and the resulting prism collapses to that event's zero face.
Its Euler sum also follows directly:
\(\sum_{v\in\Lambda_s}(1-1)^{e(v)}=1\), since only the completed ideal
has no enabled remaining event. Absolute prefix Euler characteristic
cannot be the separator.

### An actual halving map, with its source cost

Write \(a=(m-1)/2\), \(\epsilon_i(s)=s_{i+1}\bmod2\), and define the raw map

\[
 {\cal C}(s)_i=\lfloor s_i/2\rfloor+
 a(1-s_i\bmod2)+(Q_i/2)(s_{i+1}\bmod2).
\]

For a prefix \(v\), direct substitution gives

\[
 {\cal C}(s-Lv)={\cal C}(s)-Lw,\qquad
 w_i=\left\lfloor\frac{v_i+\epsilon_i(s)}2\right\rfloor.       \tag{4.1}
\]

If an original firing increments \(w_i\), its current \(\epsilon_i\) is
one. Since the original firing was enabled, the transformed count at site
\(i\) is at least \(Q_i/2+Q_i/2=Q_i\). The retained firing is legal.
Otherwise the transformed state is unchanged. This gives an actual
map \(X_s\to X_{{\cal C}(s)}\), with

\[
 u({\cal C}(s))=
 \left\lfloor\frac{u(s)+\epsilon(s)}2\right\rfloor+
 u({\cal C}(\operatorname{stab}s)).                         \tag{4.2}
\]

An unfinished transformed endpoint is stabilized normally; no chips are
erased. On chains, send a cube to its image when all its directions
survive, and to zero in that dimension otherwise. The coordinatewise
cubical map (4.1) commutes with boundary.

Doubling sends \(v\) to \(2v\) from source \(2s\), subdividing every cube
into \(2^{|I|}\) unit cubes. It is legal: from doubled chips the original
word can be performed twice; all coordinatewise partial subdivisions are
legal as well. Since
\({\cal C}(2s)=s+a\mathbf1\), the halving composite keeps exactly one
subcube per direction and is the literal inclusion
\(X_s\hookrightarrow X_{s+a\mathbf1}\).
For production three this adds one chip at each site. For production five
it adds two. Threshold 10 still admits the production-three identity;
the construction has used evenness, not full dyadicity.

### Gluing to the native complex

Put \(s_k=b+k\mathbf1\), \(f_k=\operatorname{stab}s_k\), \(u_k=u(s_k)\).
Retain the inputs with \(u_k\le H\mathbf1\), and let \(E_H\) be the direct
sum of their prefix complexes. The input set is finite since \(u_k\ge kx\).
Adding one sends \((k,v,I_0)\) to \((k+1,v,I_0)\), or to zero when the
whole execution leaves the height cap. Monotonicity of odometers makes
the discarded inputs an invariant relative boundary. The input index is
never identified modulo a return.

Map every vertex of component \(k\) by the stabilization augmentation
\(\pi(k,v)=t^{u_k}[f_k]\), and map higher-dimensional chains to zero.
It is a chain map: an edge has equal vertex augmentations. The prefix
count \(v\) and the actual remaining count \(u_k-v\) sum to the retained
whole height. Additivity of stabilization gives \(\pi I=T\pi\), including
boundary exits.

An explicit combined finite complex is the mapping cylinder

\[
 M_{H,j}=N_{H,j}\oplus E_{H,j}\oplus E_{H,j-1},\qquad
 d(n,e,h)=(d_Nn+\pi h,\ d_Ee-h,\ -d_Eh).
\]

Both \(d^2=0\) and commutation with \(\operatorname{diag}(T,I,I)\) follow
term by term. The retraction \(r(n,e,h)=n+\pi e\) is a chain map.
Thus actual prefix cells, native lattice states, literal unit addition and
whole-height relative boundaries are in one finite object.

Exact limitation: the two prefix summands cancel in supertrace; the
cylinder retracts to \(N_H\). This particular addition of contractible
legal geometry supplies no extra separator. A useful relative boundary
would have to retain additional reachable-height information.

The finite evidence checks cubical halving/doubling on 3,433 cells, the gluing
augmentation and inclusions on 5,880 prefix cells, and threshold-10
projection on 1,698 actual events across all binary heights. The whole
large threshold-10 cubical matrix was not materialized; the formulas and
proofs, not an unstated exhaustive run, warrant its construction.
## Relative return checkpoints and endpoints

This pair keeps specified endpoints as a relative boundary, rather
than gluing only contractible prefix complexes to the native graph.

Let \(d\) be the least positive integer with \(p=dx\in\mathbb Z^r\),
let \(X_k=X_{b+k\mathbf1}\) be the actual legal cubical complex, and put

\[
 A_k=\{jp:0\le j\le\lfloor k/d\rfloor\}\subset (X_k)_0,
 \qquad Y_k=C_*(X_k,A_k;\mathbb Z).                         \tag{12.1}
\]

Each checkpoint is an actual legal prefix: execute complete input-\(d\)
returns successively, with the remaining input chips left in place. This
uses ordinary integral firings. The rational controls have their original
values \(d=5,7\), not \(d=1\).

Since \(X_k\) is contractible and \(A_k\) is a set of
\(\lfloor k/d\rfloor+1\) points, the long exact sequence of the pair gives

\[
 H_1(Y_k)\cong\ker\!\left(\mathbb Z[A_k]\xrightarrow{\rm sum}\mathbb Z\right)
       \cong\mathbb Z^{\lfloor k/d\rfloor},\qquad
 H_j(Y_k)=0\quad(j\ne1).                                  \tag{12.2}
\]

There is no torsion assertion inferred from a mod-two computation: (12.2)
is the integral proof. For calibration the full cubical boundary matrices
were also reduced independently over the field of two elements.

The literal unit inclusion \(I_k:v\mapsto v\) sends
\((X_k,A_k)\) into \((X_{k+1},A_{k+1})\). A complete return put first gives
the legal translation \(J_k:v\mapsto v+p\) from \((X_k,A_k)\) into
\((X_{k+d},A_{k+d})\). Both are cubical chain maps. On the basis whose
boundary is \([jp]-[(j-1)p]\), their maps are respectively
\(g_j\mapsto g_j\) and \(g_j\mapsto g_{j+1}\), in the displayed new
input components. Keeping input components separate is essential.

At a whole-height cutoff, retain every component with its actual odometer
at most the cutoff and send an exiting component to zero. The input indices
strictly increase under \(I\), so its ordinary trace, and every positive
power trace, is zero on this finite relative complex. The nonzero homology
has survived, but it has not made a forbidden height reset valid.

The first tests gave relative Betti ranks
\(0,1,2\) at inputs 0, 1, 2 for the terminal and both production-five
fixtures. For \(19/5\) the rank is zero at inputs 0 through 4 and one
at 5 and 6; for \(5/7\) it is zero at 0 through 6 and one at 7 and 8.
All other Betti numbers vanish. There were 7,148 exact relative chain-map
checks across these five fixtures. The threshold-10 return was tested by
its full actual executions and the integral pair argument; its much larger
cubical boundary matrix was not enumerated for this test.

### A relative boundary at the actual maximum height

For a returned source \(s=b+Lq\), \(q\in\mathbb N^r\setminus\{0\}\),
use the two endpoints instead:

\[
 Z_q=C_*(X_s,\{0,q\};\mathbb Z).
\]

The phase-aware halving map sends these endpoints to
\(0,\lfloor q/2\rfloor\). It induces the identity on
\(H_1\cong\mathbb Z\) while the latter vector is nonzero; it induces zero
when the endpoints coalesce. Thus the successive relative groups form one
interval of length exactly \(\operatorname{bitlength}(\max q_i)\).
This is a finite integer-height invariant that the previous mapping
cylinder did not retain.

At the least return inputs the interval lengths are 1, 6, 4, 7, 6 and 8
for terminal, \(19/5\), \(5/7\), the two production-five fixtures and
threshold 10. The reverse sign controls give 3 and 7. Every event of the
positive returned-input binary sequences was replayed, including 1,698
events for threshold 10; their endpoint maps and the reverse endpoint
maps were checked. The relative halving map over the direct sum of levels
is again nilpotent. Its trace cannot distinguish any of these positive
return intervals.

The simpler attempted pair \((X_k,\{0,u(k)\})\) is **not** preserved by
literal input inclusion. Already on the terminal fixture, the endpoint 1
of the interval at input one is an interior point of the interval
\([0,2]\) at input two. Formula (12.1) is the boundary-compatible repair.

**Limitation.** Relative topology does preserve the input denominator
and the exact binary height, but these particular integral homology groups
and maps have the same form on every control. A nonzero relative group is
not the desired sign or vanishing theorem for a dyadic coefficient-three
return. Such a theorem remains open.

## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
