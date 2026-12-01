import json,os,sys,urllib.request
E=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
F='abcdefgh'
NJ=[];PM=[];PK=[]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;NJ.append([])
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;g=f+df;s=a*4+g//2 if 0<=a<8 and 0<=g<8 else -1
  a=r+2*dr;g=f+2*df;NJ[-1].append((s,a*4+g//2 if 0<=a<8 and 0<=g<8 else -1))
 a=[0,0,2,4,7,11,16,0][r]
 PM.append(100+a+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+([0,0,8,0,4,0,8,0][f] if r==0 else 0))
 PK.append(124+3*min(f,7-f)+3*min(r,7-r))
NN=((),tuple(tuple(NJ[i][d] for d in(0,1)) for i in range(32)),tuple(NJ[i] for i in range(32)),tuple(tuple(NJ[i][d] for d in(2,3)) for i in range(32)),tuple(NJ[i] for i in range(32)))
MATE=10000
TT={};H=[0]*2048;K=[None]*64;N=[0];LIM=[16000]
class A(Exception):pass
def post(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(q) as x:return json.load(x)
def ev(b):
 s=0;m=0;n=0
 for i,v in enumerate(b):
  if v==1:s+=PM[i];m+=100;n+=1
  elif v==2:s+=PK[i];m+=130;n+=1
  elif v==3:s-=PM[31-i];m-=100;n+=1
  elif v==4:s-=PK[31-i];m-=130;n+=1
 return s+m*(24-n)//96
def jps(i,v,b,sd,pa,ca,out):
 any=False
 for t,l in NN[v][i]:
  if l>=0 and not b[l]:
   w=b[t]
   if w and(w-1)//2!=sd:
    any=True;b[t]=0;pa.append(l);ca.append(t)
    if v in(1,3)and(l>=28 if v==1 else l<4):out.append((tuple(pa),tuple(ca)))
    else:jps(l,v,b,sd,pa,ca,out)
    ca.pop();pa.pop();b[t]=w
 if not any and ca:out.append((tuple(pa),tuple(ca)))
def gen(b,sd):
 cp=[]
 for i,v in enumerate(b):
  if v and(v-1)//2==sd:jps(i,v,b,sd,[i],[],cp)
 if cp:return cp
 out=[]
 for i,v in enumerate(b):
  if v and(v-1)//2==sd:
   for t,l in NN[v][i]:
    if t>=0 and not b[t]:out.append(((i,t),()))
 return out
def do(b,mo):
 f=mo[0][0];t=mo[0][-1];v=b[f];b[f]=0;cs=tuple(b[c] for c in mo[1])
 for c in mo[1]:b[c]=0
 cr=v in(1,3)and(t>=28 if v==1 else t<4)
 b[t]=v+1 if cr else v
 return(v,cs,cr)
def undo(b,mo,u):
 v,cs,cr=u;f=mo[0][0];t=mo[0][-1];b[t]=0;b[f]=v
 for c,x in zip(mo[1],cs):b[c]=x
def srch(b,sd,d,al,be,ply,q):
 N[0]+=1
 if N[0]>LIM[0]:raise A
 if q>=40:return 0
 ms=gen(b,sd)
 if not ms:return-MATE+ply
 if d<=0 and not ms[0][1]:return ev(b) if sd==0 else-ev(b)
 key=(bytes(b),sd);e=TT.get(key);tm=None
 if e and e[0]>=d:
  s=e[1];s=s-ply if s>9000 else s+ply if s<-9000 else s
  if e[2]==0 or e[2]==1 and s>=be or e[2]==2 and s<=al:return s
  tm=e[3]
 def ok(mo):
  if mo==tm:return 999999
  if mo[1]:return 10000+sum(300 if b[c]%2==0 else 100 for c in mo[1])
  if K[ply]is not None and mo[0]==K[ply]:return 9000
  return H[sd*1024+mo[0][0]*32+mo[0][-1]]
 ms.sort(key=ok,reverse=True)
 a0=al;best=-MATE-1;bm=ms[0]
 for mo in ms:
  u=do(b,mo);v=-srch(b,1-sd,d-1,-be,-al,ply+1,0 if mo[1] else q+1);undo(b,mo,u)
  if v>best:best=v;bm=mo
  if v>al:al=v
  if al>=be:
   if not mo[1]:H[sd*1024+mo[0][0]*32+mo[0][-1]]+=d*d;K[ply]=mo[0]
   break
 fl=1 if best>=be else 2 if best<=a0 else 0
 s=best+ply if best>9000 else best-ply if best<-9000 else best
 TT[key]=(d,s,fl,bm)
 return best
def choose(b,sd,q,legal):
 if len(legal)==1:return legal[0]
 ms=[]
 for s in legal:
  pa=tuple((int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2));ca=[]
  for a,c in zip(pa,pa[1:]):
   for s,l in NJ[a]:
    if l==c:ca.append(s)
  ms.append((pa,tuple(ca)))
 N[0]=0;best=ms[0]
 for d in range(1,16):
  try:
   bb=None;bv=-MATE-1;al=-MATE-1
   for mo in ms:
    u=do(b,mo);v=-srch(b,1-sd,d-1,-MATE-1,-al,1,0 if mo[1] else q+1);undo(b,mo,u)
    if v>bv:bv=v;bb=mo
    if v>al:al=v
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except A:break
 t=''.join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in best[0])
 return t if t in legal else legal[0]
def board_of(p):
 t=p.split();return bytearray('.bBwW'.index(c) for c in t[0]),(t[1]=='w'),int(t[2])
def main():
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   b,sd,q=board_of(g['position'])
   g=post('/move',{'game':g['game'],'move':choose(b,sd,q,g['legal_moves'])})
if __name__=='__main__':main()
