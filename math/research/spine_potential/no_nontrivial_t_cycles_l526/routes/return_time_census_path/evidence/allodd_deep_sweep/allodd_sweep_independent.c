/* Independent re-implementation of the deep all-odd sweep (the reduction and
 * the exhaustion are stated in `_index.md` beside this file; the
 * return_time_census_path route page consumes them).
 *
 * Claim being re-verified: every window integer n in [t_0+1, X*] with
 * v_2(n+1) = v, for v = 44..74, has a T-orbit iterate below n (hence is
 * not the minimum of any T-cycle).  The first implementation, `main.py`
 * beside this file, is Python,
 * v descending, u ascending, all-odd jump identity + raw T-iteration.
 * This one shares none of that: C, v ascending, u descending, the
 * odd-Syracuse accelerated map only (x -> (3x+1)/2^{v_2(3x+1)}), no jump
 * identity, odd-step bookkeeping.  Predicate equivalence: the T-orbit of
 * odd n dips below n iff its odd-Syracuse orbit does (any even T-value
 * below n halves to an odd value below it; odd values coincide).
 *
 * Soundness guard: values are __uint128_t; before each 3x+1 the value is
 * checked against (2^128-2)/3 and the integer is PUNTED (not counted as
 * killed) if the step could overflow.  Punts are printed and must be
 * handled out-of-band; expected count is 0.
 *
 * Usage: allodd_sweep_independent V_MIN V_MAX SHARD NSHARDS [STEP_CAP]
 *   shards partition each stratum by u-index (u descending), so shard
 *   outputs are disjoint and their per-stratum sums must equal the exact
 *   class-size formula (checked by the collator).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef __uint128_t u128;

/* window constants, L619 statement block (decimal, parsed below):
 *   t_0 = 11235001691093021257301,  X* = 17233559145553948757361      */
static const char *T0_DEC = "11235001691093021257301";
static const char *XS_DEC = "17233559145553948757361";

static u128 parse_u128(const char *s) {
    u128 v = 0;
    for (; *s; s++) v = v * 10 + (u128)(*s - '0');
    return v;
}

static void print_u128(u128 v, char *buf) {
    char tmp[48]; int i = 0;
    if (v == 0) { buf[0] = '0'; buf[1] = 0; return; }
    while (v > 0) { tmp[i++] = '0' + (int)(v % 10); v /= 10; }
    int j = 0;
    while (i > 0) buf[j++] = tmp[--i];
    buf[j] = 0;
}

static inline int ctz128(u128 x) {
    uint64_t lo = (uint64_t)x;
    if (lo) return __builtin_ctzll(lo);
    return 64 + __builtin_ctzll((uint64_t)(x >> 64));
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "args: vmin vmax shard nshards [cap]\n"); return 2; }
    int vmin = atoi(argv[1]), vmax = atoi(argv[2]);
    long shard = atol(argv[3]), nshards = atol(argv[4]);
    long cap = argc > 5 ? atol(argv[5]) : 4000;   /* odd-step cap */

    const u128 T0 = parse_u128(T0_DEC);
    const u128 XS = parse_u128(XS_DEC);
    const u128 MAXSAFE = ((~(u128)0) - 1) / 3;    /* 3x+1 overflow guard */

    /* self-test: the map on known values -- odd-Syracuse of 7:
     * 7 -> 11 -> 17 -> 13 -> 5 (drops below 7 after 4 odd steps) */
    {
        u128 x = 7; int steps = 0;
        while (x >= 7) { x = 3 * x + 1; x >>= ctz128(x); steps++; }
        if (!(steps == 4 && x == 5)) { fprintf(stderr, "SELFTEST FAIL map\n"); return 3; }
    }

    char nb[48];
    for (int v = vmin; v <= vmax; v++) {
        u128 pv = (u128)1 << v;
        /* odd u with u*2^v in [t_0+2, X*+1]  <=>  n in [t_0+1, X*] */
        u128 lo_u = (T0 + 2 + pv - 1) / pv;       /* ceil */
        u128 hi_u = (XS + 1) / pv;
        if (hi_u > 0 && !(hi_u & 1)) hi_u--;       /* largest odd u */
        if (hi_u == 0 || lo_u > hi_u) {
            if (shard == 0)
                printf("v=%d shard=%ld tested=0 killed=0 maxsteps=0 punts=0\n", v, shard);
            fflush(stdout);
            continue;
        }
        unsigned long long tested = 0, killed = 0, punts = 0;
        long maxsteps = 0;
        /* u descending from hi_u, u-index k = (hi_u - u)/2; shard by k mod nshards */
        u128 start_u = hi_u - (u128)(2 * shard);
        u128 stride = (u128)(2 * nshards);
        for (u128 u = start_u; u >= lo_u && u <= hi_u; ) {
            u128 n = u * pv - 1;
            tested++;
            u128 x = n;
            long steps = 0;
            int fate = 0; /* 0 live, 1 killed, 2 punt, 3 capped */
            while (steps < cap) {
                if (x > MAXSAFE) { fate = 2; break; }
                x = 3 * x + 1;
                x >>= ctz128(x);
                steps++;
                if (x < n) { fate = 1; break; }
            }
            if (fate == 0) fate = 3;
            if (fate == 1) {
                killed++;
                if (steps > maxsteps) maxsteps = steps;
            } else if (fate == 2) {
                punts++;
                print_u128(n, nb);
                printf("PUNT v=%d n=%s\n", v, nb);
            } else {
                print_u128(n, nb);
                printf("SURVIVOR v=%d n=%s (no descent within %ld odd steps)\n", v, nb, cap);
            }
            if (u < lo_u + stride) break;          /* next -= stride would underflow */
            u -= stride;
        }
        printf("v=%d shard=%ld tested=%llu killed=%llu maxsteps=%ld punts=%llu\n",
               v, shard, tested, killed, maxsteps, punts);
        fflush(stdout);
    }
    return 0;
}
