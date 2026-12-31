import torch,soundfile as sf,os,sys,time
from lic import TODOS
from qwen_tts import Qwen3TTSModel as Q
torch.set_num_threads(2);ini=time.time()
m=Q.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map='cpu',dtype=torch.bfloat16)
p=m.create_voice_clone_prompt(ref_audio='/home/claude/vozes/ref/dev_m.wav',x_vector_only_mode=True)
os.makedirs('wl',exist_ok=True)
def pend():
    v=int(sys.argv[1]) if len(sys.argv)>1 else 0
    if len(sys.argv)>2: ids=[x for x in open(sys.argv[2]).read().split() if x]
    else: ids=list(TODOS)
    return [(k,TODOS[k]) for k in ids if not os.path.exists(f'wl/{k}_{v}.wav')],v
P,v=pend();torch.manual_seed(v+7)
for i in range(0,len(P),64):
    J=sorted(P[i:i+64],key=lambda x:len(x[1]))
    for j in range(0,len(J),16):
        L=J[j:j+16];T=[(t[0].upper()+t[1:])+('' if t[-1] in '.!?' else '.') for _,t in L]
        w,sr=m.generate_voice_clone(text=T,language=['French']*len(T),voice_clone_prompt=p,max_new_tokens=30+max(map(len,T))*2)
        for (k,_),x in zip(L,w): sf.write(f'wl/{k}_{v}.wav',x,sr)
        print(i+j+len(L),'/',len(P),round(time.time()-ini),flush=True)
print('FIM')
