import json,os,re
F=re.findall
E=os.environ.get
W=lambda s:F(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()]
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
d=json.load(open(I+'/'+i))
m=d['message'];g={x.lower()for x in W(m)if len(x)>2}
R=[n for h in d['history']if h[:6]=='user: 'and g&{x.lower()for x in W(h[6:])}for n in N(h[6:])]
w={'hp':'yay','sd':'sorry','tr':'rest','ax':'breathe','ag':'vent','ec':'woohoo','ln':'company','br':'game'}[d['mood'][0]+d['mood'][2]]
p=d['name']+', '+w
if R:p+=', I remember '+' and '.join(R)
p+=', tell me all about it'
n=N(m)
open(O+'/'+i[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':['mentioned '+' '.join(n)]if n else[]})+'\n')
