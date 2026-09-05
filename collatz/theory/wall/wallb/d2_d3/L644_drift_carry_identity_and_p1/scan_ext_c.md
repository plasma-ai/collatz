---
name: theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/scan_ext_c
desc: |
  The exhaustive C head scanner behind L644's finite-domain facts
  (unit heads to 2^30 plus / 2^28 twin; offset floors, class
  census, in-window zeros). Verbatim C source in the fenced block
  below — a wiki page-name rule bars raw .c files, so the source
  ships fenced; extract to scan_ext.c and compile with cc -O3.
  sha256 of the extracted file must equal
  d2cdc7d8d4078bb06fb33cff88fc579c0a9ab08231a9f3d0c705e63e69c7cf3d.
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:30:29Z
---

# theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/scan_ext_c

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|..]]

Extract the fenced block below to `scan_ext.c` (strip nothing), verify
`shasum -a 256` = `d2cdc7d8d4078bb06fb33cff88fc579c0a9ab08231a9f3d0c705e63e69c7cf3d`,
compile `cc -O3 -o scan_ext scan_ext.c`, and run as
`./scan_ext <bits> <sign> <offset-cap>` (e.g. `./scan_ext 30 1 12`
for the plus domain, `./scan_ext 28 -1 12` for the twin). The fence is byte-pinned
to the exact source that produced the claim's finite-domain record
— its internal comment header carries the originating campaign
marker, preserved verbatim so the hash certifies identity; like
every committed output, the record itself carries zero evidentiary
weight: verify by re-running.

```c
/* CONVERGE 21.3 -- exhaustive head-side extension of the l=1 arm audit.
 *
 * Independent C re-implementation of the stated rule (mod-9 gap table,
 * margin-sign deep test, offset identity d = j + D - bitlen(h) + 2).
 *
 * Completeness: d is non-decreasing along the walk (j + D grows by 1 or 2
 * per epoch), so once j + D - b + 2 >= KMAX no later first mismatch can have
 * d < KMAX.  The walk therefore stops there, and every first mismatch with
 * d < KMAX in the head domain is found exactly.
 *
 * Reports, per bump level and margin class (m = -1 / m > 0 / m <= -5), the
 * minimum offset attained and the count of in-window l=1 events (d <= 2).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

/* least a >= 0 with 2^a x = 2 or 8 (mod 9), indexed by x mod 9 */
static const int GAP_PLUS[9] = {-1, 1, 0, -1, 1, 2, -1, 3, 0};
/* least a >= 0 with 2^a x = 1 or 7 (mod 9) */
static const int GAP_MINUS[9] = {-1, 0, 3, -1, 2, 1, -1, 0, 1};

static inline int bitlen(u128 x) {
    unsigned long long hi = (unsigned long long)(x >> 64);
    if (hi) return 128 - __builtin_clzll(hi);
    unsigned long long lo = (unsigned long long)x;
    return lo ? 64 - __builtin_clzll(lo) : 0;
}

/* deep iff x <= 3 * 2^(bitlen(x)-2) */
static inline int is_deep(u128 x) {
    int b = bitlen(x);
    return x <= (u128)3 * ((u128)1 << (b - 2));
}

struct classmin { int min_off; unsigned long long count; unsigned long long best_head; int best_epoch; };

int main(int argc, char **argv) {
    int nbits = argc > 1 ? atoi(argv[1]) : 18;
    int sign = argc > 2 ? atoi(argv[2]) : 1;
    int kmax = argc > 3 ? atoi(argv[3]) : 12;
    const int *gap = (sign == 1) ? GAP_PLUS : GAP_MINUS;

    /* classes: 0 = m == -1, 1 = m > 0, 2 = m <= -5 */
    struct classmin cm[2][3];
    for (int l = 0; l < 2; l++)
        for (int c = 0; c < 3; c++) { cm[l][c].min_off = 1 << 30; cm[l][c].count = 0; cm[l][c].best_head = 0; cm[l][c].best_epoch = -1; }
    unsigned long long inwin_l1 = 0, truncated = 0, overflow = 0, degenerate = 0, found = 0;
    long long min_jb_num = 1<<30, min_jb_b = 1, min_jb_j = 0; unsigned long long min_jb_head = 0;
    unsigned long long hmax = 1ULL << nbits;

    for (unsigned long long h = 2; h < hmax; h++) {
        if (h % 3 == 0) continue;
        int b = bitlen((u128)h);
        for (int ell = 1; ell <= 2; ell++) {
            u128 x = (u128)h, y = ((u128)h) << (2 * ell);
            int j = 0, S = 0, D = 0;
            for (;;) {
                if (x < 2 || y < 2) { degenerate++; break; }
                if (bitlen(y) > 118) { overflow++; break; }
                int dx = is_deep(x), dy = is_deep(y);
                if (dx != dy) {
                    int beta = bitlen(x);
                    int A = j + S;
                    int off = A - beta + 2;
                    if (off != j + D - b + 2) { fprintf(stderr, "LEDGER FAIL h=%llu\n", h); return 2; }
                    long long m = (long long)((__int128)x - (__int128)3 * ((u128)1 << (beta - 2)));
                    int c = (m == -1) ? 0 : (m > 0 ? 1 : 2);
                    found++;
                    struct classmin *s = &cm[ell - 1][c];
                    s->count++;
                    if (off < s->min_off) { s->min_off = off; s->best_head = h; s->best_epoch = j; }
                    if (ell == 1 && (long long)j * min_jb_b * 1000 < min_jb_num * (long long)b) {
                        min_jb_num = (long long)j * 1000; min_jb_b = b; min_jb_j = j; min_jb_head = h;
                    }
                    if (ell == 1 && off <= 2) {
                        inwin_l1++;
                        printf("IN-WINDOW l=1 EVENT head=%llu epoch=%d off=%d margin=%lld\n", h, j, off, m);
                    }
                    break;
                }
                D += dx;
                /* offset floor already >= kmax: no later first mismatch can beat it */
                if (j + D - b + 2 >= kmax) { truncated++; break; }
                int ax = gap[(int)(x % 9)], ay = gap[(int)(y % 9)];
                x = ((x << (ax + 1)) - (u128)(sign == 1 ? 1 : -1)) / 3;
                y = ((y << (ay + 1)) - (u128)(sign == 1 ? 1 : -1)) / 3;
                S += ax;
                j++;
            }
        }
    }
    const char *names[3] = {"m=-1", "m>0", "m<=-5"};
    printf("SCAN sign=%+d bits=%d kmax=%d heads<2^%d\n", sign, nbits, kmax, nbits);
    for (int l = 0; l < 2; l++)
        for (int c = 0; c < 3; c++)
            printf("  ell=%d %-6s count=%llu min_off=%s%d at head=%llu epoch=%d\n",
                   l + 1, names[c], cm[l][c].count,
                   cm[l][c].min_off >= (1 << 30) ? ">=kmax(" : "",
                   cm[l][c].min_off >= (1 << 30) ? kmax : cm[l][c].min_off,
                   cm[l][c].best_head, cm[l][c].best_epoch);
    printf("  min epoch/bitlen(head) over l=1 events with off<kmax: %.4f (head=%llu j=%lld b=%lld); 1/log2(3)=0.63093\n",
           (double)min_jb_j / (double)min_jb_b, min_jb_head, min_jb_j, min_jb_b);
    printf("  first_mismatches_with_off<kmax=%llu in_window_l1=%llu truncated=%llu degenerate=%llu overflow=%llu\n",
           found, inwin_l1, truncated, degenerate, overflow);
    return 0;
}
```
