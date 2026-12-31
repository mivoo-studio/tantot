import hashlib
def S(txt):
    r=[]
    for l in txt.strip().split('\n'):
        p=[x.strip() for x in l.split('|')]
        r.append((p[0],p[1],p[2] if len(p)>2 else '',p[3] if len(p)>3 else ''))
    return r
M=[]
def mod(id,g,n,d,*secs): M.append(dict(id=id,g=g,n=n,d=d,secs=[(t,x,S(b)) for t,x,b in secs]))
mod('numeros','Números','Números','Do jeito que se fala na Bélgica.',
('De 0 a 20','','''
zéro|0
un|1|Som pelo nariz, quase “ã”.
deux|2|O x não se fala.
trois|3|Soa “truá”.
quatre|4
cinq|5|O q final se fala: “sãk”.
six|6|Sozinho soa “siss”. Antes de palavra com consoante, vira “si”.
sept|7|O p não se fala: “sét”.
huit|8|O h não se fala: “uít”.
neuf|9
dix|10|Sozinho soa “diss”.
onze|11
douze|12
treize|13
quatorze|14
quinze|15
seize|16
dix-sept|17
dix-huit|18
dix-neuf|19
vingt|20|O g e o t não se falam: “vã”.'''),
('Dezenas','Na Bélgica, 70 é septante e 90 é nonante. Na França é outro jeito, veja abaixo.','''
trente|30
quarante|40
cinquante|50
soixante|60|O x tem som de “ss”: “suassãt”.
septante|70|Jeito belga.
quatre-vingts|80|Literalmente “quatro vintes”. Vale na Bélgica também.
nonante|90|Jeito belga.
cent|100|Soa “sã”.
deux cents|200
mille|1.000|Soa “mil”.
un million|1.000.000'''),
('Juntando','','''
vingt et un|21
vingt-deux|22
trente-cinq|35
quarante-huit|48
septante-deux|72
quatre-vingt-cinq|85
nonante-neuf|99
cent cinquante|150
mille deux cents|1.200'''),
('Como dizem na França','Você vai ouvir de franceses, em filmes e na internet.','''
soixante-dix|70|Literalmente “sessenta-dez”.
quatre-vingt-dix|90|Literalmente “quatro-vintes-dez”.'''),
('Frases','','''
Ça fait vingt-cinq euros.|São vinte e cinco euros.|“Ça fait” é o jeito de dizer o total.
Vous êtes combien ?|Vocês são quantos?|Pergunta clássica na porta do restaurante.
Je peux avoir votre numéro ?|Pode me dar o seu número?
Il reste trois places.|Sobraram três lugares.'''))
mod('ordem','Números','Primeiro, segundo','Para andar, porta, vez e fila.',
('Ordem','','''
premier|primeiro|Escreve-se 1er.
première|primeira|Escreve-se 1re. Aqui o r se fala.
deuxième|segundo ou segunda|Do 2 em diante, serve para os dois gêneros.
troisième|terceiro
quatrième|quarto
cinquième|quinto
sixième|sexto|O x soa “z”: “siziém”.
septième|sétimo
huitième|oitavo
neuvième|nono|O f de neuf vira v.
dixième|décimo|O x soa “z”: “diziém”.
dernier|último
dernière|última'''),
('Frases','','''
C'est la première porte à gauche.|É a primeira porta à esquerda.
J'habite au troisième étage.|Eu moro no terceiro andar.
C'est la deuxième fois que je viens.|É a segunda vez que eu venho.
C'est mon dernier prix.|É o meu último preço.'''))
mod('fracoes','Números','Frações e porcentagem','Meio, terço, quarto e desconto.',
('Partes','','''
un demi|½|Na França, também é o copo de cerveja de 25 cl.
la moitié|a metade
un tiers|⅓
deux tiers|⅔
un quart|¼|O t não se fala: “kar”.
trois quarts|¾
dix pour cent|10%
cinquante pour cent|50%
le double|o dobro'''),
('Frases','','''
Un kilo et demi, s'il vous plaît.|Um quilo e meio, por favor.
Je reviens dans une demi-heure.|Volto em meia hora.
Vous payez la moitié maintenant.|Você paga metade agora.|Boa para pedir o sinal de um serviço.
Il y a vingt pour cent de réduction.|Tem vinte por cento de desconto.'''))
mod('medidas','Números','Medidas','Tamanho, peso, líquido e tempo.',
('Tamanho','','''
un millimètre|um milímetro
un centimètre|um centímetro
un mètre|um metro
un mètre carré|um metro quadrado
un kilomètre|um quilômetro'''),
('Peso e líquido','','''
un gramme|um grama|O a é aberto: “gram”.
un kilo|um quilo
une tonne|uma tonelada
un millilitre|um mililitro
un litre|um litro'''),
('Tempo e temperatura','','''
une seconde|um segundo|O c soa “g”: “segônd”.
une minute|um minuto|Em francês é feminino.
une heure|uma hora
un degré|um grau'''),
('Frases','','''
La pièce fait vingt mètres carrés.|O cômodo tem vinte metros quadrados.|Tamanho se diz com “faire”.
Le mur fait trois mètres de haut.|A parede tem três metros de altura.
Il me faut deux litres de peinture.|Eu preciso de dois litros de tinta.|“Il me faut” é “eu preciso de”.
Deux cents grammes de fromage, s'il vous plaît.|Duzentos gramas de queijo, por favor.
Il fait dix degrés ce matin.|Está fazendo dez graus esta manhã.'''))
mod('dias','Tempo','Dias da semana','E hoje, ontem e amanhã.',
('Dias','Em francês, os dias se escrevem com letra minúscula.','''
lundi|segunda-feira
mardi|terça-feira
mercredi|quarta-feira
jeudi|quinta-feira
vendredi|sexta-feira
samedi|sábado|O e quase some: “samdi”.
dimanche|domingo'''),
('Quando','','''
aujourd'hui|hoje
demain|amanhã
hier|ontem|O r se fala: “iér”.
après-demain|depois de amanhã
avant-hier|anteontem
la semaine|a semana
le week-end|o fim de semana'''),
('Frases','','''
On se voit jeudi ?|A gente se vê quinta?
Je suis libre mardi matin.|Estou livre terça de manhã.
Le salon est fermé le lundi.|O salão fecha às segundas.|“Le lundi” quer dizer toda segunda.
À samedi !|Até sábado!'''))
mod('meses','Tempo','Meses e estações','',
('Meses','Também com letra minúscula.','''
janvier|janeiro
février|fevereiro
mars|março|O s se fala.
avril|abril
mai|maio|Soa “mé”.
juin|junho
juillet|julho|Soa “jüiê”.
août|agosto|Soa “ut”.
septembre|setembro
octobre|outubro
novembre|novembro
décembre|dezembro'''),
('Estações','','''
le printemps|a primavera
l'été|o verão
l'automne|o outono|O m não se fala: “otón”.
l'hiver|o inverno'''),
('Frases','','''
Les travaux commencent en avril.|A obra começa em abril.
Je pars en vacances en août.|Eu saio de férias em agosto.
En hiver, il fait nuit tôt.|No inverno, escurece cedo.'''))
mod('datas','Tempo','Anos, datas e horas','',
('Anos','','''
deux mille vingt-six|2026
deux mille vingt-sept|2027
mille neuf cent nonante|1990|Na França: “mille neuf cent quatre-vingt-dix”.
cette année|este ano
l'année dernière|o ano passado
l'année prochaine|o ano que vem
il y a deux ans|há dois anos'''),
('Horas','','''
Quelle heure est-il ?|Que horas são?
Il est une heure.|É uma hora.
Il est huit heures et quart.|São oito e quinze.
Il est neuf heures et demie.|São nove e meia.|Ligue: “neu-veur”. O f vira v.
Il est dix heures moins le quart.|São quinze para as dez.
Il est midi.|É meio-dia.
Il est minuit.|É meia-noite.'''),
('Frases','','''
On est le premier janvier.|Hoje é primeiro de janeiro.|Só o dia 1 é “premier”. Depois é “le deux, le trois”.
Bonne année !|Feliz ano novo!
Le rendez-vous est à quatorze heures.|O horário é às duas da tarde.|Para compromisso, usa-se a hora de 24.'''))
mod('cores','Palavras','Cores','',
('Cores','Muitas mudam no feminino: vert, verte. O e no fim faz a última letra aparecer no som.','''
rouge|vermelho||#e5122f
bleu|azul|Feminino: bleue, som igual.|#2563eb
vert|verde|Feminino: verte, e o t aparece.|#16a34a
jaune|amarelo||#facc15
orange|laranja|Não muda no feminino.|#f97316
rose|rosa||#f472b6
violet|roxo|Feminino: violette.|#7c3aed
noir|preto|Feminino: noire, som igual.|#111111
blanc|branco|Feminino: blanche.|#ffffff
gris|cinza|Feminino: grise, com som de z.|#8b8b8b
marron|marrom|Não muda no feminino.|#7b4a2b
beige|bege||#e3cfae
doré|dourado||#c99a2e
argenté|prateado||#c4c9d1
clair|claro
foncé|escuro'''),
('Frases','','''
Je préfère le bleu foncé.|Eu prefiro o azul-escuro.
Vous voulez quelle couleur ?|Que cor você quer?
Les murs sont blancs.|As paredes são brancas.
Elle a une voiture noire.|Ela tem um carro preto.|A cor vem depois da palavra, como em português.'''))
mod('animais','Palavras','Animais','',
('Animais','','''
le chien|o cachorro||🐶
le chat|o gato|O t não se fala: “chá”.|🐱
l'oiseau|o pássaro|Soa “uazô”.|🐦
le cheval|o cavalo||🐴
la vache|a vaca||🐮
le cochon|o porco||🐷
le mouton|a ovelha||🐑
la poule|a galinha||🐔
le canard|o pato||🦆
le lapin|o coelho||🐰
le poisson|o peixe|Com ss. Com um s só, “poison” é veneno.|🐟
la souris|o rato pequeno|Também é o mouse do computador.|🐭
le singe|o macaco||🐵
le lion|o leão||🦁
l'ours|o urso|O s se fala.|🐻
l'éléphant|o elefante||🐘
le serpent|a cobra||🐍
l'abeille|a abelha||🐝'''),
('Frases','','''
Vous avez un chien ?|Você tem cachorro?
Les animaux sont interdits ici.|Animais são proibidos aqui.|Plural de “animal” é “animaux”.
Le chat dort sur le canapé.|O gato está dormindo no sofá.'''))
mod('pronomes','Gramática','Pronomes','Quem fala, de quem é e para quem.',
('Quem faz','“Tu” é para amigo e família. “Vous” é para cliente, estranho ou mais de uma pessoa.','''
je|eu
tu|você, com intimidade
il|ele
elle|ela
on|a gente|Na conversa, substitui “nous” quase sempre.
nous|nós
vous|você com respeito, ou vocês
ils|eles|Som igual a “il”.
elles|elas|Som igual a “elle”.'''),
('Depois de com, para, sem','','''
avec moi|comigo
avec toi|com você
pour lui|para ele
pour elle|para ela
sans nous|sem nós
chez vous|na sua casa ou empresa
pour eux|para eles'''),
('De quem é','A palavra concorda com a coisa, não com o dono.','''
mon client|meu cliente
ma cliente|minha cliente
mes clients|meus clientes
ton frère|seu irmão
ta sœur|sua irmã
son travail|o trabalho dele ou dela
sa voiture|o carro dele ou dela
notre maison|nossa casa
votre salon|o seu salão
leurs enfants|os filhos deles'''),
('Me, te, lhe','Em francês, ele vem antes do verbo.','''
Je te rappelle.|Eu te ligo de volta.
Je vous écoute.|Estou te ouvindo.
Il me parle.|Ele fala comigo.
Je l'ai vu hier.|Eu o vi ontem.
Je lui envoie le devis.|Eu envio o orçamento para ele.|“Lui” serve para ele e para ela.
Je leur explique.|Eu explico para eles.
J'en veux deux.|Quero dois disso.|“En” substitui a coisa já falada.
J'y vais.|Estou indo.|“Y” substitui o lugar.'''),
('Este, esta, estes','','''
ce matin|esta manhã
cet homme|este homem|“Cet” antes de vogal ou h.
cette femme|esta mulher
ces photos|estas fotos'''))
V=[]
def verbo(id,n,pt,dica,pres,pas,fut,ptp,pta,ptf,fp,fa,ff): 
    s=lambda a,b:'\n'.join(f'{x.strip()}|{y.strip()}' for x,y in zip(a.split(','),b.split(',')))
    for a in(pres,pas,fut,ptp,pta,ptf): assert len(a.split(','))==6,(id,a)
    M.append(dict(id=id,g='Verbos',n=n,d=pt,v=1,secs=[('Presente',dica,S(s(pres,ptp))),('Frases no presente','',S(fp)),('Passado','Para o que já aconteceu e terminou.',S(s(pas,pta))),('Frases no passado','',S(fa)),('Futuro','',S(s(fut,ptf))),('Frases no futuro','',S(ff))]))
