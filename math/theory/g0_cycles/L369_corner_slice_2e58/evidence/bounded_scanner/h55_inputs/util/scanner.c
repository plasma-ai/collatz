/* Exact h55 band scanner with GMP integer orbits.
 * Adapted from bounded_scanner/util/scanner.c at the baseline of 2026-09-12.
 * The unchanged old scanner remains a reference fixture, not a dependency.
 * Invocation: scanner 55 CAP INPUT CERTIFICATES ACCOUNTING RECORD_LIMIT
 * RECORD_LIMIT=0 requests the whole census; a nonzero limit is a pilot.
 * Exit 0: complete D/B census; 3: complete census with S; 4: incomplete pilot;
 * 2: invalid input or I/O error. Only the separate checker accepts the pair.
 */
#include <stdio.h>
#include <gmp.h>
#include <ctype.h>
#include <errno.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>

_Static_assert(sizeof(unsigned long) >= 8, "scanner requires 64-bit unsigned long");

static void fail(const char *message) {
    fprintf(stderr, "scanner: %s\n", message);
    exit(2);
}

static unsigned long argument(const char *s) {
    if (!*s) fail("empty integer argument");
    for (const char *p = s; *p; ++p)
        if (!isdigit((unsigned char)*p)) fail("nondecimal integer argument");
    errno = 0;
    char *end;
    unsigned long value = strtoul(s, &end, 10);
    if (errno || *end) fail("integer argument overflow");
    return value;
}

static void read_integer(FILE *in, mpz_t value) {
    char line[1024];
    if (!fgets(line, sizeof line, in)) fail("missing input integer");
    size_t n = strlen(line);
    if (n < 2 || line[n - 1] != '\n') fail("overlong or incomplete input integer");
    line[--n] = 0;
    if (n > 1 && line[0] == '0') fail("noncanonical input integer");
    for (size_t j = 0; j < n; ++j)
        if (!isdigit((unsigned char)line[j])) fail("invalid input integer");
    if (mpz_set_str(value, line, 10)) fail("cannot parse input integer");
}

static unsigned long small(const mpz_t value) {
    if (mpz_sgn(value) < 0 || !mpz_fits_ulong_p(value)) fail("accounting overflow");
    return mpz_get_ui(value);
}

typedef struct {
    mpz_t y, p, pow3, two_c, two_n, temp, lhs, rhs_base, rhs, guard;
} Walk;

static void walk_init(Walk *w) {
    mpz_inits(w->y, w->p, w->pow3, w->two_c, w->two_n, w->temp,
              w->lhs, w->rhs_base, w->rhs, w->guard, NULL);
    mpz_set_ui(w->guard, 1);
    mpz_mul_2exp(w->guard, w->guard, 100);
    mpz_sub_ui(w->guard, w->guard, 1);
}

static void walk_clear(Walk *w) {
    mpz_clears(w->y, w->p, w->pow3, w->two_c, w->two_n, w->temp,
              w->lhs, w->rhs_base, w->rhs, w->guard, NULL);
}

static char kill(Walk *w, const mpz_t x, const mpz_t t220,
                 unsigned long cap, unsigned long *depth) {
    mpz_set(w->y, x);
    mpz_set_ui(w->p, 0);
    mpz_set_ui(w->pow3, 3);
    mpz_mul_2exp(w->rhs_base, x, 220);
    mpz_sub(w->rhs_base, w->rhs_base, t220);
    if (mpz_sgn(w->rhs_base) <= 0) fail("candidate not above certified floor");
    mpz_mul_2exp(w->rhs_base, w->rhs_base, 100);
    unsigned long c = 0;
    for (unsigned long n = 1; n <= cap; ++n) {
        mpz_mul_ui(w->y, w->y, 3);
        mpz_add_ui(w->y, w->y, 1);
        mp_bitcnt_t a = mpz_scan1(w->y, 0);
        if (!a || a > ULONG_MAX - c) fail("invalid orbit valuation");
        mpz_fdiv_q_2exp(w->y, w->y, a);
        c += a;
        mpz_set_ui(w->two_c, 1);
        mpz_mul_2exp(w->two_c, w->two_c, c);
        mpz_set_ui(w->two_n, 1);
        mpz_mul_2exp(w->two_n, w->two_n, n);
        mpz_mul_ui(w->p, w->p, 3);
        mpz_add(w->p, w->p, w->two_c);
        mpz_sub(w->p, w->p, w->two_n);
        mpz_mul_ui(w->pow3, w->pow3, 3);
        *depth = n;
        if (mpz_cmp(w->y, x) < 0) return 'D';
        mpz_set_ui(w->temp, 1);
        mpz_mul_2exp(w->temp, w->temp, c - n);
        mpz_sub_ui(w->temp, w->temp, 1);
        mpz_mul(w->temp, w->temp, w->guard);
        mpz_mul_2exp(w->temp, w->temp, n + 1);
        mpz_mul_2exp(w->lhs, w->p, 100);
        mpz_add(w->lhs, w->lhs, w->temp);
        mpz_mul(w->lhs, w->lhs, t220);
        mpz_mul(w->rhs, w->pow3, w->rhs_base);
        if (mpz_cmp(w->lhs, w->rhs) > 0) return 'B';
    }
    return 'S';
}

