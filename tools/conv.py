import subprocess,os
from lic import TODOS,ID
from concurrent.futures import ThreadPoolExecutor as T
E={ID(k):v for k,v in {'un':2,'cent':2,'un million':1,"l'été":1,'elle':1,'nous':2,'Ça a été ?':2,"j'aurai":2,'tu auras':1,'juillet':1,'mai':2,'tu es':2,"Un kilo et demi, s'il vous plaît.":2,"C'est relou.":1,'le carrelage':1,'le verre':1}.items()}
assert set(E)<=set(TODOS)
def f(k):
    s=f'wl/{k}_{E.get(k,0)}.wav' if k!=ID('violet') else 'w/vio0.wav'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',s,'-af','silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.18,areverse,loudnorm=I=-18:TP=-2','-ar','44100','-ac','1','-b:a','64k',f'/home/claude/languages/audio/fr-{k}.mp3'],check=True)
with T(4) as t: list(t.map(f,TODOS))
