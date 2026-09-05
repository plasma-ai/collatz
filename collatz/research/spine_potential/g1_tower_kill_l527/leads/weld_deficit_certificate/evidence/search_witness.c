/*
 * Exact bounded search for two post-tape compliant pd anchors.
 *
 * Usage:
 *   search_witness START END V OUTPUT_JSON [MAX_HITS]
 *
 * Searches odd seeds n in [START,END), using unsigned 128-bit arithmetic.
 * Each orbit is advanced anchor-to-anchor but pd flags and clearances are
 * computed from the exact L577 suffix-score definitions.  Orbits exceeding
 * the fixed anchor/clock bounds or 128-bit arithmetic are counted and never
 * reported as witnesses.  The output destination is mandatory so parallel
 * shards never write into each other's artifacts.
 */

#include <errno.h>
#include <inttypes.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_ANCHORS 4096
#define MAX_CLOCK 1000000
#define DEFAULT_MAX_HITS 128

typedef unsigned __int128 u128;

typedef struct {
    int clock;
    int depth;
    int score;
    int clearance;
    int pd;
} Anchor;

typedef struct {
    uint64_t seed;
    int bits;
    int compliant_prefix;
    int post_count;
    int first_post_clock;
    int second_post_clock;
    int first_post_depth;
    int second_post_depth;
    int first_post_q;
    int second_post_q;
    int anchors;
    int terminal_clock;
} Hit;

static int bit_length_u64(uint64_t x) {
    return x ? 64 - __builtin_clzll(x) : 0;
}

static int v2_u128(u128 x) {
    uint64_t lo = (uint64_t)x;
    if (lo != 0) return __builtin_ctzll(lo);
    uint64_t hi = (uint64_t)(x >> 64);
    if (hi == 0) return 128;
    return 64 + __builtin_ctzll(hi);
}

/*
 * Return 1 on a completely checked orbit, 0 on a bounded-search skip.
 * If checked, fill hit->post_count (possibly below 2).
 */
static int analyze(uint64_t seed, int V, Hit *hit, int *overflow_kind) {
    Anchor rows[MAX_ANCHORS];
    int count = 0;
    int clock = 0;
    u128 x = (u128)seed;
    const u128 umax = ~(u128)0;

    if ((x & 1) == 0) {
        int z = v2_u128(x);
        x >>= z;
        clock += z;
    }

    while (1) {
        if (count >= MAX_ANCHORS || clock > MAX_CLOCK) {
            *overflow_kind = 1;
            return 0;
        }
        if ((x & 1) == 0) {
            *overflow_kind = 2;
            return 0;
        }
        if (x == umax) {
            *overflow_kind = 3;
            return 0;
        }
        int d = v2_u128(x + 1);
        rows[count].clock = clock;
        rows[count].depth = d;
        rows[count].score = 3 * d - 2 * clock;
        rows[count].clearance = 0;
        rows[count].pd = 0;
        count++;

        if (x == 1) break;

        for (int j = 0; j < d; j++) {
            if (x > (umax - 1) / 3) {
                *overflow_kind = 3;
                return 0;
            }
            x = (3 * x + 1) >> 1;
        }
        if ((x & 1) != 0 || x == 0) {
            *overflow_kind = 2;
            return 0;
        }
        int g = v2_u128(x);
        x >>= g;
        clock += d + g;
    }

    int suffix = INT_MIN;
    for (int i = count - 1; i >= 0; i--) {
        rows[i].pd = (suffix == INT_MIN || rows[i].score >= suffix);
        if (suffix == INT_MIN) {
            rows[i].clearance = 0;
        } else {
            long long q = (long long)suffix
                        + 2LL * (rows[i].clock + rows[i].depth);
            rows[i].clearance = q > 0 ? (int)q : 0;
        }
        if (rows[i].score > suffix) suffix = rows[i].score;
    }

    memset(hit, 0, sizeof(*hit));
    hit->seed = seed;
    hit->bits = bit_length_u64(seed);
    hit->first_post_clock = -1;
    hit->second_post_clock = -1;
    hit->anchors = count;
    hit->terminal_clock = clock;

    for (int i = 0; i < count; i++) {
        if (!rows[i].pd) continue;
        if (rows[i].clearance <= V) break;
        hit->compliant_prefix++;
        if (rows[i].clock >= hit->bits) {
            hit->post_count++;
            if (hit->post_count == 1) {
                hit->first_post_clock = rows[i].clock;
                hit->first_post_depth = rows[i].depth;
                hit->first_post_q = rows[i].clearance;
            } else if (hit->post_count == 2) {
                hit->second_post_clock = rows[i].clock;
                hit->second_post_depth = rows[i].depth;
                hit->second_post_q = rows[i].clearance;
            }
        }
    }
    return 1;
}

