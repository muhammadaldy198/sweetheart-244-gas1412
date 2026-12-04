import os,json,re
os.chdir('/input');f=os.listdir()[0];n,o,h,s=json.load(open(f)).values()
M={*re.findall('\w{3,}',s.lower())};N=[]
for x in h:
 if x>'d'and M&{*map(str.lower,y:=re.findall('\w+',x[5:]))}:N+=re.findall('[A-ZÀ-Þ]\w*',x[5:])
r=' '.join([n,'yay hug nap safe-vent hype visit game'.split()['hstaelb'.find(o[0])]]+N+[n])
r=r.strip()
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':re.findall('[A-ZÀ-Þ]\w*',s)}))