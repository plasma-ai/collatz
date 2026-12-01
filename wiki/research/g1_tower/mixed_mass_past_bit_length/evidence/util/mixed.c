/* Histograms of the number of odd terms among the first L h terms of a shortcut orbit.
 *
 * T(x) = x/2 for even x and (3x + 1)/2 for odd x, on all integers. For an
 * integer n and q >= 0, a_q(n) is the number of odd terms among
 * n, T(n), ..., T^(q-1)(n). For a bit length h the program runs over the
 * 2^h starts 0 <= n < 2^h, or over the mirror interval -2^h <= n <= -1, and
 * for each horizon L in {1, 2, 3, 4, 5, 8, 12, 21} counts the starts with
 * a_(L h)(n) = a, for every a.
 *
 * Arithmetic is exact, in signed 128-bit integers. The orbit advances 16
 * steps at a time: T^16(2^16 u + v) = 3^c u + T^16(v), where c is the number
 * of odd terms among the first 16 terms of v; then 4 steps at a time by the
 * same identity, then single steps, up to each horizon. A start whose orbit
 * leaves the range |x| < 2^108 is counted as an overflow and the run fails.
 *
 * usage: mixed <h> <mirror: 0 or 1> <threads>
 * output: one line "h <h> mirror <m> starts <2^h> overflow <k>", then for each
 * horizon a line "L <L> values <number of lines>" followed by lines "<a> <count>".
 */

#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 wide;

#define HORIZONS 8
#define MOST 1024

static const int horizon[HORIZONS] = {1, 2, 3, 4, 5, 8, 12, 21};
static int odd16[1 << 16];
static int64_t image16[1 << 16];
static int odd4[1 << 4];
static int64_t image4[1 << 4];
static int64_t power3[17];

struct job {
    int bits;
    int mirror;
    uint64_t first;
    uint64_t last;
    uint64_t counts[HORIZONS][MOST];
    uint64_t overflow;
};

static void fill(int steps, int *odd, int64_t *image) {
    for (int64_t v = 0; v < ((int64_t)1 << steps); v++) {
        int64_t x = v;
        int c = 0;
        for (int i = 0; i < steps; i++) {
            if (x & 1) {
                x = (3 * x + 1) / 2;
                c++;
            } else {
                x /= 2;
            }
        }
        odd[v] = c;
        image[v] = x;
    }
}

static void *run(void *argument) {
    struct job *job = argument;
    const wide limit = (wide)1 << 108;
    const int bits = job->bits;
    for (uint64_t index = job->first; index < job->last; index++) {
        wide x = job->mirror ? (wide)index - ((wide)1 << bits) : (wide)index;
        int a = 0;
        int t = 0;
        int bad = 0;
        for (int k = 0; k < HORIZONS; k++) {
            const int target = horizon[k] * bits;
            while (target - t >= 16) {
                const unsigned v = (unsigned)(x & 0xffff);
                x = (wide)power3[odd16[v]] * (x >> 16) + image16[v];
                a += odd16[v];
                t += 16;
                if (x > limit || x < -limit) bad = 1;
            }
            while (target - t >= 4) {
                const unsigned v = (unsigned)(x & 0xf);
                x = (wide)power3[odd4[v]] * (x >> 4) + image4[v];
                a += odd4[v];
                t += 4;
            }
            while (t < target) {
                if (x & 1) {
                    x = (3 * x + 1) >> 1;
                    a++;
                } else {
                    x >>= 1;
                }
                t++;
            }
            job->counts[k][a]++;
        }
        job->overflow += bad;
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: mixed <h> <mirror: 0 or 1> <threads>\n");
        return 2;
    }
    const int bits = atoi(argv[1]);
    const int mirror = atoi(argv[2]);
    const int threads = atoi(argv[3]);
    if (bits < 1 || bits > 44 || 21 * bits >= MOST || threads < 1 || threads > 64) {
        fprintf(stderr, "arguments out of range\n");
        return 2;
    }
    power3[0] = 1;
    for (int i = 1; i <= 16; i++) power3[i] = 3 * power3[i - 1];
    fill(16, odd16, image16);
    fill(4, odd4, image4);
    const uint64_t starts = (uint64_t)1 << bits;
    struct job *jobs = calloc((size_t)threads, sizeof(struct job));
    pthread_t *workers = calloc((size_t)threads, sizeof(pthread_t));
    for (int i = 0; i < threads; i++) {
        jobs[i].bits = bits;
        jobs[i].mirror = mirror;
        jobs[i].first = starts / (uint64_t)threads * (uint64_t)i;
        jobs[i].last = i + 1 == threads ? starts : starts / (uint64_t)threads * (uint64_t)(i + 1);
        pthread_create(&workers[i], NULL, run, &jobs[i]);
    }
    uint64_t overflow = 0;
    static uint64_t total[HORIZONS][MOST];
    for (int i = 0; i < threads; i++) {
        pthread_join(workers[i], NULL);
        overflow += jobs[i].overflow;
        for (int k = 0; k < HORIZONS; k++)
            for (int a = 0; a < MOST; a++) total[k][a] += jobs[i].counts[k][a];
    }
    printf("h %d mirror %d starts %llu overflow %llu\n", bits, mirror,
           (unsigned long long)starts, (unsigned long long)overflow);
    for (int k = 0; k < HORIZONS; k++) {
        int values = 0;
        for (int a = 0; a < MOST; a++) values += total[k][a] != 0;
        printf("L %d values %d\n", horizon[k], values);
        for (int a = 0; a < MOST; a++)
            if (total[k][a]) printf("%d %llu\n", a, (unsigned long long)total[k][a]);
    }
    free(jobs);
    free(workers);
    return overflow ? 1 : 0;
}