int main(int argc, char **argv) {
    if (argc != 7) fail("usage: scanner 55 CAP INPUT CERTIFICATES ACCOUNTING RECORD_LIMIT");
    unsigned long h = argument(argv[1]), cap = argument(argv[2]);
    if (h != 55) fail("only height 55 is supported");
    unsigned long record_limit = argument(argv[6]);
    if (record_limit > 6000000UL) fail("pilot exceeds candidate resource limit");
    if (!cap || cap > 3000) fail("cap must be from 1 through 3000");
    if (!strcmp(argv[3], argv[4]) || !strcmp(argv[3], argv[5]) ||
        !strcmp(argv[4], argv[5])) fail("input and output paths must differ");
    FILE *in = fopen(argv[3], "r");
    if (!in) fail("cannot open inputs");
    char magic[32];
    if (!fgets(magic, sizeof magic, in) || strcmp(magic, "H55_SCAN_INPUT_1\n"))
        fail("wrong input protocol");
    mpz_t k, a, floor, tlo, thi, t220, top, lo, hi, x, modulus, tmp, tmp2, previous;
    mpz_inits(k, a, floor, tlo, thi, t220, top, lo, hi, x, modulus, tmp, tmp2,
              previous, NULL);
    read_integer(in, k); read_integer(in, a); read_integer(in, floor);
    read_integer(in, tlo); read_integer(in, thi); read_integer(in, t220);
    read_integer(in, tmp);
    unsigned long expected_count = small(tmp);
    if (!expected_count || expected_count > 6000000UL) fail("candidate resource limit exceeded");
    mpz_t edges[201];
    for (unsigned r = 1; r <= 200; ++r) {
        mpz_init(edges[r]); read_integer(in, edges[r]);
    }
    if (fgetc(in) != EOF || ferror(in)) fail("trailing input or read failure");
    fclose(in);
    mpz_set_str(tmp, "205632218873398596256", 10);
    if (mpz_cmp(k, tmp)) fail("unsupported K");
    mpz_set_str(tmp, "325919355854421968365", 10);
    if (mpz_cmp(a, tmp)) fail("unsupported A");
    mpz_sub_ui(tmp, k, 172);
    if (mpz_cmp_ui(tmp, cap) < 0) fail("cap exceeds BUDGET validity range");
    if (mpz_sgn(tlo) <= 0 || mpz_cmp(tlo, thi) > 0) fail("invalid sandwich");
    mpz_fdiv_q_2exp(tmp, tlo, 400); mpz_fdiv_q_2exp(tmp2, thi, 400);
    if (mpz_cmp(tmp, floor) || mpz_cmp(tmp2, floor)) fail("inconsistent floor");
    mpz_fdiv_q_2exp(tmp, tlo, 180); mpz_fdiv_q_2exp(tmp2, thi, 180);
    if (mpz_cmp(tmp, t220) || mpz_cmp(tmp2, t220)) fail("inconsistent T220");
    unsigned long height = 1UL << h;
    mpz_add_ui(top, floor, height);
    if (mpz_cmp(edges[200], floor) || mpz_cmp(edges[1], top) < 0)
        fail("edges do not cover the slice");
    for (unsigned r = 1; r < 200; ++r)
        if (mpz_cmp(edges[r], edges[r + 1]) < 0) fail("edges not monotone");
    /* Reject malformed edges with a huge census BEFORE walking any orbit. */
    unsigned long preflight_count = 0;
    for (unsigned r = 1; r < 200; ++r) {
        mpz_set(lo, mpz_cmp(edges[r + 1], floor) > 0 ? edges[r + 1] : floor);
        mpz_set(hi, mpz_cmp(edges[r], top) < 0 ? edges[r] : top);
        if (mpz_cmp(hi, lo) <= 0) continue;
        mpz_add_ui(tmp, hi, 1); mpz_fdiv_q_2exp(tmp, tmp, r + 1);
        mpz_add_ui(tmp2, lo, 1); mpz_fdiv_q_2exp(tmp2, tmp2, r + 1);
        mpz_sub(tmp, tmp, tmp2);
        unsigned long count = small(tmp);
        if (count > 6000000UL || preflight_count > 6000000UL - count)
            fail("preflight census exceeds h55 resource limit");
        preflight_count += count;
    }
    if (preflight_count != expected_count)
        fail("preflight census differs from the requested complete case");
    FILE *cert = fopen(argv[4], "w"), *account = fopen(argv[5], "w");
    if (!cert || !account) fail("cannot open outputs");
    setvbuf(cert, NULL, _IOFBF, 1 << 20);
    gmp_fprintf(cert, "L369_CERT_V2\t%lu\t%lu\t%Zd\t%Zd\n", h, cap, floor, t220);
    fprintf(account, "{\"height_log2\":%lu,\"cap\":%lu,\"bands\":[", h, cap);
    unsigned long total = 0, odd_total = 0, dips = 0, budgets = 0, survivors = 0;
    unsigned long max_depth = 0, total_steps = 0;
    int first_band = 1;
    mpz_set(previous, floor);
    Walk w; walk_init(&w);
    for (int r = 199; r >= 1; --r) {
        mpz_set(lo, mpz_cmp(edges[r + 1], floor) > 0 ? edges[r + 1] : floor);
        mpz_set(hi, mpz_cmp(edges[r], top) < 0 ? edges[r] : top);
        if (mpz_cmp(hi, lo) <= 0) continue;
        if (mpz_cmp(lo, previous)) fail("gap or overlap between band intervals");
        mpz_set(previous, hi);
        mpz_add_ui(tmp, hi, 1); mpz_fdiv_q_2exp(tmp, tmp, 1);
        mpz_add_ui(tmp2, lo, 1); mpz_fdiv_q_2exp(tmp2, tmp2, 1);
        mpz_sub(tmp, tmp, tmp2);
        unsigned long odds = small(tmp);
        mpz_add_ui(tmp, hi, 1); mpz_fdiv_q_2exp(tmp, tmp, r + 1);
        mpz_add_ui(tmp2, lo, 1); mpz_fdiv_q_2exp(tmp2, tmp2, r + 1);
        mpz_sub(tmp, tmp, tmp2);
        unsigned long expected = small(tmp), observed = 0;
        mpz_sub(tmp, lo, floor); unsigned long lo_offset = small(tmp);
        mpz_sub(tmp, hi, floor); unsigned long hi_offset = small(tmp);
        fprintf(account, "%s{\"r\":%d,\"lo_exclusive\":\"%lu\","
                "\"hi_inclusive\":\"%lu\",\"odd_count\":\"%lu\","
                "\"candidate_count\":%lu}", first_band ? "" : ",", r,
                lo_offset, hi_offset, odds, expected);
        first_band = 0;
        odd_total += odds;
        mpz_set_ui(modulus, 1); mpz_mul_2exp(modulus, modulus, r + 1);
        mpz_add_ui(x, lo, 1); mpz_fdiv_q_2exp(x, x, r + 1);
        mpz_add_ui(x, x, 1); mpz_mul_2exp(x, x, r + 1); mpz_sub_ui(x, x, 1);
        while (mpz_cmp(x, hi) <= 0) {
            if (record_limit && total == record_limit && total < expected_count) {
                if (fclose(cert) || fclose(account)) fail("pilot output write failed");
                fprintf(stderr, "INCOMPLETE pilot: processed=%lu expected=%lu unprocessed=%lu steps=%lu\n",
                        total, expected_count, expected_count - total, total_steps);
                return 4;
            }
            unsigned long depth = 0;
            char kind = kill(&w, x, t220, cap, &depth);
            total_steps += depth;
            mpz_sub(tmp, x, floor);
            fprintf(cert, "%lu\t%c\t%lu\n", small(tmp), kind, depth);
            ++observed; ++total;
            if (total % 65536UL == 0) {
                if (fflush(cert)) fail("checkpoint flush failed");
                fprintf(stderr, "progress processed=%lu expected=%lu unprocessed=%lu\n",
                        total, expected_count, expected_count - total);
            }
            if (kind == 'D') ++dips;
            else if (kind == 'B') ++budgets;
            else ++survivors;
            if (kind != 'S' && depth > max_depth) max_depth = depth;
            mpz_add(x, x, modulus);
        }
        if (observed != expected) fail("band census differs from enumeration");
    }
    if (mpz_cmp(previous, top) || odd_total != height / 2 ||
        total != expected_count) fail("whole-slice accounting failed");
    fprintf(account, "],\"candidate_count\":%lu,\"odd_count\":\"%lu\","
            "\"excluded_count\":\"%lu\",\"DIP\":%lu,\"BUDGET\":%lu,"
            "\"survivors\":%lu,\"max_depth\":%lu}\n", total, odd_total,
            odd_total - total, dips, budgets, survivors, max_depth);
    int bad_io = ferror(cert) || ferror(account);
    if (fclose(cert)) bad_io = 1;
    if (fclose(account)) bad_io = 1;
    if (bad_io) fail("output write failed");
    walk_clear(&w);
    for (unsigned r = 1; r <= 200; ++r) mpz_clear(edges[r]);
    mpz_clears(k, a, floor, tlo, thi, t220, top, lo, hi, x, modulus, tmp, tmp2,
               previous, NULL);
    fprintf(stderr, "complete records=%lu DIP=%lu BUDGET=%lu survivors=%lu max_depth=%lu odd_steps=%lu\n",
            total, dips, budgets, survivors, max_depth, total_steps);
    return survivors ? 3 : 0;
}
