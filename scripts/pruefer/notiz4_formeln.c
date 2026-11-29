// Zu docs/phase8/NOTIZ_4_GEGENLESEN_FABLE.md Punkt 5. Bau: gcc -O2 -o notiz4_formeln notiz4_formeln.c ; Aufruf: ./notiz4_formeln 25
// Independent brute-force of Notiz 4 formulas (written from the note's text, lines 31-44 and 106-111)
#include <stdio.h>
#include <stdlib.h>
static long cdiv2(long x){ return (x>=0)? (x+1)/2 : -((-x)/2); }
static long mx(long a,long b){return a>b?a:b;}
static long mn(long a,long b){return a<b?a:b;}
int main(int argc,char**argv){
  int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101};
  int np= argc>1? atoi(argv[1]):15;
  for(int i=0;i<np;i++){ long p=primes[i], bl=(3*p+1)/2, best=1L<<60; long w[5]={0};
    for(long ha=0;ha<=p;ha++) for(long hb=ha;hb<=p;hb++)
     for(long U=0;U<=(ha?ha-1:0);U++) for(long V=0;V<=(hb?hb-1:0);V++){
      long uA=ha-U,uB=hb-V; long lo=mx(0,uA+uB-p), hi=mn(uA,uB);
      for(long t=lo;t<=hi;t++){
        long F=U+V+t; long S= t==0?0:mn(ha*hb,U*V+F);
        long e1=p*ha+(p-ha)*bl, e2=p*hb+(p-hb)*bl;
        long e3a=cdiv2(p*p+p*F+p*ha-S+(p-ha)*bl), e3b=cdiv2(p*p+p*F+p*hb-S+(p-hb)*bl);
        long e4=cdiv2(p*(ha+hb)+(2*p-ha-hb)*bl+ha*hb-S);
        long e6=p*p+p*mx(U,V);
        long e5a=cdiv2(p*(ha+hb)+(p-hb)*bl+ha*hb-S+(p-ha)*(p+uB-1));
        long e5b=cdiv2(p*(ha+hb)+(p-ha)*bl+ha*hb-S+(p-hb)*(p+uA-1));
        long m=mx(mx(mx(e1,e2),mx(e3a,e3b)),mx(mx(e4,e6),mx(e5a,e5b)));
        if(m<best){best=m;w[0]=ha;w[1]=hb;w[2]=U;w[3]=V;w[4]=t;}
      }}
    double a=91.0/68*p*p;
    printf("C1 p=%ld LB=%ld ratio=%.4f wit=(%ld,%ld,%ld,%ld,%ld) (LB-91/68p^2)/p=%.4f\n",p,best,(double)best/(p*p),w[0],w[1],w[2],w[3],w[4],(best-a)/p);
    fflush(stdout);
  }
  int sq[]={4,9,16,25,49,64,81,121,169}; int ns[]={2,3,4,5,7,8,9,11,13};
  for(int i=0;i<9;i++){ long q=sq[i],n=ns[i],best=1L<<60; long w[4]={0};
    for(long kA=0;kA<=q;kA++) for(long kB=kA;kB<=q;kB++)
      for(long hA=(kA?1:0);hA<=kA;hA++) for(long hB=(kB?1:0);hB<=kB;hB++){
        long c1X=(q-kA)*n, c2X=mx((q-kB)*n+(hA-1)*kB,(hA-1)*q), eX=mx(c1X,cdiv2(c1X+c2X));
        long c1Y=(q-kB)*n, c2Y=mx((q-kA)*n+(hB-1)*kA,(hB-1)*q), eY=mx(c1Y,cdiv2(c1Y+c2Y));
        long E=mx(mx(eX,eY),mx((kA-hA)*q,(kB-hB)*q));
        if(E<best){best=E;w[0]=kA;w[1]=kB;w[2]=hA;w[3]=hB;}
      }
    printf("C2 q=%ld LB=%ld E=%ld (E-qn)/q=%.4f wit=(%ld,%ld,%ld,%ld) target=%.3f ok=%d\n",q,q*q+best,best,(double)(best-q*n)/q,w[0],w[1],w[2],w[3],q*q+q*n-1.125*q, (q*q+best)>=q*q+q*n-1.125*q);
  }
  return 0; }
