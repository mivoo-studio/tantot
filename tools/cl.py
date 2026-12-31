# confere os áudios das lições por transcrição e duração; escreve mp3 dos bons e lista os suspeitos
import sys,os,re,glob,subprocess,difflib,unicodedata,json
os.chdir('/home/claude/vozes')
t=open('gen2.py').read();t=t[:t.index("def do(")];exec(t.replace("sup=s.OfflineTts(","sup=None and s.OfflineTts("))
sys.path.insert(0,'/home/claude/gen');from lic import TODOS
import numpy as np
NUM={'0':'zero','1':'un','2':'deux','3':'trois','4':'quatre','5':'cinq','6':'six','7':'sept','8':'huit','9':'neuf','10':'dix'}
def n(x):
    x=unicodedata.normalize('NFD',x.lower().replace('œ','oe').replace('’',"'")).encode('ascii','ignore').decode();return re.sub(r'[^a-z0-9]','',x)
R=json.load(open('/home/claude/gen/cl.json')) if os.path.exists('/home/claude/gen/cl.json') else {}
for k,x in TODOS.items():
    for f in sorted(glob.glob(f'/home/claude/gen/wl/{k}_*.wav')):
        b=os.path.basename(f)
        if b in R: continue
        a,sr=sf.read(f,dtype='float32');v=np.abs(a)>.02;d=(np.flatnonzero(v)[-1]-np.flatnonzero(v)[0])/sr if v.any() else 0
        p=np.concatenate([np.zeros(int(sr*.4),'float32'),a,np.zeros(int(sr*.4),'float32')])
        h=hear(p,sr);q=difflib.SequenceMatcher(None,n(x),n(h)).ratio();R[b]=[round(q,2),round(float(d),2),x,h]
json.dump(R,open('/home/claude/gen/cl.json','w'),ensure_ascii=False)
print(len(R),'conferidos;',sum(r[0]>=.95 for r in R.values()),'iguais')
for b,r in R.items():
    if r[0]<.8 or r[1]>.7+len(r[2])*.11 or r[1]<.12: print(b[:-4],*r,sep=' | ')