static uint64_t parse_u64(const char *s, const char *name) {
    char *end = NULL;
    errno = 0;
    unsigned long long v = strtoull(s, &end, 10);
    if (errno || !end || *end) {
        fprintf(stderr, "invalid %s: %s\n", name, s);
        exit(2);
    }
    return (uint64_t)v;
}

static int parse_int(const char *s, const char *name) {
    char *end = NULL;
    errno = 0;
    long v = strtol(s, &end, 10);
    if (errno || !end || *end || v < 0 || v > INT_MAX) {
        fprintf(stderr, "invalid %s: %s\n", name, s);
        exit(2);
    }
    return (int)v;
}

int main(int argc, char **argv) {
    if (argc < 5 || argc > 6) {
        fprintf(stderr, "usage: %s START END V OUTPUT_JSON [MAX_HITS]\n", argv[0]);
        return 2;
    }
    uint64_t start = parse_u64(argv[1], "START");
    uint64_t end = parse_u64(argv[2], "END");
    int V = parse_int(argv[3], "V");
    const char *out_path = argv[4];
    int max_hits = argc == 6 ? parse_int(argv[5], "MAX_HITS") : DEFAULT_MAX_HITS;
    if (start >= end || V < 1 || max_hits < 1) {
        fprintf(stderr, "require START<END, V>=1, MAX_HITS>=1\n");
        return 2;
    }

    Hit *hits = calloc((size_t)max_hits, sizeof(Hit));
    if (!hits) {
        perror("calloc");
        return 2;
    }
    uint64_t checked = 0, skipped_bound = 0, skipped_invariant = 0;
    uint64_t skipped_overflow = 0;
    int nhit = 0;
    uint64_t n = start | 1ULL;
    for (; n < end; n += 2) {
        Hit h;
        int kind = 0;
        if (!analyze(n, V, &h, &kind)) {
            if (kind == 1) skipped_bound++;
            else if (kind == 2) skipped_invariant++;
            else skipped_overflow++;
            continue;
        }
        checked++;
        if (h.post_count >= 2 && nhit < max_hits) {
            hits[nhit++] = h;
        }
        if (n > UINT64_MAX - 2) break;
    }

    FILE *f = fopen(out_path, "w");
    if (!f) {
        fprintf(stderr, "cannot open %s: %s\n", out_path, strerror(errno));
        free(hits);
        return 2;
    }
    fprintf(f,
        "{\n"
        "  \"start\": %" PRIu64 ",\n"
        "  \"end\": %" PRIu64 ",\n"
        "  \"threshold\": %d,\n"
        "  \"odd_checked\": %" PRIu64 ",\n"
        "  \"skipped_bound\": %" PRIu64 ",\n"
        "  \"skipped_invariant\": %" PRIu64 ",\n"
        "  \"skipped_u128_overflow\": %" PRIu64 ",\n"
        "  \"hits\": [\n",
        start, end, V, checked, skipped_bound, skipped_invariant,
        skipped_overflow);
    for (int i = 0; i < nhit; i++) {
        Hit *h = &hits[i];
        fprintf(f,
            "    {\"seed\": %" PRIu64
            ", \"bitlength\": %d"
            ", \"compliant_prefix\": %d"
            ", \"post_tape_compliant\": %d"
            ", \"first\": {\"clock\": %d, \"depth\": %d, \"Q\": %d}"
            ", \"second\": {\"clock\": %d, \"depth\": %d, \"Q\": %d}"
            ", \"anchor_count\": %d"
            ", \"terminal_clock\": %d}%s\n",
            h->seed, h->bits, h->compliant_prefix, h->post_count,
            h->first_post_clock, h->first_post_depth, h->first_post_q,
            h->second_post_clock, h->second_post_depth, h->second_post_q,
            h->anchors, h->terminal_clock, i + 1 == nhit ? "" : ",");
    }
    fprintf(f, "  ]\n}\n");
    if (fclose(f) != 0) {
        perror("fclose");
        free(hits);
        return 2;
    }

    printf("range=[%" PRIu64 ",%" PRIu64 ") V=%d checked=%" PRIu64
           " skipped(bound=%" PRIu64 ",invariant=%" PRIu64
           ",overflow=%" PRIu64 ") hits=%d output=%s\n",
           start, end, V, checked, skipped_bound, skipped_invariant,
           skipped_overflow, nhit, out_path);
    for (int i = 0; i < nhit; i++) {
        printf("HIT seed=%" PRIu64 " bits=%d post=%d "
               "first=(%d,%d,%d) second=(%d,%d,%d)\n",
               hits[i].seed, hits[i].bits, hits[i].post_count,
               hits[i].first_post_clock, hits[i].first_post_depth,
               hits[i].first_post_q, hits[i].second_post_clock,
               hits[i].second_post_depth, hits[i].second_post_q);
    }
    free(hits);
    return 0;
}
