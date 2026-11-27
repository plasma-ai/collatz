---
name: theory/g1_tower/L3356_short_contact_primitive_witness/_proof
desc: "Exact first-deposit rank, saturation at two, and the replayable primitive finite witness."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:06:38Z
---

# theory/g1_tower/L3356_short_contact_primitive_witness/_proof

## Scope and certificate

Use the full source and weighted image definitions of L3353. The exact parity prefix, source coefficients, polynomial coefficients, both raw endpoints and the asserted odd content are retained in `evidence/assets/short_contact_n181.json`. These are witness inputs, not a success receipt. Their complete verification is the elementary procedure below.

1. Traverse the parity prefix. Each even step at cumulative odd count m and even count j adds 2^j to f_m. Each odd step completes J_m. Check every stored f_m against this reconstruction.
2. Multiply the stored P by this source through degree N-1. Check every coefficient n<k<N is zero; set C to the degree-n truncation.
3. Evaluate both endpoints by integer weighted sums at q0=2/3. Recompute the complete gcd and remove its full power of two to obtain D. No coefficient gcd or selected prime support replaces this operation.
4. Divide both endpoints by D. Check the multiplier-three guard, the nonzero original-bank value, the exact weighted one-norm, the full positive source price and M=N+J_(N-n-1).
5. Compare rational numbers by cross multiplication to check D_P(Y+S_n)<2^(M-15)=2^338 and |Yu+v|<=D_P(Y+S_n).
6. Independently compute the parity prefix's bank residue rho modulo 2^M from its affine branch. Check rho*u+v=0 modulo 2^M but rho!=Y modulo 2^M.

The retained replay performs all six steps with integers, Fraction and gcd, independently of the lattice routines. The normalized value has 338 bits, so it is nonzero. The strict upper bound below 2^353 contradicts the necessary integer ceiling if Y were the actual bank. Step 6 states exactly why the certificate concerns a formal bank.

## Computing the complete odd image

For a chosen reversed support S subset {0,...,n}, use the contact matrix

    A_(j,m)=f_(m+j), 1<=j<N-n, m in S.

Find its rational kernel, clear denominators in each row and divide each row's coefficient gcd. This gives an integer lattice of full rank in the rational kernel. If its reduction modulo two has a row dependence, choose one participating row and replace it by the sum of the participating rows divided by their common divisor. This divisor is even. The rational span is unchanged and the lattice index in its integer saturation strictly decreases. The process therefore stops.

At termination the rows have a full-rank minor odd modulo two. Solving through that minor shows that every kernel vector over Z_(2) is their Z_(2)-linear combination. Thus the basis spans the entire required coefficient module over Z_(2). The rational span also gives the same real coefficient metric. Odd indices in an integer kernel basis do not alter either of these objects.

Evaluate this basis at both endpoints, compute its complete odd-saturated image and the exact quotient metric. The primitive-quotient construction of L3348, used by L3353, pays a real minimizing lift by odd reconstruction. For the retained witness all coefficients, denominators and endpoint content have already been cleared and are replayed directly, so no infimum-attainment assumption is used in its certificate.

## The anchor obstruction and shorter contact

Suppose an anchor m_i has its first nonzero future source coefficient at offset d_i. For pairwise distinct d_i, sorted increasingly, and R=N-n-1>=max d_i, the rows j=d_i give a triangular minor of the contact columns. Its diagonal entries f_(m_i+d_i) are all nonzero. The columns are independent over Q. This is an all-order support obstruction, valid for either source sign and every odd multiplier.

It does not classify the larger support of all points inside all selected long runs. Exact tests on the entropic source with seed 3 find full column rank at N=floor(9n/5) on those larger supports through stage 40. At N=floor(8n/5), the supports through stages 21 and 24 instead give respectively

| n | N | support size | kernel dimension | image rank | M |
|---|---:|---:|---:|---:|---:|
| 181 | 289 | 123 | 16 | 2 | 353 |
| 485 | 776 | 330 | 40 | 2 | 935 |

Both exact complete-image calculations have a strict paid margin at the formal bank Y=2^89. Only the degree-181 instance is claimed here as a separately retained integer witness. Neither test supplies arbitrary-H1 restricted rank, a cofinal margin or an integer realization of the formal word.

## Controls and gap

Actual source checks for seeds 27 under 3x+1, 7 under 5x+1 and 17 under 3x-1 yield no strict exclusion. The five chart is Y=3x+1; its admissibility is retained. Positive 3x-1 cycles do not satisfy the needed injective H1 hypotheses. The original root fixture remains Delta(s)=9(s-7)/4096, with reset M=1 and chart Y=8 at s=7.

The open step is a cofinal paid bound selected from one positive integer H1 source. The finite certificate neither supplies that estimate nor refutes it.
