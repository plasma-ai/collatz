/* Exact maximum first exit time H(Y) of the shortcut map T(x)=x/2 (x even),
   (a*x+c)/2 (x odd) on [1,Y): over all x in [1,Y) whose orbit reaches >=Y,
   the largest n with T^n(x)>=Y first.  Non-escaping x (cycles, feeders) are
   excluded.  usage: hexit a c Y [Y ...]; prints Y H N0 argmin_x x_exit_value. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define NE 0xFFFFu
int main(int argc, char **argv) {
  long long a = atoll(argv[1]), c = atoll(argv[2]);
  for (int k = 3; k < argc; k++) {
    uint64_t Y = strtoull(argv[k], 0, 10);
    uint16_t *E = calloc(Y, sizeof(uint16_t));
    if (!E) { fprintf(stderr, "alloc\n"); return 1; }
    unsigned H = 0; uint64_t N0 = 0, arg = 0, argexit = 0;
    for (uint64_t x = 1; x < Y; x++) {
      uint64_t v = x, save = x, pw = 1; unsigned s = 0; unsigned r = NE;
      for (;;) {
        v = (v & 1) ? (uint64_t)((long long)(a * (long long)v + c) / 2) : v / 2;
        s++;
        if (v >= Y) { r = s; break; }
        if (v == 0) { r = NE; break; }
        if (v < x) { r = (E[v] == NE) ? NE : s + E[v]; break; }
        if (v == save) { r = NE; break; }          /* cycle not below x */
        if (s == pw) { save = v; pw <<= 1; }        /* Brent */
        if (s > 60000) { fprintf(stderr, "long\n"); return 2; }
      }
      if (r != NE && r > 65000) { fprintf(stderr, "overflow\n"); return 3; }
      E[x] = (uint16_t)r;
      if (r != NE) { N0++; if (r > H) { H = r; arg = x; } }
    }
    /* exit value of the argmax start */
    uint64_t v = arg; for (unsigned i = 0; i < H; i++) v = (v & 1) ? (uint64_t)((a*(long long)v + c)/2) : v/2;
    argexit = v;
    printf("%llu %u %llu %llu %llu\n", (unsigned long long)Y, H, (unsigned long long)N0,
           (unsigned long long)arg, (unsigned long long)argexit);
    fflush(stdout);
    free(E);
  }
  return 0;
}
