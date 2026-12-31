import json,sys
sys.path.insert(0,'/home/claude/gen')
from data import FR,EN
N=[("J'aimerais poser une question.","Eu gostaria de fazer uma pergunta.","Pergunta se “coloca”: poser une question."),
("Où est passé le reste ?","Cadê o resto?","Literalmente: por onde passou o resto?"),
("Cela tombe bien : nous aussi.","Que bom, nós também.","“Ça tombe bien” = veio na hora certa."),
("C'est une histoire de fous.","É uma história de louco.","O s de “fous” não se fala. Soa “fu”."),
("On ne change pas une équipe qui gagne !","Em time que está ganhando não se mexe!","Ditado igualzinho ao nosso."),
("Je vous souhaite bonne chance !","Eu te desejo boa sorte!","“Chance” em francês é sorte."),
("Je ne bougerai pas.","Eu não vou sair daqui.","“Bouger” é se mexer, sair do lugar."),
("Tu ne peux pas faire cela !","Você não pode fazer isso!","Na conversa, “cela” quase sempre vira “ça”."),
("C'est l'un ou l'autre !","É um ou outro!","Fale tudo junto: “sé-lã-nu-lotr”."),
("Pourquoi êtes-vous toujours aussi énervé ?","Por que você está sempre tão irritado?","“Énervé” é irritado, não nervoso de ansioso."),
("Mais vous me devez deux euros !","Mas você me deve dois euros!","Ligue: “dê-zerrô”."),
("Je partage son point de vue.","Eu penso como ele.","“Son” vale para dele e dela.")]
def L(a): return [dict(id=k,s=s,t=t,p=p,d=d) for k,s,t,p,d in a if s!='conversa']
fr=L(FR)+[dict(id=f'n{i+1}',s='nativa',t=t,p=p,d=d) for i,(t,p,d) in enumerate(N)]
conv=dict(
fr=[dict(id='boulangerie',n='Na padaria',l=[
 dict(q='Atendente',a='v1',t="Bonjour, c'est à vous ? Je vous sers quoi ?",p='Bom dia, é a sua vez? O que vai querer?',c='“C\'est à vous ?” é “é a sua vez?”. No balcão, você ouve isso toda hora.'),
 dict(q='Igor',t="Bonjour, je voudrais deux croissants, s'il vous plaît.",p='Bom dia, eu queria dois croissants, por favor.',c='“Je voudrais” é mais educado que “je veux”, que soa como ordem.'),
 dict(q='Atendente',a='v2',t="Voilà. Et avec ça ?",p='Aqui está. Mais alguma coisa?',c='“Et avec ça ?” não é “com isso?”. É a pergunta padrão para saber se você quer mais algo.'),
 dict(q='Igor',t="C'est tout, merci.",p='Só isso, obrigado.',c='Resposta pronta para guardar. Vale em qualquer loja.'),
 dict(q='Atendente',a='v3',t="Alors, ça fait quatre euros septante. Merci, à tantôt !",p='Então, são quatro euros e setenta. Obrigada, até logo!',c='“Septante” é 70 na Bélgica. Na França, dizem “soixante-dix”. “À tantôt” também é bem belga: “até logo”.')])],
en=[dict(id='cafe',n='No café',l=[
 dict(q='Atendente',a='v1',t="Hi there! What can I get you?",p='Oi! O que vai querer?',c='“What can I get you?” é o jeito mais comum de um atendente perguntar o seu pedido.'),
 dict(q='Igor',t="Can I get a flat white, please?",p='Me vê um flat white, por favor?',c='“Can I get” é natural no balcão. “I want” soa seco.'),
 dict(q='Atendente',a='v2',t="Sure. For here, or to go?",p='Claro. Para tomar aqui ou para levar?',c='No Reino Unido você também ouve “eat in or take away?”.'),
 dict(q='Igor',t="To go, thanks.",p='Para levar, obrigado.',c='Curto e educado. Não precisa montar a frase inteira.'),
 dict(q='Atendente',a='v3',t="That'll be four fifty. Tap whenever you're ready.",p='São quatro e cinquenta. Pode aproximar o cartão quando quiser.',c='“Tap” é aproximar o cartão na maquininha.')])])
open('/home/claude/languages/data.js','w').write('const FRASES='+json.dumps(dict(fr=fr,en=L(EN)),ensure_ascii=False,indent=1)+';\nconst CONVERSAS='+json.dumps(conv,ensure_ascii=False,indent=1)+';\n')
print(len(fr),len(L(EN)))