P=lambda *f:f"{f[0]},tu {f[1]},il {f[2]},nous {f[3]},vous {f[4]},ils {f[5]}"
A=lambda pp:f"j'ai {pp},tu as {pp},il a {pp},nous avons {pp},vous avez {pp},ils ont {pp}"
F=lambda r,j="je ":f"{j}{r}ai,tu {r}as,il {r}a,nous {r}ons,vous {r}ez,ils {r}ont"
B=lambda *f:f"eu {f[0]},você {f[1]},ele {f[2]},nós {f[3]},vocês {f[4]},eles {f[5]}"
verbo('etre','Être','ser e estar','Um verbo só para ser e estar.',P('je suis','es','est','sommes','êtes','sont'),A('été'),F('ser'),B('sou ou estou','é ou está','é ou está','somos ou estamos','são ou estão','são ou estão'),B('fui ou estive','foi ou esteve','foi ou esteve','fomos ou estivemos','foram ou estiveram','foram ou estiveram'),B('serei','será','será','seremos','serão','serão'),
'''Je suis brésilien.|Eu sou brasileiro.
Tu es prêt ?|Você está pronto?
Vous êtes ouvert le dimanche ?|Vocês abrem no domingo?''','''J'ai été très bien reçu.|Fui muito bem recebido.
Ça a été ?|Foi tudo bem?|O garçom pergunta isso quando você termina de comer.''','''Je serai là à neuf heures.|Estarei aí às nove.
Ce sera prêt vendredi.|Vai ficar pronto na sexta.''')
verbo('avoir','Avoir','ter','Serve também para idade, fome, frio e medo.',P("j'ai",'as','a','avons','avez','ont'),A('eu'),F('aur',"j'"),B('tenho','tem','tem','temos','têm','têm'),B('tive','teve','teve','tivemos','tiveram','tiveram'),B('terei','terá','terá','teremos','terão','terão'),
'''J'ai faim.|Estou com fome.|Literalmente “tenho fome”.
Tu as raison.|Você tem razão.
Vous avez une carte de visite ?|Você tem um cartão de visita?''','''J'ai eu un problème ce matin.|Tive um problema esta manhã.|“Eu” aqui soa só “ü”.
On a eu de la chance.|A gente teve sorte.''','''J'aurai la réponse demain.|Terei a resposta amanhã.
Vous aurez votre site en deux semaines.|Você terá o seu site em duas semanas.''')
verbo('aller','Aller','ir','No passado usa “être”: je suis allé.',P('je vais','vas','va','allons','allez','vont'),"je suis allé,tu es allé,il est allé,nous sommes allés,vous êtes allés,ils sont allés",F('ir',"j'"),B('vou','vai','vai','vamos','vão','vão'),B('fui','foi','foi','fomos','foram','foram'),B('irei','irá','irá','iremos','irão','irão'),
'''Je vais au travail en tram.|Eu vou ao trabalho de bonde.
Ça va bien, et vous ?|Tudo bem, e você?
On y va ?|Vamos?''','''Je suis allé à la commune.|Eu fui à comuna.
Nous sommes allés au restaurant.|Nós fomos ao restaurante.''','''J'irai vous voir lundi.|Irei te ver segunda.
Ça ira mieux demain.|Amanhã vai estar melhor.''')
verbo('faire','Faire','fazer','“Vous faites”, e não “vous faisez”.',P('je fais','fais','fait','faisons','faites','font'),A('fait'),F('fer'),B('faço','faz','faz','fazemos','fazem','fazem'),B('fiz','fez','fez','fizemos','fizeram','fizeram'),B('farei','fará','fará','faremos','farão','farão'),
'''Je fais des sites internet.|Eu faço sites.
Il fait froid aujourd'hui.|Está frio hoje.
Vous faites quoi dans la vie ?|O que você faz da vida?''','''J'ai fait une erreur.|Eu cometi um erro.
On a fait les photos hier.|A gente fez as fotos ontem.''','''Je ferai le nécessaire.|Farei o que for preciso.
On fera ça ensemble.|A gente fará isso junto.''')
verbo('vouloir','Vouloir','querer','Para pedir com educação, use “je voudrais”.',P('je veux','veux','veut','voulons','voulez','veulent'),A('voulu'),F('voudr'),B('quero','quer','quer','queremos','querem','querem'),B('quis','quis','quis','quisemos','quiseram','quiseram'),B('vou querer','vai querer','vai querer','vamos querer','vão querer','vão querer'),
'''Je voudrais un café, s'il vous plaît.|Eu queria um café, por favor.
Vous voulez un sac ?|Quer uma sacola?
Tu veux venir avec nous ?|Quer vir com a gente?''','''Je n'ai pas voulu vous déranger.|Eu não quis te incomodar.
Il a voulu payer.|Ele quis pagar.''','''Vous voudrez voir un exemple ?|Vai querer ver um exemplo?
Ils voudront changer la couleur.|Eles vão querer mudar a cor.''')
verbo('pouvoir','Pouvoir','poder, conseguir','',P('je peux','peux','peut','pouvons','pouvez','peuvent'),A('pu'),F('pourr'),B('posso','pode','pode','podemos','podem','podem'),B('pude','pôde','pôde','pudemos','puderam','puderam'),B('poderei','poderá','poderá','poderemos','poderão','poderão'),
'''Je peux vous aider ?|Posso ajudar?
Vous pouvez répéter ?|Pode repetir?
On peut se tutoyer ?|A gente pode se tratar por “tu”?''','''Je n'ai pas pu venir.|Não consegui vir.
Vous avez pu regarder ma proposition ?|Conseguiu olhar a minha proposta?''','''Je pourrai passer mardi.|Poderei passar na terça.
Vos clients pourront réserver en ligne.|Seus clientes poderão reservar pela internet.''')
verbo('devoir','Devoir','dever, ter que','Serve para obrigação e para dívida.',P('je dois','dois','doit','devons','devez','doivent'),A('dû'),F('devr'),B('devo','deve','deve','devemos','devem','devem'),B('tive que','teve que','teve que','tivemos que','tiveram que','tiveram que'),B('terei que','terá que','terá que','teremos que','terão que','terão que'),
'''Je dois partir.|Tenho que ir embora.
Je vous dois combien ?|Quanto eu te devo?
Vous devez signer ici.|Você tem que assinar aqui.''','''J'ai dû annuler.|Tive que cancelar.
Il a dû oublier.|Ele deve ter esquecido.''','''On devra attendre un peu.|Teremos que esperar um pouco.
Vous devrez payer un acompte.|Você terá que pagar um sinal.''')
verbo('prendre','Prendre','pegar, tomar','Transporte, comida, remédio e horário usam “prendre”.',P('je prends','prends','prend','prenons','prenez','prennent'),A('pris'),F('prendr'),B('pego','pega','pega','pegamos','pegam','pegam'),B('peguei','pegou','pegou','pegamos','pegaram','pegaram'),B('pegarei','pegará','pegará','pegaremos','pegarão','pegarão'),
'''Je prends le métro tous les jours.|Eu pego o metrô todo dia.
Je prends le plat du jour.|Vou querer o prato do dia.
Vous prenez la carte ?|Vocês aceitam cartão?''','''J'ai pris rendez-vous.|Marquei horário.
On a pris du retard.|A gente se atrasou.''','''Je prendrai des photos du salon.|Vou tirar fotos do salão.
Ça prendra une heure.|Vai levar uma hora.''')
verbo('venir','Venir','vir','No passado usa “être”: je suis venu.',P('je viens','viens','vient','venons','venez','viennent'),"je suis venu,tu es venu,il est venu,nous sommes venus,vous êtes venus,ils sont venus",F('viendr'),B('venho','vem','vem','vimos','vêm','vêm'),B('vim','veio','veio','viemos','vieram','vieram'),B('virei','virá','virá','viremos','virão','virão'),
'''Je viens du Brésil.|Eu venho do Brasil.
Je viens d'arriver.|Acabei de chegar.|“Venir de” é “acabar de”.
Tu viens avec moi ?|Você vem comigo?''','''Je suis venu pour le travail.|Eu vim a trabalho.
Elle est venue hier.|Ela veio ontem.''','''Je viendrai avec un collègue.|Virei com um colega.
Ils viendront à midi.|Eles virão ao meio-dia.''')
verbo('savoir','Savoir','saber','Na Bélgica, também se usa no lugar de “poder”.',P('je sais','sais','sait','savons','savez','savent'),A('su'),F('saur'),B('sei','sabe','sabe','sabemos','sabem','sabem'),B('soube','soube','soube','soubemos','souberam','souberam'),B('saberei','saberá','saberá','saberemos','saberão','saberão'),
'''Je ne sais pas.|Eu não sei.|Falando rápido, vira “chépá”.
Tu sais où c'est ?|Você sabe onde é?
Vous savez me dire le prix ?|Pode me dizer o preço?|Jeito belga. Na França: “vous pouvez”.''','''Je n'ai pas su répondre.|Eu não soube responder.
On a su la vérité.|A gente soube a verdade.''','''Je saurai demain matin.|Saberei amanhã de manhã.
Vous saurez tout de suite.|Você saberá na hora.''')
verbo('parler','Parler','falar','Modelo dos verbos em -er, que são a maioria. Aprendeu este, aprendeu centenas.',P('je parle','parles','parle','parlons','parlez','parlent'),A('parlé'),F('parler'),B('falo','fala','fala','falamos','falam','falam'),B('falei','falou','falou','falamos','falaram','falaram'),B('falarei','falará','falará','falaremos','falarão','falarão'),
'''Je parle un peu français.|Eu falo um pouco de francês.
Vous parlez trop vite pour moi.|Você fala rápido demais para mim.
On parle de quoi ?|A gente está falando de quê?''','''J'ai parlé avec le patron.|Falei com o dono.
Nous avons parlé du prix.|Falamos do preço.''','''Je parlerai mieux dans six mois.|Falarei melhor em seis meses.
On parlera de tout ça lundi.|Falaremos disso tudo segunda.''')
verbo('finir','Finir','terminar','Modelo dos verbos em -ir, como choisir e réussir.',P('je finis','finis','finit','finissons','finissez','finissent'),A('fini'),F('finir'),B('termino','termina','termina','terminamos','terminam','terminam'),B('terminei','terminou','terminou','terminamos','terminaram','terminaram'),B('terminarei','terminará','terminará','terminaremos','terminarão','terminarão'),
'''Je finis à dix-huit heures.|Eu termino às seis da tarde.
Vous finissez quand ?|Quando você termina?
Il finit son café.|Ele está terminando o café.''','''J'ai fini !|Terminei!
On a fini le chantier.|Terminamos a obra.''','''Je finirai ce soir.|Terminarei hoje à noite.
Nous finirons avant l'été.|Terminaremos antes do verão.''')
mod('estetica','Trabalho','Estética','Salão, barbearia, cílios e unhas.',
('Objetos e serviços','','''
les ciseaux|a tesoura|Em francês é sempre plural.
le peigne|o pente
la brosse|a escova
le sèche-cheveux|o secador
la tondeuse|a máquina de cortar
le miroir|o espelho
le fauteuil|a poltrona
la serviette|a toalha|No restaurante, é o guardanapo.
le shampoing|o xampu
la coloration|a coloração
la coupe|o corte
la barbe|a barba
les cheveux|os cabelos
les ongles|as unhas
les cils|os cílios|O l se fala: “sil”.
le vernis|o esmalte'''),
('Frases','','''
Vous avez rendez-vous ?|Tem horário marcado?
Vous prenez encore de nouvelles clientes ?|Vocês ainda aceitam clientes novas?
Beaucoup de clientes annulent au dernier moment ?|Muitas clientes cancelam em cima da hora?
Vos clientes peuvent réserver le soir.|Suas clientes podem marcar à noite.'''))
mod('obra','Trabalho','Obra','Ferramentas, material e canteiro.',
('Objetos','','''
le marteau|o martelo
le clou|o prego|O plural é “les clous”.
la vis|o parafuso|O s se fala: “viss”.
le tournevis|a chave de fenda
la perceuse|a furadeira
l'échelle|a escada de mão
le casque|o capacete
le mur|a parede
le plafond|o teto
le sol|o chão
le carrelage|o piso de cerâmica
la peinture|a pintura ou a tinta
le plâtre|o gesso
le ciment|o cimento
le tuyau|o cano
le chantier|a obra, o canteiro
le devis|o orçamento|O s não se fala: “deví”.'''),
('Frases','','''
Vous faites quel type de travaux ?|Que tipo de obra vocês fazem?
Vous envoyez vos devis comment ?|Como vocês mandam os orçamentos?
Le chantier dure combien de temps ?|A obra dura quanto tempo?
Montrez vos chantiers avant et après.|Mostre as suas obras antes e depois.'''))
mod('comida','Trabalho','Comida','Restaurante, café e entrega.',
('Objetos','','''
la table|a mesa
la chaise|a cadeira
l'assiette|o prato de louça
le verre|o copo
la fourchette|o garfo
le couteau|a faca
la cuillère|a colher
la carte|o cardápio|“Le menu” é a refeição com preço fechado.
l'addition|a conta
la cuisine|a cozinha
le four|o forno
le plat du jour|o prato do dia
la boisson|a bebida
la commande|o pedido
la livraison|a entrega
le serveur|o garçom'''),
('Frases','','''
L'addition, s'il vous plaît.|A conta, por favor.
Sur place ou à emporter ?|Para comer aqui ou para levar?
Vous faites des livraisons ?|Vocês fazem entrega?
Vos clients voient la carte sur leur téléphone.|Seus clientes veem o cardápio no celular.'''))
mod('vender','Trabalho','Vender o seu serviço','Da porta até o próximo passo.',
('Chegar','','''
Bonjour, je m'appelle Igor.|Bom dia, eu me chamo Igor.
Vous avez deux minutes ?|Você tem dois minutinhos?
Le patron est là ?|O dono está?
Je crée des sites et des applications pour les commerces du quartier.|Eu crio sites e aplicativos para os comércios do bairro.'''),
('Conversar','','''
Comment vos clients vous trouvent ?|Como os seus clientes te encontram?
Vous perdez du temps au téléphone ?|Você perde tempo no telefone?
Je peux vous montrer un exemple ?|Posso te mostrar um exemplo?
Vos clients réservent en ligne, même la nuit.|Seus clientes reservam pela internet, até de noite.'''),
('Responder','','''
Je comprends, vous êtes occupé.|Entendo, você está ocupado.
Je peux repasser quand ?|Quando eu posso passar de novo?
Je vous envoie le prix par message.|Eu te mando o preço por mensagem.
Mon français n'est pas parfait, mais mon travail est sérieux.|Meu francês não é perfeito, mas o meu trabalho é sério.'''),
('Fechar','','''
On commence quand ?|Quando a gente começa?
Je vous laisse ma carte.|Deixo o meu cartão.
Merci pour votre temps, à bientôt !|Obrigado pelo seu tempo, até breve!'''))
mod('girias','Rua','Gírias','O que não vem no livro, com explicação.',
('Só na Bélgica','','''
À tantôt !|Até mais tarde!|Você se vê de novo no mesmo dia.
Il drache !|Está caindo o mundo!|“Une drache” é chuva forte. Francês não entende.
Quel brol !|Que bagunça!|“Brol” é bagunça ou tralha. Vem do dialeto de Bruxelas.
Non, peut-être !|Claro que sim!|Ironia de Bruxelas: diz “não, talvez” para dizer sim.
Je t'appelle sur ton GSM.|Te ligo no celular.|GSM é celular. Na França: “portable”.
Il habite dans un kot.|Ele mora em um quarto de estudante.|“Kot” é quarto alugado para estudante.
Il faut faire la file.|Tem que fazer fila.|Na França: “faire la queue”.'''),
('Do dia a dia','Informais, mas pode usar com conhecidos.','''
Ça marche !|Fechado! Combinado!|Literalmente “isso anda”.
Laisse tomber.|Deixa para lá.
C'est chouette !|Que legal!|“Chouette” também é coruja.
J'en ai marre.|Estou de saco cheio.
Je suis crevé.|Estou morto de cansaço.|“Crevé” é furado, como pneu.
J'ai du boulot.|Tenho trabalho.|“Boulot” é trabalho, serviço.
C'est quoi, ce truc ?|O que é esse negócio?|“Truc” é coisa, treco.
Ça coûte une blinde.|Custa uma fortuna.
T'inquiète.|Relaxa, não se preocupe.'''),
('Bem informais','Só com amigos. Nunca com cliente.','''
C'est un mec sympa.|É um cara legal.|“Mec” é cara, sujeito.
Je kiffe cette musique.|Eu curto demais essa música.|“Kiffer” vem do árabe.
C'est un truc de ouf !|É coisa de louco!|“Ouf” é “fou” ao contrário. Isso se chama verlan.
J'ai plus de fric.|Estou sem grana.|“Fric” é grana. Aqui “plus” quer dizer “não mais”: o s não se fala.
C'est relou.|Que saco, que chato.|“Lourd” ao contrário.'''))
ID=lambda t:'x'+hashlib.sha1(t.encode()).hexdigest()[:8]
TODOS={}
for m in M:
    for _,_,it in m['secs']:
        for t,*_r in it: TODOS[ID(t)]=t
if __name__=='__main__':
    print(len(M),'módulos',sum(len(i) for m in M for *_,i in m['secs']),'itens',len(TODOS),'áudios')
