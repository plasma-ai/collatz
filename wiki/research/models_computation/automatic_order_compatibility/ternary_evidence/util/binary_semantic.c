// Semantic necessary condition for any guarded cone certificate:
// f(n) = lam . v(n), v(1) = seed, v(2m+e) = mu_e v(m)  (MSB-first, canonical words)
// must satisfy f(n) >= f(T n) + [n of strict kind] for every 2 <= n <= N.
// Mode affine: D = d+1, last row of mu_e is e_D, seed_D = 1; lam_D irrelevant.
// lam is real >= 0 (exact angular LP) when the effective lam dimension is 2,
// otherwise enumerated in {0..lb}.
// Usage: sem D affine(0/1) b lb N kind(0=even strict,1=odd strict) map(1=3x+1,-1=3x-1,5=5x+1)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll;
typedef __int128 i128;

static int D, AFF, B, LB, KIND, MAP;
static ll N, NV;
static ll *V; // V[n*D + i]
static ll filled; // v computed for n <= filled
static int mu[2][4][4], seed[4];

static ll Tmap(ll n) {
  if (n % 2 == 0) return n / 2;
  if (MAP == 1) return (3 * n + 1) / 2;
  if (MAP == -1) return (3 * n - 1) / 2;
  if (MAP == 0) return (n + 1) / 2;
  if (MAP == 7) return (n + 3) / 2;
  return (5 * n + 1) / 2;
}
static int fill(ll upto) {
  for (ll n = filled + 1; n <= upto; n++) {
    ll m = n / 2; int e = n & 1;
    for (int i = 0; i < D; i++) {
      i128 s = 0;
      for (int j = 0; j < D; j++) s += (i128)mu[e][i][j] * V[m * D + j];
      if (s > ((i128)1 << 62)) {
        fprintf(stderr, "arithmetic bound exhausted\n");
        exit(3);
      }
      V[n * D + i] = (ll)s;
    }
  }
  if (upto > filled) filled = upto;
  return 1;
}
static ll gcdll(ll a, ll b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { ll t = a % b; a = b; b = t; } return a; }

// 2D cone of lam = (x,y) >= 0
typedef struct { ll lx, ly, hx, hy; int lo_open, hi_open; } Cone;
static i128 cross(ll ax, ll ay, ll bx, ll by) { return (i128)ax * by - (i128)ay * bx; }
static int cone_ok(Cone *c) {
  i128 cr = cross(c->lx, c->ly, c->hx, c->hy);
  if (cr < 0) return 0;
  if (cr == 0 && (c->lo_open || c->hi_open)) return 0;
  return 1;
}
static int cone_cut(Cone *c, ll dx, ll dy, int strict) {
  i128 s1 = (i128)c->lx * dx + (i128)c->ly * dy;
  i128 s2 = (i128)c->hx * dx + (i128)c->hy * dy;
  ll g = gcdll(dx, dy);
  if (g == 0) return strict ? 0 : 1;
  ll px = dy / g, py = -dx / g;
  // orient p inside first quadrant direction between lo and hi
  if (px < 0 || py < 0) { px = -px; py = -py; }
  if (!strict) {
    if (s1 >= 0 && s2 >= 0) return 1;
    if (s1 < 0 && s2 < 0) return 0;
    if (s1 < 0) { c->lx = px; c->ly = py; c->lo_open = 0; }
    else { c->hx = px; c->hy = py; c->hi_open = 0; }
  } else {
    if (s1 > 0 && s2 > 0) return 1;
    if (s1 <= 0 && s2 <= 0) return 0;
    if (s1 <= 0) { c->lx = px; c->ly = py; c->lo_open = 1; }
    else { c->hx = px; c->hy = py; c->hi_open = 1; }
  }
  if (px < 0 || py < 0) return 0;
  return cone_ok(c);
}

static ll deaths[64];
static ll recordn=0; static int recmu[2][4][4], recseed[4];
static void note(ll n){ if(n>recordn){recordn=n; memcpy(recmu,mu,sizeof mu); memcpy(recseed,seed,sizeof seed);} }
static long survivors = 0;
static int lamidx[4]; static int nlam;

static void report(void) {
  printf("SURVIVOR");
  for (int e = 0; e < 2; e++) { printf(" mu%d=", e); for (int i = 0; i < D; i++) for (int j = 0; j < D; j++) printf("%d", mu[e][i][j]); }
  printf(" seed="); for (int i = 0; i < D; i++) printf("%d", seed[i]);
  printf("\n");
}

