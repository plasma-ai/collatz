---
name: research/g0_cycles/trace_integrality/segment_filters/positive_cone
desc: "Complete positive-filter failures on two actual sources and full-determinant signed repairs beyond the positive class."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# research/g0_cycles/trace_integrality/segment_filters/positive_cone

***

## Complete positive-cone failure and the tested signed repair

### Exact finite procedure with no coefficient or support cutoff

The positive-filter theorem reduces its entire coefficient cone to a
finite collection of source-derived zero-set unions. Normalize a nonzero support coefficient to shift
zero by rotating the output. This preserves positivity, rank and admission;
the cyclic wrap changes coefficients only by powers of two.

Every positive filter's target-one set is a union of translates of Z, has
exactly 2B elements, and contains Z in this normalization. Starting with Z,
enumerate every union of translates whose size is at most 2B. This is a
finite exact enumeration of all possible target-one sets for a positive
filter, without a coefficient range or a support-size bound.

For each size-2B union, its positive target word is already fixed: put a one
on that union and a two elsewhere. This selects the candidate from the
source zero geometry, before target integrality. The tested virtual forcing
polynomial is regular, so solve its unique full polynomial F exactly.
Check the coefficient signs, the full-D certificate, actual target
integrality, every forcing/cofactor row and original rank.

The normalization is complete for positive filters even when the target
period drops. It is not claimed complete for arbitrary signed filters:
signed coefficients can cancel a translated zero contribution, so their
target ones need not be such a union. In a singular source the uniqueness
step must be replaced by a full kernel calculation; the general rank
theorem itself does not require regularity.

`evidence/util/positive_supports.py` first runs the exact support-size-two/three/four
tests, using the same union law and a linear kernel. `evidence/util/positive_cone.py`
then completes the whole positive-cone enumeration with no such cutoff.

### Complete results and counterexamples

| Source tails | Partial unions | Size-2B unions | Positive filters | Integral positive filters | Integral positive strict descents |
| --- | ---: | ---: | ---: | ---: | ---: |
| (2,3,3,4,4) | 41 | 26 | 11 | 5 | 3 |
| (2,2,2,2,2,5,5) | 121 | 67 | 6 | 2 | 0 |
| (2,3,4,5,6) | 30 | 10 | 6 | 2 | 0 |

The two integral positive filters in each failure row are source rotations.
The four other positive filters are not integral, not merely uncertified.
Thus the assertion that *every actual positive paired source has an
integral descending positive filter of this virtual source* is false.
The two fully specified counterexamples are:

```text
tails=(2,2,2,2,2,5,5):
K=34, A=54, D=1337216809815415,
b=267443361963083, E=5,
source rank=(34,121339368002827339).

tails=(2,3,4,5,6):
K=30, A=50, D=920008774747975,
b=36800350989919, E=25,
source rank=(30,474609512712287).
```

Both are actual positive odd integer sources and both virtual state vectors
have denominator five. The statement restricted to ordinary b=1 remains
unknown; these are not ordinary countercycles. The complete positive-class
failure does not close the signed construction.

### A signed repair of the first complete-cone failure

Keep the same source-derived candidate words and permit negative
coefficients in their unique full filter. For the K=34 source, two words,
representing one target cycle, pass the full-D admission certificate and
strict rank. Each filter has all 34 coefficients nonzero, fourteen negative.
The target rank is

```text
(34,78765239576691403),
```

below the original maximum `121339368002827339`. The normalized denominator
test is prime to the full D, not merely to E=5. Every forcing and cofactor
row and every literal target row is replayed. This is a genuine signed
escape from an exhaustive positive-cone failure, not an untested proposal
to use more coefficients.

For the K=30 E=25 source, none of the ten union-derived words gives a
full-D-safe strict signed descent. Direct actual admission and rank also
find no such signed descent; this is not just a failed sufficient certificate.
This rules out that finite source-derived candidate family, not arbitrary
signed target profiles. [[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|L2672 supplies a different literal word with a full-D-safe signed certificate]]:
two source-relative prefix changes lower the maximum to464943055472735
at primitive period 30. All seven strict witnesses in its complete
1024-profile family lie outside every virtual zero union. Arbitrary
signed profiles are not exhausted, and an ordinary-source supplier
remains open.
