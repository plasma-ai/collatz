#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

// Simple SHA-256 implementation (pure C, zero deps)
typedef struct { uint32_t s[8]; uint64_t bits; uint8_t buf[64]; size_t len; } sha256_ctx;
static const uint32_t K256[64] = {
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
};
static inline uint32_t rotr(uint32_t x, int n){ return (x >> n) | (x << (32 - n)); }
static void sha256_block(sha256_ctx *c, const uint8_t b[64]) {
    uint32_t w[64];
    for(int i=0;i<16;i++) w[i]=((uint32_t)b[4*i]<<24)|((uint32_t)b[4*i+1]<<16)|((uint32_t)b[4*i+2]<<8)|b[4*i+3];
    for(int i=16;i<64;i++){
        uint32_t s0=rotr(w[i-15],7)^rotr(w[i-15],18)^(w[i-15]>>3);
        uint32_t s1=rotr(w[i-2],17)^rotr(w[i-2],19)^(w[i-2]>>10);
        w[i]=w[i-16]+s0+w[i-7]+s1;
    }
    uint32_t a=c->s[0],b1=c->s[1],c1=c->s[2],d=c->s[3],e=c->s[4],f=c->s[5],g=c->s[6],h=c->s[7];
    for(int i=0;i<64;i++){
        uint32_t S1=rotr(e,6)^rotr(e,11)^rotr(e,25);
        uint32_t ch=(e&f)^((~e)&g);
        uint32_t t1=h+S1+ch+K256[i]+w[i];
        uint32_t S0=rotr(a,2)^rotr(a,13)^rotr(a,22);
        uint32_t maj=(a&b1)^(a&c1)^(b1&c1);
        uint32_t t2=S0+maj;
        h=g; g=f; f=e; e=d+t1; d=c1; c1=b1; b1=a; a=t1+t2;
    }
    c->s[0]+=a; c->s[1]+=b1; c->s[2]+=c1; c->s[3]+=d; c->s[4]+=e; c->s[5]+=f; c->s[6]+=g; c->s[7]+=h;
}
static void sha256_init(sha256_ctx *c){
    c->s[0]=0x6a09e667; c->s[1]=0xbb67ae85; c->s[2]=0x3c6ef372; c->s[3]=0xa54ff53a;
    c->s[4]=0x510e527f; c->s[5]=0x9b05688c; c->s[6]=0x1f83d9ab; c->s[7]=0x5be0cd19;
    c->bits=0; c->len=0;
}
static void sha256_upd(sha256_ctx *c, const void *data, size_t n){
    const uint8_t *p = (const uint8_t*)data;
    c->bits += (uint64_t)n * 8;
    while(n){
        size_t take = 64 - c->len; if(take > n) take = n;
        memcpy(c->buf + c->len, p, take); c->len += take; p += take; n -= take;
        if(c->len == 64){ sha256_block(c, c->buf); c->len = 0; }
    }
}
static void sha256_fin(sha256_ctx *c, char out[65]){
    uint8_t pad = 0x80; sha256_upd(c, &pad, 1);
    uint64_t bits = c->bits - 8;
    uint8_t z = 0;
    while(c->len != 56) sha256_upd(c, &z, 1);
    uint8_t lb[8];
    for(int i=0;i<8;i++) lb[i] = (bits >> (56 - 8*i)) & 0xff;
    sha256_upd(c, lb, 8);
    for(int i=0;i<8;i++) sprintf(out + 8*i, "%08x", c->s[i]);
    out[64] = 0;
}

static void upd_u128_le(sha256_ctx *c, u128 x){
    uint8_t b[16];
    for(int i=0;i<16;i++) b[i] = (uint8_t)((x >> (8*i)) & 0xff);
    sha256_upd(c, b, 16);
}

typedef struct { uint64_t y; uint8_t a; } Pair;
static int cmp_pair(const void *p1, const void *p2){
    uint64_t a = ((const Pair*)p1)->y, b = ((const Pair*)p2)->y;
    return (a > b) - (a < b);
}

