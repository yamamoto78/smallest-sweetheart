import json,os,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
Q=["want to tell me more?","how did that go?","what happened next?","shall we talk about it?","what do you make of it?"]
W=re.compile(r"[^\W_]+")
def words(t):return W.findall(t)
def names(t):return[w for w in words(t)if w[0].isupper()and w!="I"]
def solve(d):
 n=d["name"];mw=M.get(d.get("mood"),"yay");h=d.get("history")or[];s=d.get("message")or""
 ms={w.lower()for w in words(s)if len(w)>2}
 rec=[]
 for l in h:
  if isinstance(l,str)and l.startswith("user: "):
   t=l[6:]
   if ms&{w.lower()for w in words(t)if len(w)>2}:
    for w in names(t):
     if w not in rec:rec.append(w)
 core=n+", "+mw+"!"
 if rec:core+=" i am thinking of "+" and ".join(rec)+"."
 r=core+" "+Q[(len(s)+len(h))%5]
 if len(r)>400:
  r=core
  if len(r)>400:r=n+", "+mw+"! "+" and ".join(rec)+"."
 rem=[]
 for w in dict.fromkeys(names(s)):
  if rem and len(rem[-1])+1+len(w)<=100:rem[-1]+=" "+w
  else:rem.append(w)
 return{"reply":r,"remember":rem[:10]}
def run(c):
 try:return solve(json.loads(c))
 except Exception:return{"reply":"hello, yay! want to tell me more?","remember":[]}
E=os.environ.get
i=E("MAKEFUN_INPUT_DIR","/input");o=E("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(o,exist_ok=True)
try:F=sorted(os.listdir(i))
except Exception:F=[]
for f in F:
 if f.endswith(".in"):
  try:c=open(os.path.join(i,f),encoding="utf-8").read()
  except Exception:c=""
  open(os.path.join(o,f[:-3]+".out"),"w",encoding="utf-8").write(json.dumps(run(c),ensure_ascii=False)+"\n")
