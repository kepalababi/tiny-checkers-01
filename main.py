import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
F="abcdefgh"
def nm(s):
 r=s>>2;return F[(s&3)*2+(r&1)]+str(r+1)
NB=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);NB.append(tuple((r+d)*4+((f+e)>>1)if 0<=r+d<8 and 0<=f+e<8 else-1 for d,e in((1,-1),(1,1),(-1,-1),(-1,1))))
AJ=[0]*32
for s in range(32):
 for u in NB[s]:
  if u>=0:AJ[s]|=1<<u
PA=[4,1,2,4,6,9,13,0];PC=[-1,0,1,2,2,1,0,-1];PM=[];PW=[];PK=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);PM.append(PA[r]+PC[f]);PW.append(PA[7-r]+PC[f]);PK.append(2 if 2<=r<=5 and 2<=f<=5 else 0)
def B(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def ev(a,b,c,d,t):
 v=0
 for s in B(a):v+=100+PM[s]
 for s in B(b):v+=300+PK[s]
 for s in B(c):v-=100+PW[s]
 for s in B(d):v-=300+PK[s]
 return(v if t==0 else-v)+3
def J(s,g,M,K,m,k,t,p,C,o):
 x=M|K|m|k;f=0
 for q in range(4)if g else((0,1)if t==0 else(2,3)):
  u=NB[s][q]
  if u>=0 and(m|k)>>u&1:
   l=NB[u][q]
   if l>=0 and not x>>l&1:
    if g:K2=(K&~(1<<s))|(1<<l);M2=M
    else:M2=(M&~(1<<s))|(1<<l);K2=K
    m2=m&~(1<<u);k2=k&~(1<<u)
    if(not g)and((l>=28)if t==0 else(l<4)):o.append((p+(l,),C|(1<<u),1))
    else:J(l,g,M2,K2,m2,k2,t,p+(l,),C|(1<<u),o)
    f=1
 if not f and len(p)>1:o.append((p,C,0))
def gen(a,b,c,d,t):
 if t==0:M,K,m,k=a,b,c,d
 else:M,K,m,k=c,d,a,b
 o=[]
 for s in B(M|K):
  if(m|k)&AJ[s]:J(s,(K>>s)&1,M,K,m,k,t,(s,),0,o)
 if o:return o
 x=M|K|m|k;ds=(0,1)if t==0 else(2,3)
 for s in B(M):
  for q in ds:
   u=NB[s][q]
   if u>=0 and not x>>u&1:o.append(((s,u),0,1 if(u>=28 if t==0 else u<4)else 0))
 for s in B(K):
  for q in range(4):
   u=NB[s][q]
   if u>=0 and not x>>u&1:o.append(((s,u),0,0))
 return o
def ap(a,b,c,d,t,v):
 p,C,cr=v;s,e=p[0],p[-1]
 if t==0:
  if cr:a&=~(1<<s);b|=(1<<e)
  elif(b>>s)&1:b=(b&~(1<<s))|(1<<e)
  else:a=(a&~(1<<s))|(1<<e)
  return a,b,c&~C,d&~C,1
 if cr:c&=~(1<<s);d|=(1<<e)
 elif(d>>s)&1:d=(d&~(1<<s))|(1<<e)
 else:c=(c&~(1<<s))|(1<<e)
 return a&~C,b&~C,c,d,0
TT={}
ND=[0];LM=[0];KL=[0]*64
class X(Exception):pass
def neg(a,b,c,d,t,dep,al,be,pl,qp):
 ND[0]+=1
 if ND[0]>LM[0]:raise X
 if qp>=40:return 0
 ms=gen(a,b,c,d,t)
 if not ms:return-9999+pl
 if dep<=0 and not ms[0][1]:return ev(a,b,c,d,t)+2*len(ms)
 k=(a,b,c,d,t);e=TT.get(k);bm=None
 if e:
  bm=e[3]
  if e[0]>=dep:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>=be:return e[2]
   if e[1]==2 and e[2]<=al:return e[2]
 PT=PM if t==0 else PW
 ms.sort(key=lambda v:(v[1].bit_count(),PT[v[0][-1]]),reverse=True)
 if bm and bm in ms:ms.remove(bm);ms.insert(0,bm)
 kl=KL[pl]if pl<64 else 0
 if kl and kl in ms and kl!=bm:ms.remove(kl);ms.insert(1 if bm else 0,kl)
 bs=-99999;oa=al;nd=dep-1 if dep>0 else 0
 for mv in ms:
  h=ap(a,b,c,d,t,mv)
  s=-neg(*h,nd,-be,-al,pl+1,0 if mv[1] else qp+1)
  if s>bs:bs=s;bm=mv
  if s>al:al=s
  if al>=be:
   if not mv[1] and pl<64:KL[pl]=mv
   break
 fl=2 if bs<=oa else 1 if bs>=be else 0
 if len(TT)>9e4:TT.clear()
 TT[k]=(dep,fl,bs,bm)
 return bs
def ch(a,b,c,d,t,qp,lg):
 ND[0]=0;best=lg[0][0]
 for dep in range(1,30):
  try:
   r=[]
   for s,mv in lg:
    h=ap(a,b,c,d,t,mv)
    v=-neg(h[0],h[1],h[2],h[3],h[4],dep-1,-99999,99999,1,0 if mv[1] else qp+1)
    r.append((v,s,mv))
   r.sort(key=lambda z:-z[0]);best=r[0][1];lg=[(s,mv)for _,s,mv in r]
  except X:break
 return best
def ps(p):
 q=p.split();s=q[0];a=b=c=d=0
 for i,ch in enumerate(s):
  if ch=='b':a|=1<<i
  elif ch=='B':b|=1<<i
  elif ch=='w':c|=1<<i
  elif ch=='W':d|=1<<i
 return a,b,c,d,0 if q[1]=='b' else 1,int(q[2])
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   a,b,c,d,t,qp=ps(g["position"])
   n=bin(a|b|c|d).count("1")
   LM[0]=12e3 if n>=20 else 16e3 if n>=12 else 24e3 if n>=8 else 32e3
   lg=[("".join(nm(s)for s in mv[0]),mv)for mv in gen(a,b,c,d,t)]
   mv=ch(a,b,c,d,t,qp,lg)
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":mv})
