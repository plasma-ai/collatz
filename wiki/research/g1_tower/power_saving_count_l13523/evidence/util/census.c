/*
 * Margin census for the count E_(A,L)(H).
 *
 * For an odd start y, let y_0 = y, y_1, ... be the odd terms of its orbit,
 * y_(i+1) = (3 y_i + 1) / 2^(e_i) with e_i the exponent of 2 in 3 y_i + 1,
 * and G_i the number of k < i with e_k > 1. With b the bit length of y, the
 * start is counted at (A, L) when some q with L b <= q <= L (b + 1) has its
 * first q odd terms consumed before any repeat of a state and
 * q - i > A (G_(q-1) - G_i) for every 0 <= i < q.
 *
 * No repeat: every orbit is followed to its first 1. An orbit that reaches 1
 * has no repeated state before it; the first 1 may be consumed; the state
 * repeats two steps later. So the odd terms available are y_0, ..., y_(F-1),
 * where y_(F-1) is the first 1, and q <= F.
 *
 * Slopes are the integers a = 20 A in {40, ..., 45}. The test at q is
 *   20 q - a G_(q-1) > max over i < q of (20 i - a G_i).
 *
 * Arithmetic is exact: 64-bit integers while 3x + 1 fits, 128-bit integers
 * otherwise, and the program stops if a value would pass 2^126.
 *
 * Usage: census <log2 bound> <part> <parts> <output file>
 *   processes the odd y < 2^(log2 bound) with ((y - 1) / 2) mod parts = part.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAB_BITS 26
#define MAX_TERMS 16384
#define NA 6
#define MAX_SHELL 64

typedef unsigned __int128 u128;

static const int SLOPE[NA] = {40, 41, 42, 43, 44, 45};
/* Compile with -DSMALL for the grid that starts at the horizon 2. With that
 * grid nearly every start takes the detailed pass, so the run is slower. */
#ifdef SMALL
#define NL 16
static const int HORIZON[NL] = {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 20, 24, 28, 32};
#else
#define NL 7
static const int HORIZON[NL] = {8, 12, 16, 20, 24, 28, 32};
#endif

static uint16_t *tab; /* tab[z >> 1]: odd terms from odd z to its first 1, both included */

static uint64_t cnt[MAX_SHELL][NA][NL];
static uint64_t least[MAX_SHELL][NA][NL];
static int bestq[MAX_SHELL][NA];
static uint64_t besty[MAX_SHELL][NA];
static int maxterms[MAX_SHELL];
static uint64_t maxtermsy[MAX_SHELL];
static uint64_t detailed;

static void stop(const char *why, uint64_t y) {
    fprintf(stderr, "census: %s at y = %llu\n", why, (unsigned long long)y);
    exit(2);
}

/* Number of odd terms of the orbit of odd y up to its first 1, both included. */
static int terms(uint64_t y) {
    uint64_t x = y;
    int c = 0;
    const uint64_t limit = (UINT64_MAX - 1) / 3;
    const uint64_t small = (uint64_t)1 << TAB_BITS;
    while (x >= small) {
        if (x > limit) {
            u128 z = x;
            const u128 top = (u128)1 << 126;
            while (z >= small) {
                if (z > top / 3) stop("a value passes 2^126", y);
                z = 3 * z + 1;
                while ((z & 1) == 0) z >>= 1;
                c++;
            }
            x = (uint64_t)z;
            break;
        }
        x = 3 * x + 1;
        x >>= __builtin_ctzll(x);
        c++;
    }
    return c + tab[x >> 1];
}

static void build_table(void) {
    const uint64_t n = (uint64_t)1 << (TAB_BITS - 1);
    tab = malloc(n * sizeof(uint16_t));
    if (!tab) stop("no memory for the table", 0);
    tab[0] = 1; /* z = 1 */
    for (uint64_t k = 1; k < n; k++) {
        uint64_t z = 2 * k + 1;
        u128 x = z;
        int c = 0;
        while (x >= z) {
            x = 3 * x + 1;
            while ((x & 1) == 0) x >>= 1;
            c++;
            if (c > 60000) stop("an orbit of the table is too long", z);
        }
        tab[k] = (uint16_t)(c + tab[(uint64_t)x >> 1]);
    }
}

