#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
typedef unsigned __int128 U128;
typedef struct {uint64_t mask; uint64_t *v;} Table;
typedef struct {Table t[4];} Profile;
typedef struct {uint64_t row[7], *mapping; Profile *profiles;} Pattern;
static uint64_t mix(uint64_t x) {
    x ^= x >> 30; x *= UINT64_C(0xbf58476d1ce4e5b9);
    x ^= x >> 27; x *= UINT64_C(0x94d049bb133111eb);
    return x ^ (x >> 31);
}
static int has128(Table *t, U128 key) {
    uint64_t lo=key, hi=key>>64;
    uint64_t slot=mix(lo ^ mix(hi)) & t->mask;
    while(t->v[3*slot+2]) {
        if (t->v[3*slot]==lo && t->v[3*slot+1]==hi) return 1;
        slot=(slot+1)&t->mask;
    }
    return 0;
}
static int has64(Table *t, uint64_t key) {
    uint64_t slot=mix(key)&t->mask;
    while(t->v[2*slot+1]) {
        if (t->v[2*slot]==key) return 1;
        slot=(slot+1)&t->mask;
    }
    return 0;
}
static void readn(FILE *fp, void *p, size_t n) {
    if (fread(p, 8, n, fp)!=n) exit(3);
}
int main(int argc, char **argv) {
    if(argc!=2) return 2;
    FILE *fp=fopen(argv[1], "rb"); if(!fp) return 2;
    uint64_t header[3]; readn(fp,header,3);
    uint64_t np=header[0], nh=header[1], mod=header[2];
    Pattern *ps=calloc(np,sizeof(Pattern)); if(!ps) return 4;
    for(uint64_t i=0;i<np;++i) {
        Pattern *p=ps+i; readn(fp,p->row,7);
        uint64_t ng; readn(fp,&ng,1);
        p->mapping=calloc(p->row[0],8); p->profiles=calloc(ng,sizeof(Profile));
        if(!p->mapping || !p->profiles) return 4;
        readn(fp,p->mapping,p->row[0]);
        for(uint64_t j=0;j<ng;++j) for(int typ=0;typ<4;++typ) {
            uint64_t size; readn(fp,&size,1);
            Table *t=&p->profiles[j].t[typ]; t->mask=size-1;
            size_t count=size*(typ<2?3:2);
            t->v=calloc(count,8); if(!t->v) return 4;
            readn(fp,t->v,count);
        }
    }
    uint64_t *hs=calloc(nh*6,8); if(!hs) return 4;
    readn(fp,hs,nh*6); fclose(fp);
    uint64_t hits2=0,hits3=0,nw=0,witness[30][3];
    U128 mask127=(((U128)1)<<127)-1;
    for(uint64_t i=0;i<np;++i) {
        Pattern *p=ps+i; uint64_t *r=p->row;
        U128 e2=((U128)r[6]<<64)|r[5];
        for(uint64_t j=0;j<nh;++j) {
            uint64_t *h=hs+6*j;
            Profile *g=p->profiles+p->mapping[(h[1]-r[1])%r[0]];
            U128 n2=((U128)h[5]<<64)|h[4];
            U128 b2=e2+(U128)r[2]*n2;
            int hit2=has128(&g->t[0],b2)||has128(&g->t[1],b2&mask127);
            uint64_t b3=((U128)r[3]*h[2]+(U128)r[2]*h[3]+r[4])%mod;
            int hit3=has64(&g->t[2],b3)||has64(&g->t[3],b3%(mod/3));
            hits2+=hit2; hits3+=hit3;
            if((hit2||hit3)&&nw<30) {
                witness[nw][0]=i; witness[nw][1]=h[0];
                witness[nw++][2]=(hit2?2:0)+(hit3?3:0);
            }
        }
    }
    printf("{\"triangle_tests\":%" PRIu64 ",\"hits2\":%" PRIu64
           ",\"hits3\":%" PRIu64 ",\"witnesses\":[",np*nh,hits2,hits3);
    for(uint64_t i=0;i<nw;++i) printf("%s[%" PRIu64 ",%" PRIu64 ",%" PRIu64 "]",
        i?",":"",witness[i][0],witness[i][1],witness[i][2]);
    printf("]}\n");
    return 0;
}
