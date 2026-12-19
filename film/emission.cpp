
#include <cmath>
#include <algorithm>
using namespace std;
extern "C" void acum(float *out,float *grid,int n,int m,int W,int H,float t,float yaw,float tilt,float mag){
 float ca=cosf(yaw),sa=sinf(yaw),ce=cosf(tilt),se=sinf(tilt);
 for(int i=0;i<n;i++){
  float ph=i*6.283185307f/n;
  for(int j=0;j<m;j++){
   auto r=grid+(i*m+j)*6;
   float th=j*6.283185307f/m;
   float b=th-.864f*ph+.021f*sinf(ph*5+th*3+t*6.2832f)+t*6.2831853f;
   
   float u=0.5f+0.5f*sinf(5*th-4*ph+6.2831853f*t+.51f*sinf(5*ph-2*th));
   float v=0.5f+0.5f*sinf(13*th-11*ph+6.2831853f*t*2+.7f*sinf(6*th-5*ph));
   float w=0.5f+0.5f*sinf(33*th-28*ph+t*18.849556f+1.8f*sinf(7*th-6*ph+t*6.2832f));
   float weight=(.85f+.18f*cosf(5*ph-3*th))*(.40f+u*u*.84f+v*v*.51f+w*w*w*.50f);
   float r0=.93f+.028f*(v-.5f)+.06f*(u-.5f)+.01f*w;
   float a0=ca*r[0]+sa*r[1],a1=ca*r[3]+sa*r[4];
   float x0=ca*r[1]-sa*r[0],x1=ca*r[4]-sa*r[3];
   for(int k=0;k<15;k++){
    float d=k<10?r0+.023f*(k-4.5f):.15f*(k-9);
    float x=x0+d*x1,y=a0+d*a1,z=r[2]+d*r[5]+.3f;
    float f=W*mag/(31.4f-ce*y-se*z);
    float sx=W*.5f+f*x,sy=H*.5f+f*(se*y-ce*z);
    int ix=int(sx),iy=int(sy);
    if(ix<0 || iy<0||ix>=W-1||iy>=H-1)continue;
    float p=sx-ix,q=sy-iy,amp=weight*f*f*.000035f;
    float kk=k-4.5f;
    float m1=k<10?expf(-.095f*kk*kk)*amp:.036f*amp;
    float m2=k<10?expf(-.23f*(kk-1.5f)*(kk-1.5f))*amp*(1.3f-u):.005f*amp;
    for(int h=0;h<2;h++){
      auto res=out+(iy*W+ix)*2+h;float A=(h?m2:m1);
      res[0]+=A*(1-p)*(1-q);res[2]+=A*p*(1-q);
      res[2*W]+=A*(1-p)*q;res[2*W+2]+=A*p*q;
    }
   }
  }
 }
}
