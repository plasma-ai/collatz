/* Audit exactly the already-proposed finite base, not a new search bound.
 * The coefficient boundary is supplied by exact Python integer powers.
 * Overflow, an unproved cap, or a failed assertion is a hard failure.
 */
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    unsigned H, cap;
    if (scanf("%u %u", &H, &cap) != 2 || H < 3 || H > 30 || cap > 4096) return 2;
    unsigned b[4097];
    for (unsigned j = 0; j <= cap; ++j) if (scanf("%u", &b[j]) != 1) return 2;
    uint64_t checked = 0, witness = 0, max_value = 0;
    unsigned max_tau = 0;
    int max_excess = -10000;
    uint64_t excess_witness = 0;
    unsigned over_quadratic = 0;
    for (uint64_t x = 3; x < (UINT64_C(1) << H); x += 4) {
        uint64_t y = x;
        unsigned odds = 0, kap = 0, j;
        for (j = 1; j <= cap; ++j) {
            if (y & 1) {
                if (y > (UINT64_MAX - 1) / 3) return 3;
                y = (3 * y + 1) / 2;
                ++odds;
            } else y /= 2;
            if (y > max_value) max_value = y;
            if (!kap && odds <= b[j]) kap = j;
            if (y < x) break;
        }
        if (j > cap || !kap || j != kap) {
            fprintf(stderr, "base failure n=%" PRIu64 " tau=%u kappa=%u\n", x, j, kap);
            return 4;
        }
        unsigned h = 0;
        for (uint64_t t = x; t; t >>= 1) ++h;
        int excess = (int)j - 2 * (int)(h*h);
        if (excess > max_excess) { max_excess = excess; excess_witness = x; }
        if (excess > 0) {
            ++over_quadratic;
            if (x != 27 && x != 31) return 6;
        }
        if (j > 2 * h*h + 64) return 5;
        if (j > max_tau) { max_tau = j; witness = x; }
        ++checked;
    }
    printf("{\"height\":%u,\"literal_3mod4_sources\":%" PRIu64 ",\"max_tau\":%u,\"max_tau_source\":%" PRIu64 ",\"max_intermediate\":%" PRIu64 ",\"max_tau_minus_2h2\":%d,\"excess_source\":%" PRIu64 ",\"over_quadratic\":%u}\n", H, checked, max_tau, witness, max_value, max_excess, excess_witness, over_quadratic);
    return 0;
}
