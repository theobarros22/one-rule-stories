// The body is a volume and an arm is a thin stroke. With the hand near the middle of the body, the arm sank into it and left a
// stub at the shoulder and a loose forearm. Every point of the arm that would fall inside moves towards the camera until it is
// clear, so it stays in the same place on screen. An arm well behind the body stays behind.
struct Body{
 bool on=false;V hip,neck,across,front;F radius=0,depth=0,back=0;
 void set(V h,V k,V a,V f,F size,bool strong,bool round){
  on=true;hip=h;neck=k;across=a;front=f;
  radius=size*(round?(strong?.276f:.233f):.25f);
  depth=round?(strong?.83f:.757f):.02f;
  back=round?-.102f*size:.02f*size;
 }
 V clear(V p,F width)const{
  if(!on)return p;
  V up=neck-hip;F length=len(up);up=up*(1/max(1e-6f,length));
  F height=dot(p-hip,up)/max(1e-6f,length);
  F inside=sm(-.16f,-.04f,height)*(1-sm(.93f,1.06f,height));
  F side=dot(p-hip,across)/(radius+width);
  if(inside<=0||side*side>=1)return p;
  F at=dot(p-hip,front)-dot(up,front)*height*length,want=back+depth*radius*sqrtf(1-side*side)+width*1.25f;
  if(at>=want||at<back-radius*.85f)return p;
  V view=norm(eye-p);
  return p+view*((want-at)*inside/max(.35f,dot(view,front)));
 }
};
static Body body;
