#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
typedef unsigned __int128 U128;
typedef __int128 I128;
typedef struct {uint64_t id,h,n;} Point;
typedef struct {uint64_t slope,id,h,content,chart;} Slope;
static uint64_t inverse(uint64_t a,uint64_t m) {
    I128 t=0,nt=1,r=m,nr=a;
    while(nr) {I128 q=r/nr,tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}
    if(r!=1) exit(5);
    t%=m;if(t<0)t+=m;return t;
}
static int compare(const void *aa,const void *bb) {
    const Slope *a=aa,*b=bb;
    if(a->chart!=b->chart)return a->chart<b->chart?-1:1;
    if(a->slope!=b->slope)return a->slope<b->slope?-1:1;
    if(a->h!=b->h)return a->h<b->h?-1:1;
    return 0;
}
static void readn(FILE *fp,void *p,size_t n) {if(fread(p,8,n,fp)!=n)exit(3);}
int main(int argc,char **argv) {
    if(argc!=2&&argc!=3)return 2;FILE *fp=fopen(argv[1],"rb");if(!fp)return 2;
    FILE *collision=argc==3?fopen(argv[2],"wb"):NULL;
    if(argc==3&&!collision)return 2;
    uint64_t head[5];readn(fp,head,5);
    uint64_t nl=head[0],nh=head[1],maxh=head[2],mod=head[3],prec=head[4];
    Point *low=calloc(nl,sizeof(Point)),*high=calloc(nh,sizeof(Point));
    Slope *slopes=calloc(nh,sizeof(Slope));uint64_t *powers=calloc(maxh+1,8);
    if(!low||!high||!slopes||!powers)return 4;
    readn(fp,low,nl*3);readn(fp,high,nh*3);fclose(fp);
    powers[0]=1;for(uint64_t h=1;h<=maxh;++h)powers[h]=(U128)2*powers[h-1]%mod;
    uint64_t maxc=0,bad=0,sameheight=0,nw=0,witness[30][3],pairs=0;
    for(uint64_t i=0;i<nl;++i) {
        for(uint64_t j=0;j<nh;++j) {
            uint64_t den=(powers[high[j].h-low[i].h]+mod-1)%mod;
            uint64_t num=(high[j].n+mod-low[i].n)%mod,c=0;
            if(!den)exit(6);
            while(den%3==0 && num%3==0){den/=3;num/=3;++c;}
            if(c>10)exit(6);if(c>maxc)maxc=c;
            uint64_t chart=den%3==0;
            uint64_t unit=chart?num:den,other=chart?den:num;
            slopes[j]=(Slope){(U128)(other%prec)*inverse(unit%prec,prec)%prec,
                high[j].id,high[j].h,c,chart};
        }
        qsort(slopes,nh,sizeof(Slope),compare);
        for(uint64_t j=0;j<nh;) {
            uint64_t k=j+1;
            while(k<nh&&slopes[k].chart==slopes[j].chart&&slopes[k].slope==slopes[j].slope)++k;
            if(k-j>1) {
                if(slopes[j].h!=slopes[k-1].h) {
                    ++bad;if(nw<30){witness[nw][0]=low[i].id;
                        witness[nw][1]=slopes[j].id;witness[nw++][2]=slopes[k-1].id;}
                    if(collision){uint64_t head[2]={low[i].id,k-j};
                        fwrite(head,8,2,collision);
                        for(uint64_t t=j;t<k;++t)fwrite(&slopes[t].id,8,1,collision);}
                } else ++sameheight;
            }
            j=k;
        }
    }
    if(collision)fclose(collision);
    printf("{\"low_anchors\":%" PRIu64 ",\"high_points\":%" PRIu64
        ",\"max_content\":%" PRIu64 ",\"bad_groups\":%" PRIu64
        ",\"same_height_collision_groups\":%" PRIu64 ",\"witnesses\":[",
        nl,nh,maxc,bad,sameheight);
    for(uint64_t i=0;i<nw;++i)printf("%s[%" PRIu64 ",%" PRIu64 ",%" PRIu64 "]",
        i?",":"",witness[i][0],witness[i][1],witness[i][2]);
    printf("]}\n");return 0;
}
