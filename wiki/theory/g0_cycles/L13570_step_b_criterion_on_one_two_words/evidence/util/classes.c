#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

static uint64_t advance(uint64_t x, uint64_t v, uint64_t d) {
    x += v;
    return x >= d ? x - d : x;
}

int main(void) {
    unsigned k;
    uint64_t d;
    while (scanf("%u %" SCNu64, &k, &d) == 2) {
        uint64_t v[64] = {0}, a = 0, b = 0, c = 0;
        if (!k || k > 64 || !d || d > UINT32_MAX) return 1;
        for (unsigned i = 0; i < k; ++i)
            if (scanf("%" SCNu64, &v[i]) != 1 || v[i] >= d) return 1;
        for (uint64_t t = 1; t < d; ++t) {
            a = advance(a, v[1], d);
            b = advance(b, v[2], d);
            c = advance(c, v[3], d);
            uint64_t sum = t + a + b + c;
            for (unsigned i = 4; i < k && sum < d; ++i)
                sum += t * v[i] % d;
            if (sum < d) printf(" %" PRIu64, t);
        }
        putchar('\n');
    }
    return 0;
}
