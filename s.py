import sys,json,re,time
G=["Hi %s","Hey %s","Hello %s","Hi there %s"]
M={"happy":"it's lovely you're feeling happy today","sad":"I'm sorry you're feeling sad, I'm here for you","tired":"feeling tired is tough, please rest up","stressed":"feeling stressed is hard, let's breathe easy","excited":"feeling excited is wonderful, tell me more"}
Q=["What's on your mind?","Want to tell me more?","How can I help today?","I'm all ears, go on."]
P=[r"my (?:favou?rite )?(dog|cat|pet|bird|food|car|job|book|song|movie|game|team|school|friend|sister|brother|mom|mum|dad) (?:is|called|named) ([A-Za-z]+)",r"(?:I have a|I have an|I've got a) (\w+) (?:named|called) ([A-Za-z]+)",r"(?:I love|I like) ([A-Za-z]+)"]
def fx(t):
 o=[]
 for a,b in re.findall(P[0],t,re.I):o.append((a.lower(),b))
 for a,b in re.findall(P[1],t,re.I):o.append((a.lower(),b))
 for a in re.findall(P[2],t,re.I):o.append(("likes",a))
 return o
b=int(time.time())%9
n=0
for l in sys.stdin:
 n+=1
 try:
  d=json.loads(l)
  nm=d.get("name")or d.get("user")or d.get("user_name")or"friend"
  mo=str(d.get("mood")or d.get("feeling")or"").lower()
  h=d.get("history")or d.get("turns")or d.get("conversation")or[]
  ms=str(d.get("message")or d.get("text")or d.get("new_message")or d.get("input")or"")
  hs=""
  if isinstance(h,str):hs=h
  else:
   for t in h:
    if isinstance(t,dict):
     for v in t.values():
      if isinstance(v,str):hs+=" "+v
    elif isinstance(t,str):hs+=" "+t
  for f in d.get("facts")or d.get("memory")or[]:
   if isinstance(f,str):hs+=" "+f
  hf=fx(hs);nf=fx(ms)
  i=(n+b+len(h if isinstance(h,list) else[]))%4
  ml=M.get(mo)or("thanks for telling me you feel "+mo if mo else"thanks for sharing your feelings")
  r=(G[i]%nm)+", "+ml+"."
  if hf:
   k,v=hf[-1]
   r+=" "+("Had any %s lately?"%v if k in("likes","food")else"How's %s doing?"%v)
  r+=" "+Q[(i+1)%4]
  o={"reply":r}
  if nf:o["facts"]=["%s is %s"%f if f[0]!="likes"else"likes %s"%f[1]for f in nf]
  print(json.dumps(o),flush=True)
 except Exception:
  print(json.dumps({"reply":"Hi there! I'm here for you, tell me more."}),flush=True)