static void accum_poly_pow(const uint32_t *hist, int s, u128 *E2, u128 *E3, u128 *E4){
    int nz[64], nnz = 0;
    for(int a=0;a<=s;a++) if(hist[a]) nz[nnz++] = a;
    if(nnz == 0) return;
    if(nnz == 1){
        int a = nz[0]; u128 v = hist[a];
        u128 v2 = v*v;
        E2[2*a] += v2; E3[3*a] += v2*v; E4[4*a] += v2*v2;
        return;
    }
    uint64_t sq[128]; int sq_lo = 2*nz[0], sq_hi = 2*nz[nnz-1];
    memset(sq + sq_lo, 0, (sq_hi - sq_lo + 1)*sizeof(uint64_t));
    for(int i=0;i<nnz;i++){
        int ai = nz[i]; uint64_t vi = hist[ai];
        sq[2*ai] += vi*vi;
        for(int j=i+1;j<nnz;j++){
            int aj = nz[j];
            sq[ai+aj] += 2*vi*(uint64_t)hist[aj];
        }
    }
    for(int d=sq_lo; d<=sq_hi; d++) if(sq[d]){
        E2[d] += sq[d];
        u128 vd = sq[d];
        for(int i=0;i<nnz;i++) E3[d + nz[i]] += vd * hist[nz[i]];
        E4[2*d] += vd * vd;
        for(int e=d+1; e<=sq_hi; e++) if(sq[e]) E4[d+e] += 2 * vd * sq[e];
    }
}

static void print_u128(FILE *fp, u128 x){
    char buf[48];
    int n = 0;
    if(x == 0){ fputc('0', fp); return; }
    while(x > 0){ buf[n++] = (char)('0' + (int)(x % 10)); x /= 10; }
    while(n > 0) fputc(buf[--n], fp);
}

static void dump_poly(FILE *fp, const char *tag, int L, int s, int c, int p, int is_ep, const u128 *P, int nslot){
    fprintf(fp, "%s %d %d %d %d %d", tag, L, s, c, p, is_ep);
    for(int j = 0; j < nslot; j++){
        if(P[j] != 0){
            fprintf(fp, " %d:", j);
            print_u128(fp, P[j]);
        }
    }
    fputc('\n', fp);
}

