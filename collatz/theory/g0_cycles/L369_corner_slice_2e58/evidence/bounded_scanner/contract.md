---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/contract
desc: |
  Computational contract for the bounded corner scanner: exact finite domains,
  certified constants, certificate semantics, complete candidate and interval
  accounting, independent checker implementation, and larger-rung limitations.
tags: []
sources: []
created: 2026-09-11T23:36:59Z
updated: 2026-09-11T23:36:59Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/contract

The consumer accepts the following finite statement: every odd integer in each
specified slice is either excluded by the safe floor-adic pinch or has a valid
DIP/BUDGET certificate. A missing record, duplicate, out-of-range candidate,
invalid forced-orbit certificate, accounting mismatch, or survivor prevents
acceptance. There is no extrapolation to a larger slice or the full cell.

## Inputs and convention

The external cell inputs are K=205632218873398596256 and
A=325919355854421968365. The map is shortcut T: T(x)=x/2 for even x and
T(x)=(3x+1)/2 for odd x. The scanner groups this trajectory between odd values,
writing y_j=(3*y_(j-1)+1)/2^a_j with a_j=v2(3*y_(j-1)+1). Certificate depth n
counts these odd-to-odd blocks; c_n is the sum of their valuations. K counts
odd blocks, while A counts total halvings.

The certificate's floor is the rational T'=(3^K-2^K)/(2^A-3^K), with positive
denominator. The analytic auxiliary floor U=1/(exp(Lambda)-1), where
Lambda=A*ln(2)-K*ln(3), satisfies T'=U*(1-(2/3)^K). Here U is the quantity
called T in the supplied proof; naming it U avoids confusing it with the map.
All acceptance operations use integers. Floating-point wall-clock readings
affect only diagnostics.

The supplied
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 proof, sections 4--7, supplies the pinch and certificate soundness arguments]].
The constant derivation is reused from the claim's
[corner kernel](../util/corner_kernel.py), through
[the constant adapter](util/certified.py). It is re-executed in every checker
process; neither the adapter nor checker reads generated success output.

The derivation uses ln(2)=2*atanh(1/3) and
ln(3)=ln(2)+2*atanh(1/5), with directed integer rounding and explicit series
tails at 520 fractional bits. It encloses Lambda positively and pins
floor(Lambda*10^32)=8900755224 on both sides. Degree-five exponential bounds
have remainder below Lambda^6. Taking reciprocals yields a 400-bit sandwich;
(2/3)^3<1/2 and K//3>999 justify the downward adjustment from U to T'.
The sandwich certifies:

