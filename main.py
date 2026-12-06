import os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda w:[x for x in w if x[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
d=eval(open(I+'/'+i).read())
m=d['message'];g={x.lower()for x in W(m)if x[2:]}
R=[n for h in d['history']if h[0]=='u'for v in[W(h[6:])]if g&{x.lower()for x in v}for n in N(v)]
w='yay hug nap safe vent hype alone game'.split()['apadirnxngxconor'.find(d['mood'][1:3])//2]
n=N(W(m))
open(O+'/'+i[:-2]+'out','w').write('{"reply":"'+d['name']+', '+w+(', I remember '+' and '.join(R)if R else'')+', tell me all about it","remember":['+('"%s"'%' '.join(n)if n else'')+']}')