static int test_combo(void) {
  // returns 1 if survives to N
  filled = 1;
  for (int i = 0; i < D; i++) V[D + i] = seed[i];
  if (nlam == 2) {
    Cone c = {1, 0, 0, 1, 0, 0};
    for (ll n = 2; n <= N; n++) {
      ll t = Tmap(n);
      ll need = n > t ? n : t;
      if (need > filled && !fill(need)) { return 0; }
      ll dx = V[n * D + lamidx[0]] - V[t * D + lamidx[0]];
      ll dy = V[n * D + lamidx[1]] - V[t * D + lamidx[1]];
      int strict = ((n & 1) == KIND);
      if (!cone_cut(&c, dx, dy, strict)) {
        int k = 0; ll m = n; while (m > 1) { m >>= 1; k++; }
        deaths[k]++; note(n);
        return 0;
      }
    }
    return 1;
  } else {
    // enumerate lam in {0..LB}^nlam, nonzero
    int tot = 1; for (int i = 0; i < nlam; i++) tot *= (LB + 1);
    int any = 0; ll best = 0;
    for (int code = 1; code < tot; code++) {
      int lam[4]; int x = code; for (int i = 0; i < nlam; i++) { lam[i] = x % (LB + 1); x /= (LB + 1); }
      int ok = 1;
      for (ll n = 2; n <= N; n++) {
        ll t = Tmap(n);
        ll need = n > t ? n : t;
        if (need > filled && !fill(need)) { ok = 0; break; }
        i128 df = 0;
        for (int i = 0; i < nlam; i++) df += (i128)lam[i] * (V[n * D + lamidx[i]] - V[t * D + lamidx[i]]);
        int strict = ((n & 1) == KIND);
        if (df < strict) { ok = 0; if (n > best) best = n; break; }
      }
      if (ok) { any = 1; break; }
    }
    if (!any) { int k = 0; ll m = best; while (m > 1) { m >>= 1; k++; } deaths[k]++; note(best); }
    return any;
  }
}

int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage\n"); return 1; }
  D = atoi(argv[1]); AFF = atoi(argv[2]); B = atoi(argv[3]); LB = atoi(argv[4]);
  N = atoll(argv[5]); KIND = atoi(argv[6]); MAP = atoi(argv[7]);
  NV = 3 * N + 10;
  V = malloc(sizeof(ll) * NV * D);
  int rows = AFF ? D - 1 : D;
  nlam = AFF ? D - 1 : D;
  for (int i = 0; i < nlam; i++) lamidx[i] = i;
  int nfree = 2 * rows * D;
  int nseed = AFF ? D - 1 : D;
  ll total = 1; for (int i = 0; i < nfree + nseed; i++) total *= (B + 1);
  fprintf(stderr, "D=%d aff=%d b=%d combos=%lld\n", D, AFF, B, total);
  int digits[64];
  memset(digits, 0, sizeof digits);
  ll count = 0;
  for (ll code = 0; code < total; code++) {
    ll x = code;
    for (int k = 0; k < nfree + nseed; k++) { digits[k] = x % (B + 1); x /= (B + 1); }
    int k = 0;
    for (int e = 0; e < 2; e++) for (int i = 0; i < D; i++) for (int j = 0; j < D; j++) {
      if (AFF && i == D - 1) mu[e][i][j] = (j == D - 1);
      else mu[e][i][j] = digits[k++];
    }
    for (int i = 0; i < D; i++) seed[i] = (AFF && i == D - 1) ? 1 : digits[k++];
    count++;
    if (test_combo()) { survivors++; if (survivors <= 20) report(); }
  }
  printf("combos=%lld survivors=%ld\n", count, survivors);
  printf("death_bitlength_histogram:");
  for (int i = 0; i < 64; i++) if (deaths[i]) printf(" %d:%lld", i, deaths[i]);
  printf("\n");
  printf("record_death_n=%lld mu0=",recordn); for(int i=0;i<D;i++)for(int j=0;j<D;j++)printf("%d",recmu[0][i][j]); printf(" mu1="); for(int i=0;i<D;i++)for(int j=0;j<D;j++)printf("%d",recmu[1][i][j]); printf(" seed="); for(int i=0;i<D;i++)printf("%d",recseed[i]); printf("\n");
  return 0;
}
