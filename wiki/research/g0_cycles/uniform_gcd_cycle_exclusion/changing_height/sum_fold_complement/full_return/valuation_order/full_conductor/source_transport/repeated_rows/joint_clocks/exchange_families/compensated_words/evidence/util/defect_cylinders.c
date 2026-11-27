/* Complete bounded-defect decision for the signed normal recurrence
   2^a z' = 3z - d from odd seeds 0 < 3v < d.

   Every seed is assigned to exactly one 2-adic cylinder of its own exact
   valuation prefix.  Cylinders whose prefix already has more than nmax
   letters >= 2 (all <= H) are pruned; every other seed is simulated exactly
   (signed 128-bit, overflow guarded) until its (nmax+1)-st nonunit letter.
   Any letter a > H met with at most nmax earlier nonunit letters is printed:
     T  a >= 2H+2,  E  H < a < 2H+2 and 3s >= d,  R  H < a < 2H+2 and 3s < d.
   The seed count is checked: pruned + simulated = all odd seeds.          */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned long long u64;
typedef __int128 i128;
typedef unsigned __int128 u128;

static u64 d, vmax, thr;
static int H, nmax;
static u64 nodes, simulated, pruned, ovf, nE, nR, nT;
static const u64 INV3 = 0xAAAAAAAAAAAAAAABULL;

static void p128(u128 x, char *buf) {
    char tmp[64]; int n = 0;
    if (!x) { strcpy(buf, "0"); return; }
    while (x) { tmp[n++] = '0' + (int)(x % 10); x /= 10; }
    for (int i = 0; i < n; i++) buf[i] = tmp[n-1-i];
    buf[n] = 0;
}

static int ctz128(u128 x) {
    u64 lo = (u64)x;
    if (lo) return __builtin_ctzll(lo);
    return 64 + __builtin_ctzll((u64)(x >> 64));
}

static u64 count_class(u64 base, int K) {
    if (base > vmax) return 0;
    return ((vmax - base) >> K) + 1;
}

static void simulate(u64 v) {
    i128 z = (i128)v;
    int cnt = 0, len = 0;
    static int word[4096];
    const i128 LIM = ((i128)1) << 122;
    simulated++;
    for (int step = 0; step < 4000; step++) {
        i128 x = 3*z - (i128)d;
        u128 ax = x < 0 ? (u128)(-x) : (u128)x;
        int a = ctz128(ax);
        i128 zn = x < 0 ? -(i128)(ax >> a) : (i128)(ax >> a);
        word[len++] = a;
        if (a > H) {
            u128 s = zn < 0 ? (u128)(-zn) : (u128)zn;
            char t = a >= 2*H+2 ? 'T' : ((u128)3*s >= (u128)d ? 'E' : 'R');
            if (t == 'T') nT++; else if (t == 'E') nE++; else nR++;
            char sb[64]; p128(s, sb);
            printf("%c %llu %d %d %s", t, v, a, cnt, sb);
            /* run-length word: ones runs as 1^k */
            printf(" [");
            for (int i = 0; i < len; i++) printf("%s%d", i ? "," : "", word[i]);
            printf("]\n");
        }
        if (a >= 2) { cnt++; if (cnt > nmax) return; }
        z = zn;
        if (z > LIM || z < -LIM) { ovf++; printf("OVF %llu\n", v); return; }
    }
    ovf++; printf("CAP %llu\n", v);
}

static void dfs(int P, u64 R, u64 ip, int cnt) {
    nodes++;
    u64 R1 = 3*R + (1ULL << P);
    u64 ip1 = ip * INV3;
    u64 vs = d * R1 * ip1;              /* v* modulo 2^64 */
    int a0 = 1;
    while (P + a0 + 1 < 63 && (1ULL << (P + a0 + 1)) <= thr) a0++;
    for (int a = 1; a < a0; a++) {
        int K = P + a + 1;
        u64 mask = (1ULL << (P + a)) - 1;
        u64 bit = (~(vs >> (P + a))) & 1ULL;
        u64 base = (vs & mask) | (bit << (P + a));
        u64 c = count_class(base, K);
        if (!c) continue;
        if (a > H) { fprintf(stderr, "high letter in recursion\n"); exit(2); }
        if (a >= 2 && cnt >= nmax) { pruned += c; continue; }
        dfs(P + a, R1, ip1, cnt + (a >= 2));
    }
    int K = P + a0;
    u64 base = vs & ((1ULL << K) - 1);
    for (u64 v = base; v <= vmax; v += (1ULL << K)) {
        if (!(v & 1)) { fprintf(stderr, "even seed\n"); exit(3); }
        simulate(v);
        if (v + (1ULL << K) < v) break;
    }
}

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "usage: H d nmax T0\n"); return 1; }
    H = atoi(argv[1]); d = strtoull(argv[2], 0, 10); nmax = atoi(argv[3]);
    u64 T0 = strtoull(argv[4], 0, 10);
    if (!(d & 1) || d % 3 == 0 || d < 5 || d >= (1ULL << 60)
        || H < 1 || H > 60 || nmax < 0 || nmax > 50 || T0 == 0) {
        fprintf(stderr, "unsupported input range\n"); return 1;
    }
    vmax = (d - 1) / 3;
    thr = vmax / T0;
    /* root: z_0 = v (P=0, R=0, ip=1); class v odd */
    dfs(0, 0, 1, 0);
    u64 total = (vmax + 1) / 2;
    printf("SUMMARY H=%d d=%llu nmax=%d nodes=%llu simulated=%llu pruned=%llu total=%llu partition=%s E=%llu R=%llu T=%llu ovf=%llu\n",
           H, d, nmax, nodes, simulated, pruned, total,
           (simulated + pruned == total) ? "ok" : "FAIL", nE, nR, nT, ovf);
    return (simulated + pruned == total && ovf == 0) ? 0 : 4;
}
