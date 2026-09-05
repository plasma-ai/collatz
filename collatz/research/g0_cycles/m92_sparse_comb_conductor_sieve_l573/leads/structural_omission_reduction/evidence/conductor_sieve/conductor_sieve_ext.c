/* Conductor sieve extension: find primes q with 2^A == 3^K (mod q), i.e. q | Delta.
 *
 * Reopening condition 2 of the walled fixed_conductor_class_demands lead: "every
 * further prime factor of Delta multiplies d".  The lead records the limit 2e8
 * and states explicitly that the limit is a cheap, unbounded parameter.  This
 * program extends it.
 *
 * Controls (planted, must both hold or the run is void):
 *   - the known divisor p = 17218217 IS reported when the scanned range covers it;
 *   - a planted non-divisor near p (17218219) is NOT reported.
 *
 * Segmented sieve of Eratosthenes + two modexps per prime, __int128 modmul.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* Corner cell exponents (L229/L370 constants; A = K + L).  Both exceed 2^64, so
 * they are built as __int128 from decimal halves: K = 20e19 + 5632218873398596256,
 * A = 32e19 + 5919355854421968365. */
#define E19 10000000000000000000ULL
static const unsigned __int128 CORNER_K =
    (unsigned __int128)20ULL * E19 + 5632218873398596256ULL;
static const unsigned __int128 CORNER_A =
    (unsigned __int128)32ULL * E19 + 5919355854421968365ULL;

static inline uint64_t mulmod(uint64_t a, uint64_t b, uint64_t m) {
    return (uint64_t)(((unsigned __int128)a * b) % m);
}

static uint64_t powmod(uint64_t base, unsigned __int128 exp, uint64_t m) {
    uint64_t result = 1 % m;
    base %= m;
    while (exp) {
        if (exp & 1ULL) result = mulmod(result, base, m);
        base = mulmod(base, base, m);
        exp >>= 1;
    }
    return result;
}

/* q | Delta = 2^A - 3^K  <=>  2^A == 3^K (mod q). */
static inline int divides_delta(uint64_t q) {
    return powmod(2, CORNER_A, q) == powmod(3, CORNER_K, q);
}

#define SEG (1u << 22)          /* segment span in integers */

int main(int argc, char **argv) {
    uint64_t lo = (argc > 1) ? strtoull(argv[1], NULL, 10) : 200000000ULL;
    uint64_t hi = (argc > 2) ? strtoull(argv[2], NULL, 10) : 1000000000ULL;

    /* Controls first: both must agree with the recorded facts. */
    printf("CONTROL known divisor p=17218217 divides Delta: %d (expect 1)\n",
           divides_delta(17218217ULL));
    printf("CONTROL planted nondivisor 17218219 divides Delta: %d (expect 0)\n",
           divides_delta(17218219ULL));
    fflush(stdout);

    /* Base primes up to sqrt(hi). */
    uint64_t root = 1;
    while ((root + 1) * (root + 1) <= hi) root++;
    char *base_composite = calloc(root + 1, 1);
    uint64_t base_count = 0;
    for (uint64_t i = 2; i <= root; i++) {
        if (!base_composite[i]) {
            base_count++;
            for (uint64_t j = i * i; j <= root; j += i) base_composite[j] = 1;
        }
    }
    uint64_t *base = malloc(base_count * sizeof(uint64_t));
    uint64_t bi = 0;
    for (uint64_t i = 2; i <= root; i++) if (!base_composite[i]) base[bi++] = i;

    char *seg = malloc(SEG);
    uint64_t primes_tested = 0, hits = 0;
    for (uint64_t start = lo; start <= hi; start += SEG) {
        uint64_t stop = start + SEG - 1;
        if (stop > hi) stop = hi;
        uint64_t span = stop - start + 1;
        memset(seg, 0, span);
        for (uint64_t k = 0; k < base_count; k++) {
            uint64_t q = base[k];
            if (q * q > stop) break;
            uint64_t first = (start + q - 1) / q * q;
            if (first < q * q) first = q * q;
            for (uint64_t j = first; j <= stop; j += q) seg[j - start] = 1;
        }
        for (uint64_t j = 0; j < span; j++) {
            if (seg[j]) continue;
            uint64_t q = start + j;
            if (q < 2) continue;
            primes_tested++;
            if (divides_delta(q)) {
                hits++;
                printf("HIT prime divisor of Delta: %llu\n", (unsigned long long)q);
                fflush(stdout);
            }
        }
        if (((start - lo) / SEG) % 64 == 0) {
            printf("progress at %llu, primes tested %llu, hits %llu\n",
                   (unsigned long long)stop, (unsigned long long)primes_tested,
                   (unsigned long long)hits);
            fflush(stdout);
        }
    }
    printf("DONE range [%llu, %llu]: primes tested %llu, divisors found %llu\n",
           (unsigned long long)lo, (unsigned long long)hi,
           (unsigned long long)primes_tested, (unsigned long long)hits);
    return 0;
}