- floor(T')=11235001691093021257301, denoted F.
- T220=floor(T'*2^220), equal to
  `18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185`.
- All 200 band edges E_r=floor(U*(1+(2/3)^r)), each more than 2^-84 from an
  integer, with E_200=F.

The exact lower and upper 400-bit numerators, Lambda bounds, every edge, all
scales and guard exponents, cell inputs, range, and cap occur in each manifest.
The checker regenerates them and requires exact agreement. The shared
dependency is this certified-constant derivation, not either engine's
enumeration or kill implementation. This implementation separation is an
author cross-check and does not constitute independent verification.

Only the following domains are supported. Endpoints below are integer
endpoints: x is in (F,F+H], corresponding to the integers of (T',T'+H].

| h | H=2^h | Inclusive top F+H | Odd integers | Candidate census |
| --- | --- | --- | --- | --- |
| 50 | 1125899906842624 | 11235002816992928099925 | 562949953421312 | 332 |
| 54 | 18014398509481984 | 11235019705491530739285 | 9007199254740992 | 581384 |

The depth cap for retained full cases is 3000. Diagnostic caps can be any
integer from 1 through 3000; a survivor at a smaller cap remains unresolved.
Both scanner and checker refuse other height exponents and invalid caps.

## Coverage and pruning

Write L=T_LO, the certified lower numerator at scale 2^400, and q=2^90.
The necessary safe keep condition for z=v2(x+1) is

`3^z * (x*2^400-L) * (q+1) >= 2^z * L * q`.

The adapter checks eta>2^-75 for the smallest slice integer, where
eta=(x-T')/T'. The neglected correction is at most
2^-999*(1+2^75), smaller than 2^-90, so rejection by this keep test excludes
a cycle minimum. No approximate logarithm chooses a cutoff.

The C scanner enumerates bands in descending r, clipping each
(E_(r+1),E_r] to (F,F+H]. In band r it emits exactly x=-1 modulo 2^(r+1), in
increasing x. It retains all nonempty clipped intervals, including those with
no candidates. Their consecutive boundaries must match, and their total odd
count must be H/2. Each band's predicted progression count must equal its
actual emitted count.

The Python checker independently partitions odd integers by their exact
z=v2(x+1). Such integers satisfy x=2^z-1 modulo 2^(z+1). For each z the kept
region begins at the exact integer ceiling

`ceil(L * (3^z*(q+1)+q*2^z) / (3^z*(q+1)*2^400))`.

It aligns that cutoff to the congruence class, verifies the first kept value
and any preceding in-slice class value directly against the keep inequality,
and counts both the full odd class and kept portion. No z beyond the checked
bound can occur, because 2^z-1 would exceed the slice top. Distinct z classes
are disjoint. Their full counts sum to H/2.

A heap merge supplies every expected candidate in increasing order. Each
certificate record must equal the next expected integer, and both streams
must end together. Thus a dropped candidate and compensating duplicate cannot
evade the checker by preserving the total. The checker also reconstructs the
scanner's clipped-band accounting and compares every interval field. The
band and zero-run candidate streams agree literally on these two complete
finite domains; no claim of agreement for arbitrary future slices is needed.

For each h, the checked whole-slice identity is

`H/2 = pinch_excluded + candidates = pinch_excluded + DIP + BUDGET`,

with survivors=0 and each candidate counted once. Even integers are outside
the odd-start cycle-minimum domain. A candidate checksum is diagnostic;
neither its value nor matching aggregate totals substitutes for stream
equality and certificate replay.

## Witness semantics

A record consists only of its offset x-F, kind, and depth n. These data are
sufficient: the entire integer orbit prefix is forced by x. The checker walks
it with the repository's canonical odd map and collects c_j.

DIP requires y_n<x, with 1<=n<=cap and n<K. BUDGET requires n<=K-172 and the
strict integer inequality

`(P_n*2^100 + (2^(c_n-n)-1)*(2^100-1)*2^(n+1))*T220 > 3^(n+1)*2^100*(x*2^220-T220)`.

Here P_n is the sum of `3^(n-j)*(2^c_j-2^j)` over j=1,...,n. The tail guard
follows from 2^100*2^171<3^171. The C scanner updates P_n by the forward
recurrence; the Python checker evaluates the defining sum backwards at the
claimed depth. Neither accepts a caller-supplied orbit, P_n, or valuation.
The checker tests the stated witness, without requiring it to be the first
available certificate. DIP/BUDGET labels and maximum witness depth therefore
need not be invariants between differently ordered discovery engines.

Reaching the cap without a certificate produces an S record, completes the
scanner's accounting, and exits 3. The checker rejects S. Exits 2 from the
scanner indicate invalid inputs or an implementation/I/O failure; they do not
establish any completed scan. The standalone checker exits 0 only after
complete coverage, every certificate, and every accounting field pass, and
otherwise exits nonzero. All guards remain active under Python optimization.

## File formats and execution

Each `case_2e<h>.json` has exactly three keys: `format` (L369_BOUNDED_V1),
`input` (the complete parameter/constant record), and `accounting` (all clipped
bands and recomputable aggregate counts). Big integers in manifests are
decimal strings; small counters and settings are JSON integers. The checker
rejects duplicate keys and compares the complete input record with its
regenerated expected value, including types and the consumer's requested h.

Each `case_2e<h>.tsv.gz` decompresses to ASCII. Its header is the tab-separated
tuple `L369_CERT_V1, h, cap, F, T220`. Every following newline-terminated record
has three tab-separated fields: positive decimal offset, D/B/S, and decimal
depth. There is no footer. These requirements apply to the decompressed record
stream: noncanonical integers, malformed records, any data after the final
expected record, and premature EOF fail. Invalid or truncated gzip members also
fail. The checker permits gzip zero padding and concatenated members when the
complete decompressed stream is exactly the required record stream; an empty
final member therefore does not change acceptance. The driver emits one gzip
member with timestamp zero and no embedded filename for deterministic output.

The compiler consumes `util/scanner.c` with C11, optimization, and GMP flags
resolved by pkg-config. Its arguments are h, cap, input file, certificate file,
and accounting file. Its input file starts with L369_INPUT_V1, followed by one
decimal integer per line: K, A, F, T_LO400, T_HI400, T220, E_1,...,E_200.
The C input reader refuses missing, malformed, oversized, or extra tokens.
It checks the full band census before walking any orbit, so corrupted edges
cannot silently expand the workload beyond the supported candidate counts.
GMP holds orbit and certificate arithmetic; native counters are checked to fit
the required 64-bit unsigned-long platform and the two bounded domains.

The default [driver](main.py) builds and freshly scans both cases, then invokes
the checker as a separate process for each output. It runs the supplied
[reference driver](../main.py) with `--full` and requires its successful exit
and both reported kill scopes. It separately regenerates the reference
candidate lists and compares every offset literally with the scanner stream.
No cached summary participates. The reference's other larger-rung operations
are census formulas, not kill scans.

The quick mode executes only the complete 332-candidate case. Replay validates
both retained pairs without discovery or reference killing; quick replay
validates only the 332-candidate pair. Every driver mode runs the checker fault
controls. Fresh modes also exercise the cap-2 survivor and scanner range/cap
refusals. All modes are single-worker and use a 1700-second driver deadline,
with at most 1200 seconds for any subprocess; a timeout is incomplete work.
Optional measurements and stdout captures belong in private or ignored output,
and are distinct from the mathematical input pairs retained in assets.

## The 2^60 input gap

The supplied proof and
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|2^60 door]]
report a census of 47,934,314,122 and a contiguous missing interval containing
1,073,741,855 integers. The accessible retained inputs provide neither an
exact endpoint pair with its inclusion convention nor a complete surviving
scan/accounting record for the purported remainder. A length alone determines
neither the interval's location nor its candidate population. No exact gap
range can be offered from these inputs, and the reported remainder is not
certified by this product. The two retained small-case certificates establish
no 2^58 or 2^60 scan result.