static void run_case(int L, int s, int c, sha256_ctx *tot_h, sha256_ctx *ep_h, int do_ep, FILE *dump_fp, const char *tag){
    uint64_t B = 1ULL << L;
    int h = 2*L - s;
    uint64_t Hmask = (1ULL << h) - 1;
    // Precompute 12-bit jump table
    static uint64_t pow3[13];
    pow3[0] = 1; for(int i=1;i<=12;i++) pow3[i] = pow3[i-1]*3;
    uint64_t t12_c[4096]; uint8_t t12_a[4096];
    for(int r=0;r<4096;r++){
        int64_t y = r; int a = 0;
        for(int j=0;j<12;j++){
            if(y & 1){ a++; y = (3*y + c) >> 1; } else y >>= 1;
        }
        t12_c[r] = (uint64_t)y; t12_a[r] = (uint8_t)a;
    }
    // Note: for c=-1, y could be small negative during jump from r=0? Check!
    // For r=0..4095, 3*y-1 >= 0 whenever y>=1, and y=0 stays 0! So always >= 0!
    // Wait: y >= 0 for r=0..4095 and c in {1,-1,5}! Because if y=0 it's even -> 0; if y>=1 odd -> (3y-1)/2 >= 1!
    uint32_t weights[64] = {0};
    Pair *arr = (Pair*)malloc(B * sizeof(Pair));
    for(uint64_t i=0; i<B; i++){
        uint64_t y = B + i;
        int a = 0, rem = s;
        while(rem >= 12){
            uint64_t r = y & 4095;
            uint8_t da = t12_a[r];
            a += da;
            y = pow3[da] * (y >> 12) + t12_c[r];
            rem -= 12;
        }
        while(rem > 0){
            if(y & 1){ a++; y = (3*y + c) >> 1; } else y >>= 1;
            rem--;
        }
        arr[i].y = y; arr[i].a = (uint8_t)a;
        weights[a]++;
    }
    u128 S2[128]={0}, S3[192]={0}, S4[256]={0};
    u128 E2[128]={0}, E3[192]={0}, E4[256]={0};
    // Bucket by residue u = y & Hmask using radix or sort by (u, y)
    // Wait: if we sort by (y & Hmask) FIRST? Better: sort by u, then within u by y!
    // Even faster: bucket into 2^b buckets? H = 2^h can be up to 2^19 (524288) for L=24, s=29!
    // Wait: h = 2L - s; for L=24, s=28 -> h=20 (1M bins). A counting sort by u = y & Hmask is O(B + H)!
    uint64_t H = 1ULL << h;
    uint32_t *cnt = (uint32_t*)calloc(H + 1, sizeof(uint32_t));
    for(uint64_t i=0; i<B; i++) cnt[(arr[i].y & Hmask) + 1]++;
    for(uint64_t u=1; u<=H; u++) cnt[u] += cnt[u-1];
    Pair *sorted = (Pair*)malloc(B * sizeof(Pair));
    uint32_t *cur = (uint32_t*)malloc(H * sizeof(uint32_t));
    memcpy(cur, cnt, H * sizeof(uint32_t));
    for(uint64_t i=0; i<B; i++){
        uint64_t u = arr[i].y & Hmask;
        sorted[cur[u]++] = arr[i];
    }
    free(cur); free(arr);
    uint32_t hist_u[64], hist_y[64];
    for(uint64_t u=0; u<H; u++){
        uint32_t st = cnt[u], en = cnt[u+1];
        if(st == en) continue;
        memset(hist_u, 0, (s+1)*sizeof(uint32_t));
        for(uint32_t k=st; k<en; k++) hist_u[sorted[k].a]++;
        accum_poly_pow(hist_u, s, S2, S3, S4);
        if(do_ep){
            if(en - st == 1){
                int a = sorted[st].a;
                E2[2*a] += 1; E3[3*a] += 1; E4[4*a] += 1;
            } else {
                qsort(sorted + st, en - st, sizeof(Pair), cmp_pair);
                uint32_t k = st;
                while(k < en){
                    uint64_t yv = sorted[k].y;
                    uint32_t k2 = k + 1;
                    while(k2 < en && sorted[k2].y == yv) k2++;
                    if(k2 - k == 1){
                        int a = sorted[k].a;
                        E2[2*a] += 1; E3[3*a] += 1; E4[4*a] += 1;
                    } else {
                        memset(hist_y, 0, (s+1)*sizeof(uint32_t));
                        for(uint32_t t=k; t<k2; t++) hist_y[sorted[t].a]++;
                        accum_poly_pow(hist_y, s, E2, E3, E4);
                    }
                    k = k2;
                }
            }
        }
    }
    free(cnt); free(sorted);
    u128 *Ss[3] = {S2, S3, S4};
    u128 *Es[3] = {E2, E3, E4};
    for(int pi=0; pi<3; pi++){
        int p = pi + 2;
        int nslot = p * s + 1;
        for(int j=0; j<nslot; j++) upd_u128_le(tot_h, Ss[pi][j]);
        if(dump_fp) dump_poly(dump_fp, tag, L, s, c, p, 0, Ss[pi], nslot);
        if(do_ep){
            for(int j=0; j<nslot; j++){
                u128 d0 = (j % p == 0) ? (u128)weights[j/p] : 0;
                upd_u128_le(ep_h, d0);
            }
            for(int j=0; j<nslot; j++) upd_u128_le(ep_h, Es[pi][j]);
            if(dump_fp) dump_poly(dump_fp, tag, L, s, c, p, 1, Es[pi], nslot);
        }
    }
}

