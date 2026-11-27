#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define SIZE 512
static uint64_t targets[SIZE];
static unsigned hash(uint64_t x) { return (unsigned)((x * UINT64_C(11400714819323198485)) >> 55); }
static void insert(uint64_t x) {
    unsigned i = hash(x);
    while (targets[i] && targets[i] != x) i = (i+1) & (SIZE-1);
    targets[i] = x;
}
static int contains(uint64_t x) {
    unsigned i = hash(x);
    while (targets[i] && targets[i] != x) i = (i+1) & (SIZE-1);
    return targets[i] == x;
}
int main(int argc, char **argv) {
    if (argc < 3 || argc > 130) return 5;
    uint64_t upper = strtoull(argv[1], NULL, 10);
    for (int i = 2; i < argc; ++i) insert(strtoull(argv[i], NULL, 10));
    uint64_t steps = 0, peak = 0, max_time = 0, max_time_source = 0, hits = 0;
    puts("{\"hits\":[");
    for (uint64_t n = 2; n <= upper; ++n) {
        uint64_t x = n, t = 0, o = 0;
        do {
            if (contains(x)) {
                if (hits++) puts(",");
                printf("{\"n\":%" PRIu64 ",\"t\":%" PRIu64
                       ",\"o\":%" PRIu64 ",\"target\":%" PRIu64 "}", n, t, o, x);
            }
            if (x & 1) {
                if (x > (UINT64_MAX - 1) / 3) return 2;
                x = (3*x+1)/2;
                ++o;
            } else x /= 2;
            ++t;
            if (x > peak) peak = x;
            if (t > UINT64_C(1000000)) return 3;
        } while (x >= n);
        steps += t;
        if (t > max_time) { max_time = t; max_time_source = n; }
    }
    printf("\n],\"upper\":%" PRIu64 ",\"checked_sources\":%" PRIu64
           ",\"steps\":%" PRIu64 ",\"peak\":%" PRIu64
           ",\"max_time\":%" PRIu64 ",\"max_time_source\":%" PRIu64 "}\n",
           upper, upper-1, steps, peak, max_time, max_time_source);
    return 0;
}
