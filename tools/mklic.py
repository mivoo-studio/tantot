import json,os
from lic import M,ID
R=[]
for m in M:
    o=dict(id=m['id'],g=m['g'],n=m['n'],d=m['d'],s=[])
    if m.get('v'): o['v']=1
    for t,x,it in m['secs']:
        q=[]
        for f,p,d,c in it:
            i=dict(i=ID(f),t=f,p=p)
            if d:i['d']=d
            if c:i['c' if c[0]=='#' else 'e']=c
            q.append(i)
        o['s'].append(dict(t=t,x=x,i=q))
    R.append(o)
open('/home/claude/languages/lic.js','w').write('const LICOES='+json.dumps(dict(fr=R,en=[]),ensure_ascii=False,separators=(',',':')).replace('{"id":','\n{"id":')+';\n')
