/* The mixed mass at the horizon 3, split by the size of the endpoint.
 *
 * T(x) = x/2 for even x and (3x + 1)/2 for odd x. For 0 <= n < 2^h the
 * program follows 3h steps and counts the starts with each number a of odd
 * terms among them, twice: over all starts, and over the starts whose
 * endpoint T^(3h)(n) is above a given threshold. Exact, in unsigned 128-bit
 * integers; a start whose orbit passes 2^120 is counted as an overflow.
 *
 * usage: high_end <h> <threshold as a decimal integer> <threads>
 * output: "h <h> threshold <Y> overflow <k>", then lines "<a> <all> <high>".
 */

#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 wide;

#define MOST 200

struct job {
    int bits;
    wide threshold;
    uint64_t first;
    uint64_t last;
    uint64_t all[MOST];
    uint64_t high[MOST];
    uint64_t overflow;
};

static void *run(void *argument) {
    struct job *job = argument;
    const wide limit = (wide)1 << 120;
    const int steps = 3 * job->bits;
    for (uint64_t n = job->first; n < job->last; n++) {
        wide x = n;
        int a = 0;
        int bad = 0;
        for (int t = 0; t < steps; t++) {
            if (x & 1) {
                x = (3 * x + 1) >> 1;
                a++;
                if (x > limit) bad = 1;
            } else {
                x >>= 1;
            }
        }
        job->all[a]++;
        if (x > job->threshold) job->high[a]++;
        job->overflow += bad;
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: high_end <h> <threshold> <threads>\n");
        return 2;
    }
    const int bits = atoi(argv[1]);
    const int threads = atoi(argv[3]);
    if (bits < 1 || bits > 40 || 3 * bits >= MOST || threads < 1 || threads > 64) {
        fprintf(stderr, "arguments out of range\n");
        return 2;
    }
    wide threshold = 0;
    for (const char *c = argv[2]; *c; c++) threshold = threshold * 10 + (wide)(*c - '0');
    const uint64_t starts = (uint64_t)1 << bits;
    struct job *jobs = calloc((size_t)threads, sizeof(struct job));
    pthread_t *workers = calloc((size_t)threads, sizeof(pthread_t));
    for (int i = 0; i < threads; i++) {
        jobs[i].bits = bits;
        jobs[i].threshold = threshold;
        jobs[i].first = starts / (uint64_t)threads * (uint64_t)i;
        jobs[i].last = i + 1 == threads ? starts : starts / (uint64_t)threads * (uint64_t)(i + 1);
        pthread_create(&workers[i], NULL, run, &jobs[i]);
    }
    uint64_t overflow = 0;
    static uint64_t all[MOST], high[MOST];
    for (int i = 0; i < threads; i++) {
        pthread_join(workers[i], NULL);
        overflow += jobs[i].overflow;
        for (int a = 0; a < MOST; a++) {
            all[a] += jobs[i].all[a];
            high[a] += jobs[i].high[a];
        }
    }
    printf("h %d threshold %s overflow %llu\n", bits, argv[2], (unsigned long long)overflow);
    for (int a = 0; a < MOST; a++)
        if (all[a]) printf("%d %llu %llu\n", a, (unsigned long long)all[a], (unsigned long long)high[a]);
    free(jobs);
    free(workers);
    return overflow ? 1 : 0;
}
