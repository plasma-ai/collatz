// Upper bounds in units of 1/U nats. The bridge probabilities use Q.
#include <cassert>
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using I=long long;
using W=__int128_t;
constexpr I Q=1<<29, U=I(1)<<40, D=1<<20, H=1<<16, F=1<<28;
I up(W a,W b){assert(b>0);return I(a/b+(a%b>0));}
I down(W a,W b){return -up(-a,b);}
I atanh2(I x,I y){
 assert(x>=0&&3*x<=y);
 I t=U*x/y,v=0;
 for(int i=0;i<16;i++){v+=2*t/(2*i+1);t=W(t)*x*x/(y*y);}
 return v;
}
I logTwo,logs[H+1];
void init(){
 logTwo=atanh2(1,3);
 for(I i=0;i<=H;i++)logs[i]=atanh2(i,i+2*H);
}
// Upper log(t/U) for t in (0,2U] via tangent after scaling to [1,2).
I ln(I t){
 assert(t>0&&t<=2*U);
 int n=63-__builtin_clzll(t);
 int d=n-40;
 I v=t*H;
 I k=v>>n;
 I gap=v-(k<<n);
 return logs[k-H]+26+d*logTwo+max(0,d)*26+up(W(U)*gap,k<<n);
}
I ent(I x){
 return up((D+x)*ln((D+x)*(U/D))+(x<D?(D-x)*ln((D-x)*(U/D)):0),2*D);
}
struct Row{
 I h,l,b,c,d,e,f,g,r;
};
I gain(Row a,I z){
 assert(0<=a.l && a.l<=a.h && a.h<=Q && abs(z)<D);
 I v=z>0?a.e:a.d,w=z>0?a.g:a.f;
 I s=v,t=v+w;
 if(!t||s*Q<a.l*t)s=a.l,t=Q;
 if(s*Q>a.h*t)s=a.h,t=Q;
 auto arg=[&](I u,I c){
   assert(u>0);
   W den=W(D)*Q*u;
   W num=W(D+z)*Q*u-2*W(z)*c*t;
   return ln(max(I(1),min(2*U,up(num*U,den))));
 };
 W value=0;
 if(s)value+=W(s)*arg(s,v);
 if(t>s)value+=W(t-s)*arg(t-s,w);
 // Lower ln(1+z) by using ln(1+x)>=ln(rounded grid point).
 int n=63-__builtin_clzll(D+z),d=n-20;
 I x=(D+z)*H,k=x>>n;
 I base=logs[k-H]+d*logTwo+min(0,d)*26;
 I gap=x-(k<<n);
 base+=down(W(U)*gap,x); // log(1+a)>=a/(1+a)
 return up(value,t)-base+a.r;
}
I P=22,B=350;
struct Knot{
 I x,y,z,j,k,q;
};
vector<Knot> prepare(int n){
 vector<Knot> pts;
 for(int i=0;i<n;i++){
  I x=D-D*(n-i)*(n-i)/(n*n),y=D-D*(n-i-1)*(n-i-1)/(n*n);
  if(x==y)continue;
  I z=(x+y)/2;
  I j=up((1000-B)*ent(x),1000),k=up((1000-B)*ent(y),1000);
  double s=1-P*.02;
  I q=llround(U*(s*atanh(s*z/D)-atanh(double(z)/D)));
  pts.push_back({x,y,z,j,k,q});
 }
 return pts;
}
void add(const vector<Row>&a,vector<I>&out,const vector<Knot>&pts,int iterations){
 int n=a.size(),l=pts.size();
 vector<int> ids;
 for(int i=0;i<n;i++)if(i%3)ids.push_back(i);
 struct Datum{I f,g;};
 vector<Datum>d(l*n);
 vector<double> step(l),moment(l),q(l),grad(l),best(l);
 for(int j=0;j<l;j++)q[j]=double(pts[j].q)/U;
 for(int i:ids)for(int j=0;j<l;j++)d[l*i+j]={gain(a[i],pts[j].z),gain(a[i],-pts[j].z)};
 double price=1e100;
 vector<double> h(l),k(l);
 for(int it=0;it<=iterations;it++){
  double rate=.01*pow(.001,(it+1.)/(iterations+1));
  fill(grad.begin(),grad.end(),0.);
  for(int j=0;j<l;j++){
   auto z=pts[j];
   double r=max(double(z.j)/U+double(z.x)/D*q[j],double(z.k)/U+double(z.y)/D*q[j]);
   h[j]=r-q[j];k[j]=r+q[j];
  }
  double v=0;
  for(int i:ids){
   double s=-1e6,dq=0;int ix=0;
   for(int j=0;j<l;j++){
    auto w=d[i*l+j];double r=h[j]+double(w.f)/U,t=k[j]+double(w.g)/U;
    if(s<r)s=r,ix=j,dq=double(pts[j].z)/D-1;
    if(s<t)s=t,ix=j,dq=double(pts[j].z)/D+1;
   }
   v+=s;grad[ix]+=dq;
  }
  if(v<price)price=v,best=q;
  for(int j=0;j<l;j++){
   double g=grad[j]/n;
   moment[j]=.85*moment[j]+.15*g;
   step[j]=.97*step[j]+.03*g*g;
   q[j]-=rate*moment[j]/sqrt(step[j]+1.e-20);
  }
 }
 for(int i:ids){
  I top=-20*U;
  for(int j=0;j<l;j++){
   auto point=pts[j];
   auto w=d[l*i+j];
   I u=llround(U*best[j]);
   assert(abs(u)<20*U);
   I t=max(point.j+up(W(point.x)*u,D),point.k+up(W(point.y)*u,D));
   top=max(top,t+max(w.f-u,w.g+u));
  }
  out[i]+=top;
 }
}
using V=array<int,6>;
V combine(V a,V b){
 for(int i=0;i<6;i++)a[i]=max(a[i],b[i]);
 return a;
}
V jump(V a,V b,I p){
 for(int i=0;i<6;i++){
   I d=I(b[i])-a[i];
   a[i]+=int((d*(p+(d>0))+2*Q*Q+Q-1)/Q-2*Q);
 }
 return a;
}
// q and p are the lower tables at m and m-1, respectively.
int main(int argc,char**argv){
 assert(argc==4);init(); P=30; B=154;
 constexpr int L=6561,M=2187;
 int R=atoi(argv[1]),D0=atoi(argv[2]),k=atoi(argv[3]);
 assert(R%2==0 && R>=2 && R<=20 && D0<=42 && k>=9 && k<=14);
 int N=1;for(int i=0;i<k;i++)N*=3;
 vector<I>w(M),h(M),prob(M);
 for(int x=0;x<M;x++){
   assert(scanf("%lld%lld",&w[x],&h[x])==2);
   if(x%3)assert(0<h[x]&&2*h[x]<w[x]&&w[x]<(I(1)<<48));
   else assert(!w[x]&&!h[x]);
   assert(h[x]==h[x%(M/3)]);
 }
 constexpr I F0=1LL<<45;
 vector<I> p(M*R),q(M*R),out(L);
 for(int x=1;x<M;x++)if(x%3)p[x]=F0;
 for(int x=1;x<L;x++)if(x%3){
    int y=2*x%M,z=(2*x-1)/3%M;
    I t=w[x%M],r=y%3==1?3*h[z]:0;
    assert(t==w[y]-h[y]+r);
    prob[x%M]=W(Q)*r/t;
 }
 auto idx=[&](int k,int x,int u){
    int y=(u?3*x+1:x)*((M+1)/2)%M;
    return ((k+R-u)%R)*M+y;
 };
 vector<V>a(N*R),b(N*R),c(N/3);
 V floor1;floor1.fill(-int(Q));
 for(int m=1;m<=42;m++){
    int size=m<=D0?R:1;
    if(m<=D0){
       for(int k=0;k<R;k++)for(int x=1;x<M;x++)if(x%3)
          q[k*M+x]=(W(w[x]-h[x])*p[idx(k,x,0)]+W(h[x])*p[idx(k,x,1)])/w[x];
       if(m==D0)assert(*max_element(q.begin(),q.end())+m<=6076074264221LL);

    }
    // k is the count before step m in reverse order.
    for(int k=0;k<size;k++){
       for(int x=1;x<L;x++)if(x%3){
          int y=2*x%M,z=(2*x-1)/3%M;
          I t=w[x%M],r=y%3==1?3*h[z]:0;
          I pr=prob[x%M];
          auto weighted=[&](int j,int u,I a,int e){
             if(!a)return 0;
             I v=u?w[j]-h[j]:h[j],d=w[j];
             if(m>D0)return int(e>0?up(W(Q)*a*v,W(t)*d): -down(W(Q)*a*v,W(t)*d));
             int rem=(k+u)%R;
             I den=q[rem*M+j],num=p[idx(rem,j,1-u)];
             if(!den)return e>0?int(Q):0;
             I ratio=e>0?min(Q,up(W(Q)*v*(num+m-1),W(d)*den)):down(W(Q)*v*num,W(d)*(den+m));
             return int(e>0?up(W(ratio)*a,t):-down(W(ratio)*a,t));
          };
          a[k*N+x]={int(pr+(r>0)),-int(pr),weighted(z,1,r,1),weighted(z,1,r,-1),
              weighted(y,0,t-r,1),weighted(y,0,t-r,-1)};
       }
    }
    if(m<=D0)p.swap(q);
    for(int k=0;k<size;k++)for(int i=L;i<N;i++)a[k*N+i]=a[k*N+i%L];
    // Prepend the first m-1 steps, allowing all lifts after each mark.
    for(int step=1;step<m;step++){
       for(int k=0;k<size;k++){
          auto l=&a[k*N],r=&a[((k+1)%size)*N],o=&b[k*N];
          for(int i=0;i<N/3;i++)c[i]=combine(r[i],combine(r[i+N/3],r[i+2*N/3]));
          for(int x=1;x<N;x+=3){
             o[x]=l[2*x%N];
             o[x+1]=jump(l[(2*x+2)%N],c[(2*x+1)/3%(N/3)],prob[(x+1)%M]);
          }
       }
       a.swap(b);
    }
    vector<V>v(L,floor1);
    for(int x=1;x<N;x++)if(x%3)v[x%L]=combine(v[x%L],a[x]);
    vector<Row>rows(L);
    for(int i=1;i<L;i++)if(i%3){
       auto e=v[i];rows[i]={e[0],-e[1],0,0,e[2],-e[3],e[4],-e[5],0};
    }
    auto pts=prepare(88);add(rows,out,pts,42);
 }

 for(int x=0;x<L;x++){
    I v=x%3?up(W(out[x])*(1<<20),logTwo):0;
    assert(v>=0 && v<80LL*(1<<20));
    printf("%lld\n",v);
 }
}
