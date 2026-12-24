// Skeleton drawing for the Studio 62 cast (stickman-video-director, MIT). See THIRD_PARTY.md.
// Python solves the skeleton (fixed bone lengths, two-bone IK, feet locked to the ground); this file only
// DRAWS it with the renderer's own primitives (penJoint, sprite, tailored, Expression).
// New faces: "sad", "worried", "crying".

static bool sadFace(const string& f){return f=="sad"||f=="worried"||f=="crying";}

struct SadExpression: Expression {
  using Expression::Expression;
  // Heavy brows with the inner end raised, open eye, low pupil and an upper lid that droops outward:
  // reads as sad from a distance (the stock "doubt" face raises only one brow).
  void sadEyes(const string& mood,F open,F look,F down,F skew){
    bool crying=mood=="crying",worried=mood=="worried";
    F k=worried?14.f:crying?13.f:12.f;
    for(int s:{-1,1}){
      F cx=s*34.f;
      F lift=(crying?-44.f:worried?-56.f:-52.f)-s*skew*.5f;
      mark(cx-.9f*s,lift,23.f,6.6f,-2.2f,s*k,.62f);
      F op=sat(open)*(worried?.92f:.78f);
      if(crying||op<.12f){
        mark(cx,4.f,20.f,4.8f,5.5f,s*-4.5f,-.9f);
        if(crying){
          // tears are drawn ON the face, so they follow the head at any angle and shot size
          for(int g=0;g<2;g++){
            F f=fmodf(timeS*.55f+g*.5f+(s>0?.27f:0.f),1.f);
            F y=12.f+f*46.f,w=4.2f+1.3f*f;
            mark(cx+s*(6.f-4.f*f),y,w,w*1.35f,0,0,0,0x7fd0ffu,.0074f);
            mark(cx+s*(6.f-4.f*f)-1.2f,y-1.6f,w*.35f,w*.45f,0,0,0,0xe8f8ffu,.0078f);
          }
          mark(cx+s*5.f,22.f,2.2f,10.f,0,0,.3f,0xa9e1ffu,.0070f);
        }
        continue;
      }
      F rx=27.5f,ry=31.f*op;
      mark(cx,0,rx,ry,0,.32f,0);
      mark(cx,0,rx-4.75f,max(.01f,ry-5.2f),0,.32f,0,0xfffdfc,.0062f);
      F ax=look*10.f,ay=(down*8.f+6.f)*op,rad=min(8.4f,max(.1f,ry-4.6f-fabsf(ay)));
      mark(cx+ax,ay,8.4f,rad,0,0,0,ink,.0081f);
      // heavy upper lid, lower at the outer corner
      mark(cx,-ry*.62f,rx+1.5f,5.2f,-3.f,s*7.f,.5f,ink,.0086f);
    }
  }
  void sadMouth(const string& mood,F jaw,F slip){
    F x=2.1f+slip;
    if(mood=="sad") mark(x,51.f,17.f,4.6f,-8.f,0,.85f);
    else if(mood=="worried"){ F h=7.5f+4.f*jaw; mark(x,53.f,13.f+2.f*jaw,h,-5.f,0,.15f); mark(x,53.f+h*.4f,6.f,h*.3f,-1.f,0,.5f,0xc64854,.0066f);}
    else{ // crying: open arched mouth with the tongue below
      F h=11.f+3.f*jaw;
      mark(x,54.f,23.f,h,-8.5f,0,.2f);
      mark(x,52.f+h*.45f,10.f,h*.32f,-2.f,0,.5f,0xc64854,.0066f);
    }
  }
};