int main(int argc, char **argv){
    FILE *dump_fp = NULL;
    for(int i = 1; i < argc; i++){
        if(strcmp(argv[i], "--dump") == 0 && i + 1 < argc){
            dump_fp = fopen(argv[++i], "w");
            if(!dump_fp){ perror("fopen --dump"); return 2; }
        }
    }
    int gs[8] = {120, 125, 130, 140, 150, 160, 170, 180};
    int cs[3] = {1, -1, 5};
    const char *exp_sm_tot[3] = {
        "774e8517421a4731cbba06a5542163d218ad142e201680d990ec354c8cc6a4a1",
        "b590e695dd2878cf425f543d4e977c456466b3a0b3a3786243038ee5fc384f01",
        "787697c7af3753f2969e05a757f994c0c70f447ea98e9f0db1c55424f59d1549"
    };
    const char *exp_sm_ep[3] = {
        "0b7c36713d2a92e53bb14bd8129af37090f32e6a51c620c78e4384dbab7e3bd0",
        "c3138bfcb8406b121e363da6e637d4ad5d5fcef2c0128ada8b52b6f69132111c",
        "89e8e37650d9afce458f689ba2b58f15e0725df89fb9a96a3e9a7c23e9e4c03c"
    };
    const char *exp_lg_tot[3] = {
        "3fce7464bf610c54ea24d3c84e068f2bb3b244b8227b05cc6bd863a487a3871b",
        "be1cdc3aa223b44dca4cf70862a61521d011bd9d56338def1ca57a40d705111c",
        "4bc2b92b326c9759ca5f42ce52e8281df6c1181f2546ed3d08599636a7730559"
    };
    const char *exp_lg_ep[3] = {
        "9d0abd8c0f00be1c069e4094e448668019a60ae65a56bc4a35f2bffb545144d4",
        "54972cb52ebb10db71692ccedab09508c460434a2801d3b9acfecf2832756568",
        "bfdd1e3dccb2d35b8108075acbeaeaf66cfa511df85af1224385de84d8583d25"
    };
    int ok = 1;
    for(int ci=0; ci<3; ci++){
        sha256_ctx th, eh; sha256_init(&th); sha256_init(&eh);
        for(int L=12; L<=20; L+=2)
            for(int gi=0; gi<8; gi++) run_case(L, (gs[gi]*L)/100, cs[ci], &th, &eh, 1, dump_fp, "SM");
        char ht[65], he[65]; sha256_fin(&th, ht); sha256_fin(&eh, he);
        int mt = (strcmp(ht, exp_sm_tot[ci]) == 0);
        int me = (strcmp(he, exp_sm_ep[ci]) == 0);
        ok &= (mt && me);
        printf("L=12..20 c=%2d tot_match=%d ep_match=%d\n", cs[ci], mt, me);
    }
    for(int ci=0; ci<3; ci++){
        sha256_ctx th, eh; sha256_init(&th); sha256_init(&eh);
        for(int L=22; L<=24; L+=2)
            for(int gi=0; gi<8; gi++) run_case(L, (gs[gi]*L)/100, cs[ci], &th, &eh, 1, dump_fp, "LG");
        char ht[65], he[65]; sha256_fin(&th, ht); sha256_fin(&eh, he);
        int mt = (strcmp(ht, exp_lg_tot[ci]) == 0);
        int me = (strcmp(he, exp_lg_ep[ci]) == 0);
        ok &= (mt && me);
        printf("L=22..24 c=%2d tot_match=%d ep_match=%d\n", cs[ci], mt, me);
    }
    sha256_ctx all_h, dummy; sha256_init(&all_h); sha256_init(&dummy);
    for(int L=22; L<=24; L+=2)
        for(int s=(6*L)/5; s<=(9*L)/5; s++) run_case(L, s, 1, &all_h, &dummy, 0, dump_fp, "AC");
    char ha[65]; sha256_fin(&all_h, ha);
    int ma = (strcmp(ha, "2ce4839792f3318d9d45ae32fa7faf35a23b6eff722fef48b48208741a08931a") == 0);
    ok &= ma;
    printf("all-cut L=22..24 c=1 match=%d (%s)\n", ma, ha);
    printf("ALL_13_STREAMS_OK=%d\n", ok);
    if(dump_fp) fclose(dump_fp);
    return ok ? 0 : 1;
}