static int exps[MAX_TERMS];
static unsigned char passes[MAX_TERMS + 1];

/* The detailed pass: exponents of the whole orbit, then the tests at every slope. */
static void detail(uint64_t y, int b) {
    u128 x = y;
    int f = 0;
    const u128 top = (u128)1 << 126;
    for (;;) {
        if (f >= MAX_TERMS) stop("too many odd terms", y);
        if (x > top / 3) stop("a value passes 2^126", y);
        u128 z = 3 * x + 1;
        int e = 0;
        while ((z & 1) == 0) {
            z >>= 1;
            e++;
        }
        exps[f++] = e;
        if (x == 1) break; /* the first 1 is the last term available */
        x = z;
    }
    detailed++;
    for (int ai = 0; ai < NA; ai++) {
        const long a = SLOPE[ai];
        long maxf = -(1L << 60);
        long g = 0;
        int largest = 0;
        for (int q = 1; q <= f; q++) {
            long fi = 20L * (q - 1) - a * g;
            if (fi > maxf) maxf = fi;
            passes[q] = 20L * q - a * g > maxf;
            if (passes[q]) largest = q;
            if (exps[q - 1] > 1) g++;
        }
        for (int li = 0; li < NL; li++) {
            const int low = HORIZON[li] * b;
            int high = HORIZON[li] * (b + 1);
            if (low > f) break; /* the horizons increase */
            if (high > f) high = f;
            int hit = 0;
            for (int q = low; q <= high; q++) {
                if (passes[q]) {
                    hit = 1;
                    break;
                }
            }
            if (hit) {
                if (cnt[b][ai][li] == 0) least[b][ai][li] = y;
                cnt[b][ai][li]++;
            }
        }
        if (largest > bestq[b][ai]) {
            bestq[b][ai] = largest;
            besty[b][ai] = y;
        }
    }
}

int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: census <log2 bound> <part> <parts> <output file>\n");
        return 1;
    }
    const int logb = atoi(argv[1]);
    const uint64_t part = strtoull(argv[2], NULL, 10);
    const uint64_t parts = strtoull(argv[3], NULL, 10);
    if (logb < 2 || logb > 62 || parts == 0 || part >= parts) {
        fprintf(stderr, "census: bad arguments\n");
        return 1;
    }
    build_table();
    const uint64_t count = (uint64_t)1 << (logb - 1); /* odd y < 2^logb */
    uint64_t done = 0;
    for (uint64_t k = part; k < count; k += parts) {
        const uint64_t y = 2 * k + 1;
        const int b = 64 - __builtin_clzll(y);
        const int f = terms(y);
        done++;
        if (f > maxterms[b]) {
            maxterms[b] = f;
            maxtermsy[b] = y;
        }
        int need = f >= HORIZON[0] * b;
        if (!need) {
            for (int ai = 0; ai < NA; ai++) {
                if (f > bestq[b][ai]) {
                    need = 1;
                    break;
                }
            }
        }
        if (need) detail(y, b);
    }
    FILE *out = fopen(argv[4], "w");
    if (!out) stop("cannot write the output file", 0);
    fprintf(out, "processed %llu detailed %llu logb %d part %llu parts %llu\n",
            (unsigned long long)done, (unsigned long long)detailed, logb,
            (unsigned long long)part, (unsigned long long)parts);
    for (int b = 1; b <= logb; b++) {
        fprintf(out, "terms %d %d %llu\n", b, maxterms[b], (unsigned long long)maxtermsy[b]);
        for (int ai = 0; ai < NA; ai++) {
            fprintf(out, "best %d %d %d %llu\n", b, SLOPE[ai], bestq[b][ai],
                    (unsigned long long)besty[b][ai]);
            for (int li = 0; li < NL; li++) {
                if (cnt[b][ai][li]) {
                    fprintf(out, "count %d %d %d %llu %llu\n", b, SLOPE[ai], HORIZON[li],
                            (unsigned long long)cnt[b][ai][li],
                            (unsigned long long)least[b][ai][li]);
                }
            }
        }
    }
    fclose(out);
    return 0;
}