// fay's head: adapted from gardenerHead in straw.h (stickman-video-director, MIT) with the sad faces added.
// For every other face it draws the same as the original.
void fayHead(V skull,V R,V U,V N,F size,F yaw,F pitch,F phase,string face,F look,F gazeY){
 F t=freePose?0:timeS;
 V H=skull-N*(.111*size);
 F r=.343f;
 V side=R*cosf(yaw)-N*sinf(yaw),front=N*cosf(yaw)+R*sinf(yaw);
 V B=front*cosf(pitch)+U*sinf(pitch),A=U*cosf(pitch)-front*sinf(pitch);
 auto pos=[&](F q,F h,F width){
  return H+size*(A*h+(B*cosf(q)+side*sinf(q))*width);
 };
 const int S=64;
 auto head=[&](int i,int j){
   F a=2*piA*i/S,b=piA*(j/32.f-.5f);
   V n=(R*cosf(a)+N*sinf(a))*cosf(b)+U*sinf(b);
   verts.push_back({H+n*(size*r),n,0xb0fffdf7u,2,0,0});
 };
 for(int j=0;j<32;j++)for(int i=0;i<S;i++){
   head(i,j);head(i+1,j);head(i+1,j+1);head(i,j);head(i+1,j+1);head(i,j+1);
 }
 if(face!="strain")inkShell("cast_blush",H,side,A,B,size,0,0,.001f,-.008,0,.91,.94,r,0);
  if(sadFace(face)){
   // sad faces on the same head geometry
   SadExpression farmer(H,side,A,B,size,r);
   F lids=freeBlink;
   farmer.sadEyes(face,1-lids,std::clamp(look,-1.f,1.f),gazeY,3*look);
   farmer.sadMouth(face,.5f+.5f*sinf(timeS*9.f),0);
  }else{
 Expression farmer(H,side,A,B,size,r);
 F greet=hit(3.25,3.62,4.16),settle=hit(3.81,4.06,4.41);
 F lids=freePose?freeBlink:shut(t,3.238,.047)+shut(t,4.109,.06)+shut(t,10.129,.063)+shut(t,11.134,.054)+shut(t,12.458,.046);
 F recoil=hit(10.154,10.285,10.542);
 F glance=.75*hit(3.196,3.345,3.69)+1.36*hit(10.245,10.385,10.737)-.48*hit(12.19,12.271,12.456);
 F brow=hit(3.067,3.251,3.466)+hit(3.704,3.931,4.234)+recoil;
 string gaze=t>3.618&&t<4.201&&face!="tip"?"sly":face;
 if(t>4.097&&t<4.196)gaze="sly";
 farmer.eyes(gaze,1-lids,std::clamp(look+glance,-1.f,1.f),gazeY,7*brow+2*greet,5*settle+2*greet,recoil,34+5.7f*(1-sm(.39f,.715f,abs(yaw))));
 farmer.mouth(t>=10.095&&t<10.218?"strain":face,.19+.72*greet+.28*settle,.38+recoil*.62,4*greet-4*settle);
  }
 // Overlapping locks taper round the crown. The bun rides behind the ear line.
 F bob=.037f*phase+.043f*hit(10.15,10.48,10.78)-.038f*hit(9.64,9.93,10.23);
 auto hair=[&](F q,F u){
   F h=.306+.012*cosf(q*5+.27)+.011*sinf(8*q+.45)-.405*sm(.66,-.51,cosf(q));
   h-=.053*expf(-sq((cosf(q)-.53f)/.134f));
   // Close the hair at the crown, including the part exposed during the salute.
   h=h+(.351f-h)*u;
   return pos(q,h,sqrtf(max(0.f,.351f*.351f-h*h))+.005f*sinf(q*13)*(1.f-u));
 };
 for(int i=0;i<S;i++){
   F a=2*piA*i/S,b=2*piA*(i+1)/S;
   for(int j=0;j<7;j++){
    F v=j/7.f,w=(j+1)/7.f;
    quad(hair(a,v),hair(b,v),hair(b,w),hair(a,w),{i%7==3?0x97401d:0x9f4a28,2});
    if(i%5==1&&j>0&&j<6)line(hair(a,v),hair(a,w),.004*size,{0xc96b2d,2});
   }
   line(hair(a,0),hair(b,0),.007*size,ink);
 }
 V tie=pos(piA+.262f,.036+bob,.349f);
 orb(tie,.079*size,{0xc3382b,2});
 V knot=pos(piA+.273f,.031+bob,.408f);
 orb(knot,.126*size,ink);
 orb(knot+N*(.015*size),.12*size,{0x873a22,2});
 for(int j=0;j<3;++j){
  F h=(j-1)*.047f;
  bow(knot+(R*(-.074)+U*h+N*.068)*size,knot+(R*.012+U*(h+.059)+N*.152)*size,knot+(R*.074+U*(h-.001)+N*.061)*size,.004*size,{0xe48436,2},9,.79);
 }
 auto straw=[&](F q,F h,F w){return hatPoint(H,side,front,U,size,phase,pitch,q,h,w);};
 auto brim=[&](F q,F v){return hatRim(H,side,front,U,size,phase,pitch,q,v);};
 auto band=[&](F q,F v){return straw(q,.241f+.062f*v,.313f-.011f*v);};
 for(int i=0;i<S;i++){
  F a=2*piA*i/S,b=2*piA*(i+1)/S;
  for(int j=0;j<4;++j){
   F v=j*.25,w=v+.25;
   quad(brim(a,v),brim(b,v),brim(b,w),brim(a,w),{j==3?0xf6bf4c:0xffda67,2});
  }
  line(brim(a,.71),brim(b,.71),.0035*size,{0xca8028,2});
  line(brim(a,1),brim(b,1),.009*size,ink);
  if(i%3==1)line(brim(a,.8),brim(a,1),.003*size,{0x995620,2});
  for(int j=0;j<7;j++){
   const F h[]={.216,.306,.375,.402,.427,.443,.449,.452},w[]={.31,.293,.268,.252,.211,.184,.11,0};
   quad(straw(a,h[j],w[j]),straw(b,h[j],w[j]),straw(b,h[j+1],w[j+1]),straw(a,h[j+1],w[j+1]),{0xffcf58,2});
   if(j>0 && j<5 && i%3==0)line(straw(a,h[j],w[j]),straw(a,h[j+1],w[j+1]),.004*size,{0xffef97,2});
   if(j>0 && j<6 && i%4!=0)line(straw(a,h[j],w[j]),straw(b,h[j],w[j]),.0027*size,{0xd58234,2});
  }
  quad(band(a,0),band(b,0),band(b,1),band(a,1),{0xd6412c,2});
  line(band(a,0),band(b,0),.005*size,ink);line(band(a,1),band(b,1),.005*size,ink);
  if(i%2==0)line(band(a,.37),band(b,.37),.003*size,{0xffac53,2});
 }
 F nod=hatNod(t,phase);
 F az=.894f+.06f*nod;
 V bud=straw(az,.316f,.347f);
 V flowerX=norm(straw(az+.076f,.316f,.347f)-straw(az-.076f,.316f,.347f));
 V up=norm(straw(az,.37f,.347f)-straw(az,.268f,.347f));
 V flowerN=norm(cr(flowerX,up));
 for(int j=0;j<5;j++){
   F q=piA*2*j/5+.475+nod*1.6;
   V pp=bud+size*(flowerX*cosf(q)+up*sinf(q))*.052;
   orb(pp,.039*size,ink);
   orb(pp-flowerN*(.008*size),.036*size,{0xf2cd9c,2});
   orb(pp+flowerN*(.009*size),.037*size,{0xfffdf1,2});
 }
 orb(bud-flowerN*(.019*size),.031*size,{0x968e30,2});
 orb(bud+flowerN*(.018*size),.036*size,ink);orb(bud+flowerN*(.028*size),.032*size,{0xff9d25,2});
}

