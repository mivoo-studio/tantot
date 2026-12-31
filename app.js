const VERSAO='v4';
const $=(s,e=document)=>e.querySelector(s),app=$('#app');
const LING={fr:{n:'Français',pt:'Francês',oi:'Salut, Igor !',voz:'Voz de computador'},en:{n:'English',pt:'Inglês',oi:'Hi, Igor!',voz:'Voz de computador (Jane)'}};
const SIT={mercado:'Mercado',comuna:'Comuna',cliente:'Cliente',medico:'Médico',rua:'Na rua',nativa:'Nativa',minhas:'Minhas'};
const I=d=>`<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const IC={volta:I('<path d="M15 5l-7 7 7 7"/>'),vai:I('<path d="M5 12h14M13 6l6 6-6 6"/>'),play:I('<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>'),pausa:I('<path d="M8 5v14M16 5v14" stroke-width="4"/>'),ok:I('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),mic:I('<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0013 0M12 18v3"/>'),para:I('<rect x="7" y="7" width="10" height="10" rx="1.5" fill="currentColor"/>'),comp:I('<path d="M4 9v6M8 6v12M12 9v6M16 4v16M20 9v6"/>'),hoje:I('<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>'),aprender:I('<path d="M12 6.5C10 5 7 4.5 3.5 4.5v13c3.500 0 6.500.5 8.500 2 2-1.500 5-2 8.500-2v-13c-3.500 0-6.500.5-8.500 2zM12 6.500v13"/>'),frases:I('<path d="M4 6h16M4 12h16M4 18h10"/>'),conversas:I('<path d="M4 5h11v8H9l-3 3v-3H4z"/><path d="M18 9h2v8h-2v3l-3-3h-4"/>'),escrever:I('<path d="M4 20l1-4L16 5l3 3L8 19z"/>'),x:I('<path d="M6 6l12 12M18 6L6 18"/>')};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const vib=p=>{try{navigator.vibrate&&navigator.vibrate(p)}catch(e){}};
const dia=(n=0)=>{const d=new Date();d.setDate(d.getDate()+n);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};

/* cada idioma guarda os estudos dele, separado */
const CH=l=>'tantot:'+l,cache={};
const est=l=>{if(cache[l])return cache[l];let v={};try{v=JSON.parse(localStorage.getItem(CH(l)))||{}}catch(e){}return cache[l]={prog:{},minhas:[],hoje:null,...v}};
const salva=l=>{try{localStorage.setItem(CH(l),JSON.stringify(cache[l]))}catch(e){avisa('Não consegui guardar neste aparelho.')}};
/* tudo que dá para treinar, por idioma: frases do dia a dia e itens das lições */
const nb=s=>s.replace(/ ([?!:;»])/g,'\u00a0$1');
const IDX={};for(const l in FRASES){IDX[l]={};FRASES[l].forEach(f=>IDX[l][f.id]=f);LICOES[l].forEach(m=>m.s.forEach(s=>s.i.forEach(i=>IDX[l][i.i]=IDX[l][i.i]||{id:i.i,s:m.id,t:i.t,p:i.p,d:i.d||'',c:i.c,e:i.e})))}
const frase=(l,id)=>IDX[l][id];
const sabe=(l,id)=>{const p=est(l).prog[id];return !!p&&p.n>0};
function hoje(l){const e=est(l),d=dia();if(!e.hoje||e.hoje.d!=d){
 const rev=Object.values(IDX[l]).filter(f=>e.prog[f.id]&&e.prog[f.id].v<=d).sort((x,y)=>e.prog[x.id].v<e.prog[y.id].v?-1:1).slice(0,7),por={};
 FRASES[l].filter(f=>!e.prog[f.id]).forEach(f=>(por[f.s]=por[f.s]||[]).push(f));
 const nov=[];while(nov.length<10&&Object.values(por).some(a=>a.length))for(const a of Object.values(por))if(a.length&&nov.length<10)nov.push(a.shift());
 e.hoje={d,ids:[...rev,...nov].slice(0,10).map(f=>f.id),feitas:[]};salva(l)}return e.hoje}
function nota(l,id,n){const e=est(l),p=e.prog[id]||{n:0};if(n==2)p.n=Math.min(p.n+1,5);if(n==0)p.n=0;p.v=dia(n==2?[1,3,7,16,35][p.n-1]:n);e.prog[id]=p;
 const h=hoje(l);if(n&&h.ids.includes(id)&&!h.feitas.includes(id))h.feitas.push(id);salva(l)}
let tm;function avisa(t){const a=$('#aviso');a.textContent=t;a.classList.add('on');clearTimeout(tm);tm=setTimeout(()=>a.classList.remove('on'),2600)}

/* som */
const som=new Audio();som.preservesPitch=true;let vel=1,tocando=null,aoFim=null;
function toca(src,id,v=vel,fim){som.src=src;som.playbackRate=v;tocando=id;aoFim=fim||null;som.play().then(()=>{som.playbackRate=v}).catch(e=>{if(e.name!='AbortError'){tocando=null;icones();avisa('O áudio não tocou. Toque de novo.')}});icones()}
function cala(){som.pause();tocando=null;aoFim=null;icones()}
som.onended=()=>{const f=aoFim;tocando=null;aoFim=null;icones();f&&f()};
const mp3=(l,id)=>`audio/${l}-${id}.mp3`;
function icones(){document.querySelectorAll('[data-som]').forEach(b=>{const on=tocando==b.dataset.som;if(b.dataset.item){b.classList.toggle('on',on);const s=b.querySelector('.alto');if(s)s.innerHTML=on?IC.pausa:IC.play;return}const s=b.querySelector('span')||b;s.innerHTML=tocando==b.dataset.som?IC.pausa:IC.play})}

/* gravador do treino */
let rec=null,voz=null,fluxo=null;
async function grava(){if(rec){rec.stop();return}cala();
 try{fluxo=await navigator.mediaDevices.getUserMedia({audio:true})}catch(e){avisa('Libere o microfone para gravar a sua voz.');return}
 const pt=[];rec=new MediaRecorder(fluxo);rec.ondataavailable=e=>e.data.size&&pt.push(e.data);
 rec.onstop=()=>{fluxo.getTracks().forEach(t=>t.stop());const ok=rec&&!rec.fora,tipo=rec?rec.mimeType:'';rec=null;if(ok&&pt.length){limpaVoz();voz=URL.createObjectURL(new Blob(pt,{type:tipo}));treinar();vib([15,40,35]);compara()}};
 rec.start();vib([10]);treinar()}
function limpaVoz(){voz&&URL.revokeObjectURL(voz);voz=null}
function soltaMic(){if(rec){rec.fora=true;rec.stop();rec=null}}
function compara(){if(!voz)return;toca(mp3(T.l,T.f.id),'orig',1,()=>setTimeout(()=>voz&&toca(voz,'eu',1),350))}

/* telas */
function inicio(){app.innerHTML=`<div class="home"><h1 class="marca"><img src="icons/icon-192.png" alt="" width="34" height="34">Tantôt</h1>${['fr','en'].map(l=>{const h=hoje(l),n=h.ids.length-h.feitas.length;return `<button class="lingua ${l}" data-ir="${l}-hoje" aria-label="Estudar ${LING[l].pt}"><span class="oi" lang="${l}">${LING[l].oi}</span><span class="big" lang="${l}">${LING[l].n}</span><span class="pe"><span>${n?n+(n==1?' frase':' frases')+' para hoje':'Tudo feito hoje'}<small>${aprendidas(l)}</small></span><span class="go">${n?IC.vai:IC.ok}</span></span></button>`}).join('')}</div>`}
const aprendidas=l=>{const n=Object.values(est(l).prog).filter(p=>p.n>0).length;return n?`${n} ${n==1?'frase aprendida':'frases aprendidas'}`:'Comece por aqui'};
const selo=(l,f)=>f.s=='nativa'?'Pessoa real':'';
const linha=(l,f,ok)=>`<button class="lin" data-treina="${f.id}"><span><b lang="${l}">${esc(nb(f.t))}</b><i>${esc(f.p)}</i>${selo(l,f)?`<span class="selo">${selo(l,f)}</span>`:''}</span><span class="st ${ok?'ok':''}">${ok?IC.ok:''}</span></button>`;
function casca(l,aba,topo,corpo){app.innerHTML=`<div class="dentro ${l}"><header class="topo"><div class="barra"><button class="ic" data-ir="home" aria-label="Trocar de idioma">${IC.volta}</button><b lang="${l}">${LING[l].n}</b><span class="ic"></span></div>${topo}</header><main>${corpo}</main><nav aria-label="Partes"><div>${[['hoje','Hoje'],...(LICOES[l].length?[['aprender','Aprender']]:[]),['frases','Frases'],['conversas','Conversas'],['escrever','Escrever']].map(([k,n])=>`<button data-ir="${l}-${k}" ${k==aba?'aria-current="page"':''}>${IC[k]}${n}</button>`).join('')}</div></nav></div>`}
function telaHoje(l){const h=hoje(l),f=h.feitas.length,t=h.ids.length,r=t-f;
 casca(l,'hoje',`<h1>${r?`${r} ${r==1?'frase':'frases'} para hoje`:'Pronto por hoje'}</h1><p>${r?`Uns ${Math.max(1,Math.round(r*.8))} minutos.`:'Amanhã tem mais. Se quiser, treine em Frases.'}</p><div class="prog"><i style="width:${t?100*f/t:0}%"></i></div>${r?`<button class="cta" data-a="comecar">${f?'Continuar':'Começar'}</button>`:''}`,
 h.ids.map(i=>frase(l,i)).filter(Boolean).map(x=>linha(l,x,h.feitas.includes(x.id))).join(''))}
const VELS=[[.75,'Devagar'],[1,'Normal'],[1.2,'Rápido']];
const segVel=()=>`<div class="seg" role="group" aria-label="Velocidade">${VELS.map(([v,n])=>`<button data-vel="${v}" aria-pressed="${v==vel}">${n}</button>`).join('')}</div>`;

/* aprender: lista de lições e a lição aberta */
const idsDe=m=>[...new Set(m.s.flatMap(s=>s.i.map(i=>i.i)))];
function telaAprender(l){const gs=[...new Set(LICOES[l].map(m=>m.g))],tot=[...new Set(LICOES[l].flatMap(idsDe))],ap=tot.filter(i=>sabe(l,i)).length;
 casca(l,'aprender',`<h1>Aprender</h1><p>${ap} de ${tot.length} aprendidas.</p><div class="prog"><i style="width:${100*ap/tot.length}%"></i></div>`,
 gs.map(g=>`<h2 class="grupo">${g}</h2><div class="licoes">${LICOES[l].filter(m=>m.g==g).map(m=>{const t=idsDe(m),n=t.filter(i=>sabe(l,i)).length;return `<button class="licao" data-ir="${l}-licao-${m.id}"><b>${esc(m.n)}</b><i>${m.v?esc(m.d):t.length+' itens'}</i><span class="barrinha"><i style="width:${100*n/t.length}%"></i></span></button>`}).join('')}</div>`).join(''))}
let tempo={};
const item=(l,i)=>`<div class="item"><button class="toca" data-som="${i.i}" data-item="${i.i}">${i.c?`<span class="cor" style="background:${i.c}"></span>`:i.e?`<span class="emo">${i.e}</span>`:`<span class="alto">${IC.play}</span>`}<span class="tx"><b lang="${l}">${esc(nb(i.t))}</b><i>${esc(i.p)}</i>${i.d?`<small>${esc(i.d)}</small>`:''}</span></button><button class="st ${sabe(l,i.i)?'ok':''}" data-treina="${i.i}" aria-label="Treinar ${esc(i.t)}">${sabe(l,i.i)?IC.ok:IC.mic}</button></div>`;
const secoes=m=>m.v?m.s.slice((tempo[m.id]||0)*2,(tempo[m.id]||0)*2+2):m.s;
function telaLicao(l,id){const m=LICOES[l].find(x=>x.id==id);if(!m)return ir(l+'-aprender');const ids=[...new Set(secoes(m).flatMap(s=>s.i.map(i=>i.i)))],f=ids.filter(i=>!sabe(l,i)).length;
 casca(l,'aprender',`<h1 ${m.v?`lang="${l}"`:''}>${esc(m.n)}</h1>${m.d?`<p>${esc(m.d)}</p>`:''}<button class="cta" data-licao="${m.id}">${f?`Treinar ${Math.min(f,10)}`:'Revisar 10'}</button><button class="cta leve" data-ouvido="${m.id}">Testar o ouvido</button>`,
 `${m.v?`<div class="chips tempos">${['Presente','Passado','Futuro'].map((t,k)=>`<button data-tempo="${k}" aria-pressed="${k==(tempo[m.id]||0)}">${t}</button>`).join('')}</div>`:''}<div class="cola">${segVel()}</div>`+secoes(m).map((s,k)=>`<section><h2>${esc(m.v?(k?'Frases':'Conjugação'):s.t)}</h2>${s.x?`<p class="expl">${esc(s.x)}</p>`:''}${s.i.map(i=>item(l,i)).join('')}</section>`).join(''));
 $('.barra .ic').dataset.ir=l+'-aprender';$('.barra .ic').setAttribute('aria-label','Voltar para Aprender')}

let sit={fr:'nativa',en:'mercado'};
function telaFrases(l){const e=est(l),ks=Object.keys(SIT).filter(k=>k=='minhas'||FRASES[l].some(f=>f.s==k)),s=sit[l];
 const c=s=='minhas'?(e.minhas.length?e.minhas.map((m,i)=>`<div class="lin"><span><b>${esc(m)}</b><i>Esperando tradução e voz</i></span><button class="ic" data-apaga="${i}" aria-label="Apagar frase">${IC.x}</button></div>`).join(''):`<p class="vazio">Nenhuma frase sua ainda. Escreva a primeira na aba Escrever.</p>`):FRASES[l].filter(f=>f.s==s).map(f=>linha(l,f,e.prog[f.id]&&e.prog[f.id].n>0)).join('');
 casca(l,'frases',`<h1>${s=='minhas'?'Suas frases':'Frases prontas'}</h1><p>${s=='nativa'?'Gravadas por uma francesa de verdade.':s=='minhas'?'As que você escreveu.':'Escolha onde você vai usar.'}</p>`,`<div class="chips">${ks.map(k=>`<button data-sit="${k}" aria-pressed="${k==s}">${SIT[k]}</button>`).join('')}</div>${c}`);
 const b=$('.chips [aria-pressed=true]');b&&b.scrollIntoView({inline:'center',block:'nearest'})}
function telaConversas(l){casca(l,'conversas',`<h1>Suas conversas</h1><p>Grave uma conversa e veja quem falou, a tradução e o comentário.</p><button class="cta" disabled>${IC.mic}Gravar conversa</button>`,
 `<p class="nota">O gravador entra na versão APK. Abaixo, um exemplo inventado para ver como fica.</p>`+CONVERSAS[l].map(c=>`<button class="lin" data-ir="${l}-conversa-${c.id}"><span><b>${esc(c.n)}</b><i>2 pessoas, ${c.l.length} falas</i></span>${IC.vai}</button>`).join(''))}
function telaConversa(l,id){const c=CONVERSAS[l].find(x=>x.id==id);if(!c)return ir(l+'-conversas');
 casca(l,'conversas',`<h1>${esc(c.n)}</h1><p>Exemplo inventado.</p>`,c.l.map(f=>`<div class="fala ${f.q=='Igor'?'eu':''}"><p class="q">${esc(f.q)}</p><div class="bal"><div class="t">${f.a?`<button class="mini" data-som="${f.a}" data-fala="${f.a}" aria-label="Ouvir">${IC.play}</button>`:''}<b lang="${l}">${esc(nb(f.t))}</b></div><p class="p">${esc(f.p)}</p></div><details><summary>Comentário da Kamilla</summary><p>${esc(f.c)}</p></details></div>`).join(''))}
let rasc={};
function telaEscrever(l){casca(l,'escrever',`<h1>O que você quer dizer?</h1><p>Escreva em português, do seu jeito.</p>`,
 `<textarea id="txt" aria-label="Sua frase em português" maxlength="240" placeholder="Ex.: Pode me ligar mais tarde?">${esc(rasc[l]||'')}</textarea><button class="cta" data-a="guardar">Guardar frase</button><p class="nota">Por enquanto a frase fica guardada em Frases, Minhas. A tradução e a voz entram na próxima etapa.</p>`);
 $('#txt').oninput=e=>rasc[l]=e.target.value}

/* treino */
let T=null;
function abreTreino(l,ids){T={l,fila:[...ids],total:ids.length,feitas:0,f:frase(l,ids[0])};limpaVoz();ir(l+'-treinar')}
function treinar(){if(!T)return ir('home');const {l,f}=T;
 if(!f){app.innerHTML=`<div class="treino ${l}"><div><div class="fim"><h1 lang="${l}">${l=='fr'?'Bravo, Igor !':'Well done, Igor!'}</h1><p>${T.total==1?'Uma treinada.':T.total+' treinadas.'} As difíceis voltam antes, as fáceis voltam depois.</p></div><button class="cta" data-a="sair">Voltar</button></div></div>`;return}
 app.innerHTML=`<div class="treino ${l}"><div><div class="barra"><button class="ic" data-a="sair" aria-label="Sair do treino">${IC.x}</button><div class="prog"><i style="width:${100*T.feitas/T.total}%"></i></div><span>${Math.min(T.feitas+1,T.total)} de ${T.total}</span></div>
 <div class="frase"><p class="quem">${f.s=='nativa'?'Pessoa real, francesa':LING[l].voz}</p>${f.c?`<span class="cor g" style="background:${f.c}"></span>`:f.e?`<span class="emo g">${f.e}</span>`:''}<h1 lang="${l}">${esc(nb(f.t))}</h1><p class="p">${esc(f.p)}</p>${f.d?`<p class="d">${esc(f.d)}</p>`:''}</div>
 ${segVel()}
 <div class="acoes"><button data-a="gravar" class="${rec?'rec':''}"><span>${rec?IC.para:IC.mic}</span>${rec?'Parar':'Gravar'}</button><button class="m" data-som="orig" data-a="ouvir" aria-label="Ouvir a frase"><span>${IC.play}</span></button><button data-a="comparar" ${voz?'':'disabled'}><span>${IC.comp}</span>Comparar</button></div>
 <div class="nota3"><button data-nota="0">De novo</button><button data-nota="1">Quase</button><button class="ok" data-nota="2">Acertei</button></div></div></div>`;icones()}
function avalia(n){soltaMic();cala();const {l,f}=T;nota(l,f.id,n);T.fila.shift();if(n)T.feitas++;else T.fila.push(f.id);vib(n==2?[20,60,20]:[15]);limpaVoz();T.f=T.fila.length?frase(l,T.fila[0]):null;treinar();if(T.f)toca(mp3(l,T.f.id),'orig')}

/* teste de ouvido: toca e a pessoa escolhe o significado */
const IGUAIS=[['il','ils'],['elle','elles'],['il parle','ils parlent']]; /* soam iguais: não caem juntas no teste */
let O=null;const mistura=a=>{for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
function abreOuvido(l,m){const t=[...new Set(secoes(m).flatMap(s=>s.i.map(i=>i.i)))].map(i=>frase(l,i));O={l,m,t,fila:mistura([...t]).slice(0,10),n:0,certas:0,ops:null,esc:null};O.total=O.fila.length;ir(l+'-ouvido')}
function ouvido(){if(!O)return ir('home');const {l}=O,f=O.fila[O.n];
 if(!f){app.innerHTML=`<div class="treino ${l}"><div><div class="fim"><h1>${O.certas} de ${O.total}</h1><p>${O.certas==O.total?'Tudo certo de ouvido.':'As que você errou voltam em Hoje.'}</p></div><button class="cta" data-ouvido="${O.m.id}">Testar de novo</button><button class="cta leve" data-a="sair">Voltar</button></div></div>`;return}
 if(!O.ops){const u=new Set([f.p]),perto=mistura(O.t.filter(x=>x.p!=f.p&&x.t!=f.t&&!IGUAIS.some(g=>g.includes(x.t)&&g.includes(f.t)))).sort((x,y)=>Math.abs(x.t.length-f.t.length)-Math.abs(y.t.length-f.t.length));for(const x of perto){if(u.size>3)break;u.add(x.p)}O.ops=mistura([...u])}
 app.innerHTML=`<div class="treino ${l}"><div><div class="barra"><button class="ic" data-a="sair" aria-label="Sair do teste">${IC.x}</button><div class="prog"><i style="width:${100*O.n/O.total}%"></i></div><span>${O.n+1} de ${O.total}</span></div>
 <div class="ouvir"><button data-som="orig" data-a="ouvirteste" aria-label="Ouvir de novo"><span>${IC.play}</span></button>${O.esc==null?'<p>O que ela disse?</p>':`<h1 lang="${l}">${esc(nb(f.t))}</h1>`}</div>
 ${segVel()}<div class="ops">${O.ops.map((p,i)=>`<button data-op="${i}" ${O.esc!=null?'disabled':''} class="${O.esc==null?'':p==f.p?'certa':i==O.esc?'errada':'fora'}">${esc(p)}${O.esc!=null&&p==f.p?IC.ok:''}</button>`).join('')}</div>
 <button class="cta" data-a="proxima" ${O.esc==null?'style="visibility:hidden"':''}>${O.n+1<O.total?'Próxima':'Ver resultado'}</button></div></div>`;icones()}
function responde(i){const f=O.fila[O.n],ok=O.ops[i]==f.p;O.esc=i;if(ok)O.certas++;else{const e=est(O.l);e.prog[f.id]={n:0,v:dia()};salva(O.l)}vib(ok?[20,60,20]:[60]);ouvido()}

/* navegação pelo endereço, para o botão voltar do Android funcionar */
const ir=h=>{if(location.hash=='#'+h)rota();else location.hash=h};
function rota(){soltaMic();cala();const [l,a,b]=location.hash.slice(1).split('-');
 if(!LING[l])inicio();else if(a=='treinar'){if(!T||T.l!=l)return location.replace('#'+l+'-hoje');treinar();if(T.f)toca(mp3(l,T.f.id),'orig')}
 else if(a=='frases')telaFrases(l);else if(a=='conversas')telaConversas(l);else if(a=='conversa')telaConversa(l,b);else if(a=='escrever')telaEscrever(l);else if(a=='aprender'&&LICOES[l].length)telaAprender(l);else if(a=='licao')telaLicao(l,b);else if(a=='ouvido'){if(!O||O.l!=l)return location.replace('#'+l+'-aprender');ouvido();O.fila[O.n]&&toca(mp3(l,O.fila[O.n].id),'orig')}else telaHoje(l);scrollTo(0,0)}
addEventListener('hashchange',rota);
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset,l=location.hash.slice(1,3);
 if(d.ir){vib([10]);ir(d.ir)}
 else if(d.treina){vib([10]);abreTreino(l,[d.treina])}
 else if(d.sit){vib([15]);sit[l]=d.sit;telaFrases(l)}
 else if(d.vel){vib([15]);vel=+d.vel;document.querySelectorAll('[data-vel]').forEach(x=>x.setAttribute('aria-pressed',x==b));if(tocando)som.playbackRate=vel;else if($('.ouvir')){toca(mp3(l,O.fila[O.n].id),'orig')}else if($('.treino')&&!rec)toca(mp3(T.l,T.f.id),'orig')}
 else if(d.ouvido){vib([10]);const m=LICOES[l].find(x=>x.id==d.ouvido);abreOuvido(l,m)}
 else if(d.op)responde(+d.op);
 else if(d.a=='ouvirteste')tocando=='orig'?cala():toca(mp3(l,O.fila[O.n].id),'orig');
 else if(d.a=='proxima'){O.n++;O.ops=null;O.esc=null;cala();ouvido();O.fila[O.n]&&toca(mp3(l,O.fila[O.n].id),'orig')}
 else if(d.item)tocando==d.item?cala():toca(mp3(l,d.item),d.item);
 else if(d.tempo){vib([15]);const id=location.hash.split('-')[2];tempo[id]=+d.tempo;const y=scrollY;telaLicao(l,id);scrollTo(0,y)}
 else if(d.licao){const m=LICOES[l].find(x=>x.id==d.licao),t=[...new Set(secoes(m).flatMap(s=>s.i.map(i=>i.i)))],n=t.filter(i=>!sabe(l,i));vib([10]);abreTreino(l,(n.length?n:t.sort(()=>Math.random()-.5)).slice(0,10))}
 else if(d.fala)tocando==d.fala?cala():toca(mp3(l,d.fala),d.fala,1);
 else if(d.nota)avalia(+d.nota);
 else if(d.apaga!=null){const m=est(l).minhas,[x]=m.splice(+d.apaga,1);salva(l);telaFrases(l);avisa('Frase apagada: '+x.slice(0,30))}
 else if(d.a=='comecar'){const h=hoje(l),q=h.ids.filter(i=>!h.feitas.includes(i));vib([10]);abreTreino(l,q)}
 else if(d.a=='ouvir'){if(rec)return;tocando=='orig'?cala():toca(mp3(T.l,T.f.id),'orig')}
 else if(d.a=='gravar')grava();else if(d.a=='comparar')compara();
 else if(d.a=='sair')history.length>1?history.back():ir(l+'-hoje');
 else if(d.a=='guardar'){const t=($('#txt').value||'').trim();if(!t){avisa('Escreva a frase primeiro.');return}est(l).minhas.unshift(t);salva(l);rasc[l]='';sit[l]='minhas';vib([15,40,35]);ir(l+'-frases');avisa('Frase guardada.')}
 else if(d.a=='atualizar'&&novaSW)novaSW.postMessage('ativar')});
rota();

/* funciona sem internet e avisa quando tem versão nova */
let novaSW=null;
if('serviceWorker'in navigator&&location.protocol!='file:'){const tinha=!!navigator.serviceWorker.controller;let foi=false;
 navigator.serviceWorker.addEventListener('controllerchange',()=>{if(tinha&&!foi){foi=true;location.reload()}});
 navigator.serviceWorker.ready.then(r=>r.active&&r.active.postMessage('sons'));
 navigator.serviceWorker.register('sw.js',{scope:'./'}).then(r=>{const v=w=>{if(w&&navigator.serviceWorker.controller){novaSW=w;$('#nova').hidden=false}};
  v(r.waiting);r.addEventListener('updatefound',()=>{const w=r.installing;w.addEventListener('statechange',()=>w.state=='installed'&&v(w))});
  document.addEventListener('visibilitychange',()=>document.hidden||r.update().catch(()=>{}))}).catch(()=>{})}
