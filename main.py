import os,json,urllib.request as u
def C(r,f,d,e,k):
 a=r+k*d;b=f+k*e
 return a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
N=tuple(tuple((C(r,f,d,e,1),C(r,f,d,e,2))for d,e in((-1,-1),(-1,1),(1,-1),(1,1)))for i in range(32)for r,f in[(i>>2,(i&3)*2+((i>>2)&1))])
P=[ord(c)-33 for c in " )%)!!! \"&&#%(($'++(,//+0111!!! "]
K=[ord(c)-40 for c in '"(+%(.+%(.1+.41++14.+1.(%+.(%+("']
M=1e4
T={};L={};H={}
D=[0];U=25000
def E(b,B,w,W):
 s=t=0
 for m,Z,v in((b,P,100),(B,K,130),(w,P,-100),(W,K,-130)):
  while m:
   i=(m&-m).bit_length()-1;m&=m-1;s+=v+Z[31-i if v<0 else i];t+=v
 c=b.bit_count()+B.bit_count()+w.bit_count()+W.bit_count()
 return s+int(t*(24-c)/96)
def J(i,p,g,d,o,e,c,r,t):
 a=0
 for x in d:
  s,j=N[i][x]
  if j<0 or o>>j&1 or e>>s&1==0:continue
  a=1;y=c|(1<<s)
  if not g and r>>j&1:t.append((p+(j,),y,1))
  else:J(j,p+(j,),g,d,o&~(1<<s),e&~(1<<s),y,r,t)
 if not a and c:t.append((p,c,0))
 return a
def G(b,B,w,W,s):
 u=b|B if s==0 else w|W
 e=w|W if s==0 else b|B
 k=B if s==0 else W
 r=(15<<28)if s==0 else 15
 O=b|B|w|W
 o=[];q=[]
 m=u
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  g=(k>>i)&1
  d=(0,1,2,3)if g else((2,3)if s==0 else(0,1))
  J(i,(i,),g,d,O&~(1<<i),e,0,r,o)
  for x in d:
   j,_=N[i][x]
   if j>=0 and O>>j&1==0:q.append(((i,j),0,1 if not g and r>>j&1 else 0))
 return(o,1)if o else(q,0)
def A(b,B,w,W,s,mv):
 if s:b,B,w,W=w,W,b,B
 p,c,r=mv;a=p[0];z=p[-1]
 if B>>a&1:nB=B&~(1<<a)|1<<z;nb=b
 elif r:nB=B|1<<z;nb=b&~(1<<a)
 else:nb=b&~(1<<a)|1<<z;nB=B
 nw=w;nW=W;m=c
 while m:
  i=(m&-m).bit_length()-1;m&=m-1
  if w>>i&1:nw&=~(1<<i)
  else:nW&=~(1<<i)
 return(nw,nW,nb,nB)if s else(nb,nB,nw,nW)
def R(v,t,s,p):
 l=L.get(p,[])
 return sorted(v,key=lambda m:-((5000 if m[0]==t else 500 if m[0] in l else min(H.get((s,m[0]),0),200))+100*m[1].bit_count()+50*m[2]))
def S(b,B,w,W,s,d,a,be,q,p):
 D[0]+=1
 if D[0]>U:raise StopIteration()
 if q>=40:return 0
 v,c=G(b,B,w,W,s)
 if not v:return-M+p
 if p>=400:return 0
 if d<=0:return Q(b,B,w,W,s,a,be,q,p)
 k=(b,B,w,W,s,q)
 e=T.get(k);t=None
 if e and e[0]>=d:
  _,o,f,t=e
  if f==0:return o
  if f==1 and o>a:a=o
  if f==2 and o<be:be=o
  if a>=be:return o
 a0=a;bs=-M;bm=None
 for n,mv in enumerate(R(v,t,s,p)):
  nb,nB,nw,nW=A(b,B,w,W,s,mv)
  nq=0 if mv[1] else q+1
  if n==0:sc=-S(nb,nB,nw,nW,1-s,d-1,-be,-a,nq,p+1)
  else:
   sc=-S(nb,nB,nw,nW,1-s,d-1,-a-1,-a,nq,p+1)
   if a<sc<be:sc=-S(nb,nB,nw,nW,1-s,d-1,-be,-a,nq,p+1)
  if sc>bs:bs=sc;bm=mv[0]
  if sc>a:a=sc
  if a>=be:
   if not mv[1]:
    l=L.setdefault(p,[])
    if mv[0] not in l:l.insert(0,mv[0]);del l[2:]
    H[(s,mv[0])]=H.get((s,mv[0]),0)+d*d
   break
 T[k]=(d,bs,2 if bs<=a0 else(1 if bs>=be else 0),bm)
 return bs
def Q(b,B,w,W,s,a,be,q,p):
 D[0]+=1
 if D[0]>U:raise StopIteration()
 if q>=40:return 0
 t=E(b,B,w,W)*(1 if s==0 else-1)
 if t>=be:return be
 if t>a:a=t
 v,c=G(b,B,w,W,s)
 if not v:return-M+p
 if p>=400:return 0
 if not c:return a
 for mv in R(v,None,s,p):
  nb,nB,nw,nW=A(b,B,w,W,s,mv)
  sc=-Q(nb,nB,nw,nW,1-s,-be,-a,0,p+1)
  if sc>=be:return be
  if sc>a:a=sc
 return a
def Y(pa):
 return ''.join(chr(97+i%4*2+i//4%2)+str(i//4+1) for i in pa)
def F(b,B,w,W,s,q,p,ls):
 v,c=G(b,B,w,W,s)
 if len(v)==1:return Y(v[0][0])
 D[0]=0;T.clear();L.clear();H.clear()
 z=None
 for d in range(1,65):
  try:
   z2=None;be=-M
   for mv in R(v,z[0] if z else None,s,p):
    nb,nB,nw,nW=A(b,B,w,W,s,mv)
    nq=0 if mv[1] else q+1
    sc=-S(nb,nB,nw,nW,1-s,d-1,-M,-be,nq,p+1)
    if sc>be:be=sc;z2=mv
   z=z2
  except StopIteration:break
 mv=z or v[0]
 r=Y(mv[0])
 return r if r in ls else(ls[0] if ls else r)
def post(p,d={}):
 try:
  with u.urlopen(u.Request(U0+p,data=json.dumps(d).encode()),timeout=10)as r:return json.load(r)
 except Exception:return{}
U0=os.getenv('MAKEFUN_ENV_URL','')
while True:
 g=post('/game')
 if g.get('status')!='your_move':break

 bd,sd,qu=g['position'].split();sd=sd=='w';qu=int(qu);pl=g['plies']
 Z=[0]*4
 for i,ch in enumerate(bd):
  if ch!='.':Z['bBwW'.index(ch)]|=1<<i
 b,B,w,W=Z
 mv=F(b,B,w,W,sd,qu,pl,g['legal_moves'])
 post('/move',{'game':g.get('game'),'move':mv})