// p (54 floats): 16 world-space XYZ points + 6 scalars
//  0 hips 1 neck 2/3 hip L/R 4/5 knee L/R 6/7 ankle L/R 8/9 toe L/R
//  10/11 shoulder L/R 12/13 elbow L/R 14/15 hand L/R | 48 size 49 look 50 gaze 51 blink 52 tilt 53 turn (head and chest; look moves the eyes)
PUB void rigShot(int role,const char* faceC,float* p){
  static const char* names[]={"fay","kit","bruno","edd","ivy"};
  if(role<0||role>4)return;
  string who=names[role],face=faceC;
  // free pose: turns off the renderer's built-in demo timeline (brows, "sly", fixed blinks), as castShot does
  struct FreePose{FreePose(F b){freePose=true;freeBlink=b;}~FreePose(){freePose=false;}} freePoseGuard(p[51]);
  auto P=[&](int i){return V{p[3*i],p[3*i+1],p[3*i+2]};};
  F size=p[48],look=p[49],gazeY=p[50],blink=p[51],tilt=p[52],turn=p[53];
  bool girl=who=="fay",strong=who=="bruno",kit=who=="kit";
  V u=horizon(),n=cr(u,Z);
  V hip=P(0),neck=P(1);
  V up=neck-hip;
  F lean=atan2f(dot(up,u),dot(up,Z));
  V axis=u*cosf(lean)-Z*sinf(lean);
  F w=(strong?.022f:girl?.0153f:.019f)*size;
  // Legs: two fixed-length bones; the foot points where Python says.
  for(int k=0;k<2;k++){
    F side=k?1.f:-1.f;
    V h=P(2+k),knee=P(4+k),ank=P(6+k),tip=P(8+k);
    penJoint(h,knee,ank,w,ink,u*side,.53f,side);
    line(ank,tip,w,ink);orb(tip,w,ink);
  }
  F chest=turn*.282f,pelvis=turn*.133f;
  if(girl||kit||strong)tailored(who,hip,neck,axis,n,size,chest,pelvis);
  else sprite("cast_"+who+"body",lerp(hip,neck,.48f)+n*(.018f*size),u,Z,(strong?1.003f:.862f)*size,(girl?.843f:.809f)*size,-lean);
  // Arms: shoulder, elbow and hand arrive already solved.
  body.set(hip,neck,axis,n,size,strong,girl||kit||strong);
  for(int k=0;k<2;k++){
    F side=k?1.f:-1.f;
    penJoint(P(10+k),P(12+k),P(14+k),w,ink,u*side,.97f,side*2);
    orb(body.clear(P(14+k),w*1.57f),w*1.57f,ink);
  }
  body.on=false;
  // Head: same attachment as hero(), starting from the neck.
  F angle=-lean*.59f+tilt;
  V head=neck+size*(Z*(.288f*cosf(lean*.81f))+u*(.30f*sinf(lean*.81f)));
  V R=u*cosf(angle)+Z*sinf(angle),U=Z*cosf(angle)-u*sinf(angle),H=head+n*(.105f*size);
  F yaw=turn*(girl?.57f:kit?.72f:strong?.55f:.441f);
  F pitch=-(kit?.112f:.244f)*gazeY;
  V N=norm(eye-H);
  R=norm(R-N*dot(R,N));U=cr(N,R);
  F hs=(girl?.972f:strong?.918f:1.01f)*size;
  if(girl){fayHead(H,R,U,N,hs,yaw,pitch,0,face,look,gazeY);return;}
  V base=H-R*(.009f*hs*sinf(yaw));
  sprite("cast_"+who+"head",base,R,U,hs,hs,0,.5,.55);
  if(kit){
    F az=yaw+.075f;
    sprite("cast_brooch",base+hs*(R*(.309f*sinf(az))+U*(.223f-.04f*sq(sinf(az)))+N*.022f),R,U,hs*cosf(az),hs,-az*.23f,.525,.3375);
  }
  if(sadFace(face)){
    SadExpression t(H,R,U,N,hs,.321f,yaw,pitch,.158f);
    F jaw=.5f+.5f*sinf(timeS*9.f);
    t.sadEyes(face,1.f-blink,look,gazeY,3*look);
    t.sadMouth(face,jaw,2.91f*look);
  }else{
    Expression crowd(H,R,U,N,hs,.321f,yaw,pitch,.158f);
    F joy=face=="laugh"?.51f+.48f*sinf(22*timeS+hip.x):0.f;
    crowd.eyes(face,1.f-blink,look,gazeY,joy*6,3*look,0);
    crowd.mouth(face,.52f+.4f*joy,.172f+.81f*joy,2.91f*look);
  }
  if(strong)inkShell("cast_mustache",H,R,U,N,hs,yaw,pitch,.014f,-.016,.037,.851,.86);
}
