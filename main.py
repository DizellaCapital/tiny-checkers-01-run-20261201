import os,json,http.client as h
ST=[];JP=[]
for s in range(32):
 r=s//4;f=2*(s%4)+(r&1);a=[];b=[]
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+d;y=f+e;a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1);x=r+2*d;y=f+2*e;b.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 ST.append(tuple(a));JP.append(tuple(b))
DR=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
VL=(0,100,170,100,170)
PM=[5*(s//4)+8*(s<4)+2*(0<s%4<3) for s in range(32)]
PK=[8-int(abs(2*(s%4)+(s//4&1)-3.5)+abs(s//4-3.5)) for s in range(32)]
KY=lambda m:-sum(VL[x[1]] for x in m[1])
def cr(p,l):return 2 if p==1 and l//4==7 else 4 if p==3 and l//4==0 else p
def ev(b):
 s=0;n=0;mb=0;mw=0
 for i,p in enumerate(b):
  if p:
   n+=1;s+=(1,-1)[p>2]*(VL[p]+(PM[i],PK[i],PM[31-i],PK[i])[p-1])
   for d in DR[p]:
    t=ST[i][d]
    if t>=0 and b[t]==0:mb+=p<3;mw+=p>2
 return s+s*(24-n)//48+(mb-mw)*3
def jm(b,s,p,a,c,o,w):
 f=0
 for d in DR[p]:
  t=ST[s][d];l=JP[s][d]
  if t>=0 and l>=0 and b[l]==0 and (q:=b[t]) and (q<3)!=(w==0):
   b[t]=0;b[s]=0;g=cr(p,l)
   b[l]=g;a.append(l);c.append((t,q));f=1
   if g!=p:o.append((tuple(a),tuple(c)))
   else:jm(b,l,g,a,c,o,w)
   a.pop();c.pop();b[l]=0;b[t]=q;b[s]=p
 if not f and len(a)>1:o.append((tuple(a),tuple(c)))
def jc(b,w):
 o=[]
 for s,p in enumerate(b):
  if p and (p<3)==(w==0):jm(b,s,p,[s],[],o,w)
 return o
def gn(b,w):
 o=jc(b,w)
 if o:return o
 for s,p in enumerate(b):
  if p and (p<3)==(w==0):
   for d in DR[p]:
    t=ST[s][d]
    if t>=0 and b[t]==0:o.append(((s,t),()))
 return o
def do(b,v):
 a,c=v;p=b[a[0]]
 for q in c:b[q[0]]=0
 b[a[0]]=0;e=a[-1];b[e]=cr(p,e)
 return p
def un(b,v,p):
 a,c=v;b[a[-1]]=0;b[a[0]]=p
 for q in c:b[q[0]]=q[1]
TT={};KL=[(0,0)]*16;ND=[0];CP=16000
A=Exception
MT=10000
def ck(nc):
 ND[0]+=1
 if ND[0]>CP:raise A
 return nc>=40
def om(mv,f,pl):
 c=[];q=[]
 for m in mv:
  if m==f:continue
  (c if m[1] else q).append(m)
 if len(c)>1:c.sort(key=KY)
 for x in KL[pl][::-1]:
  if x in q:q.remove(x);q.insert(0,x)
 return [f]+c+q
def qs(b,w,a,be,pl,nc):
 if ck(nc):return 0
 o=gn(b,w)
 if not o:return -MT+pl
 v=ev(b)
 if w:v=-v
 if v>=be:return v
 if v>a:a=v
 o=[m for m in o if m[1]];o.sort(key=KY)
 for m in o:
  p=do(b,m);v=-qs(b,1-w,-be,-a,pl+1,0);un(b,m,p)
  if v>a:a=v
  if a>=be:return a
 return a
def sr(b,w,d,a,be,pl,nc):
 if ck(nc):return 0
 k=(bytes(b),w);e=TT.get(k)
 if e and e[0]>=d and (e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=a):return e[2]
 if d<=0:return qs(b,w,a,be,pl,nc)
 mv=gn(b,w)
 if not mv:return -MT+pl
 bm=e[3] if e else mv[0];a0=a;bs=-MT;cm=None
 for m in om(mv,bm,pl):
  p=do(b,m);v=-sr(b,1-w,d-1,-be,-a,pl+1,0 if m[1] else nc+1);un(b,m,p)
  if v>bs:bs=v;cm=m
  if v>a:a=v
  if a>=be:
   if not m[1] and KL[pl][0]!=m:KL[pl]=(m,KL[pl][0])
   TT[k]=(d,1,bs,cm);return bs
 TT[k]=(d,0 if bs>a0 else 2,bs,cm)
 return bs
def rt(b,w,nc):
 mv=gn(b,w)
 if len(mv)<2:return mv[0] if mv else None
 ND[0]=0;bm=mv[0];ob=list(b)
 for d in range(1,13):
  try:
   a=-MT-1;cu=bm
   for m in om(mv,bm,0):
    p=do(b,m);v=-sr(b,1-w,d-1,-MT-1,-a,1,0 if m[1] else nc+1);un(b,m,p)
    if v>a:a=v;cu=m
   bm=cu
  except A:b[:]=ob;break
 return bm
U=os.getenv('MAKEFUN_ENV_URL','http://store:8080').split('//')[1].split(':')
def cc():return h.HTTPConnection(U[0],int((U+['80'])[1]),timeout=9)
cn=cc()
def ps(p,o):
 global cn
 for _ in range(2):
  try:
   cn.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
   return json.loads(cn.getresponse().read())
  except Exception:cn=cc()
 raise IOError
def nm(i):return chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
def main():
 while 1:
  st=ps('/game',{})
  if st.get('status')=='done':return
  while st.get('status')=='your_move':
   q=st['position'].split(' ')
   b=['.bBwW'.find(c) for c in q[0]];w=0 if q[1]=='b' else 1;nc=int(q[2]);lm=st.get('legal_moves') or []
   try:m=rt(b,w,nc)
   except Exception:m=None
   s=''.join(nm(i) for i in m[0]) if m else None
   if not s or (lm and s not in lm):s=lm[0] if lm else None
   if not s:return
   st=ps('/move',{'game':st['game'],'move':s})
main()
