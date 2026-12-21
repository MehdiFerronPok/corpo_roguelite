#!/usr/bin/env python3
"""Turn the artifact version of the game into the web edition (GitHub Pages)."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def R(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:80], c)
    s = s.replace(a, b)

GC = 'corporoguelite'

# --- head: description, social cards, favicon, self-hosted fonts, analytics
i = s.index('<meta name="claude:search"'); j = s.index('>', i) + 1
s = s[:i] + '''<meta name="description" content="Corpo Roguelite : un roguelike narratif et satirique, gratuit, qui se joue dans une fausse messagerie d'entreprise. Stagiaire chez CorpoKai, gravis les échelons et soumets tout le monde.">
<meta property="og:title" content="Corpo Roguelite">
<meta property="og:description" content="Stagiaire chez CorpoKai, gravis les échelons et soumets tout le monde. Un roguelike satirique gratuit, dans ta boîte mail.">
<meta property="og:type" content="website">
<meta name="theme-color" content="#1a3fd1">
<link rel="icon" href="favicon.svg" type="image/svg+xml">''' + s[j:]
R('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
R('<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">',
  '<script>try{if(localStorage.getItem("skipgc")!=="t"){var g=document.createElement("script");g.async=1;g.src="https://gc.zgo.at/count.js";g.dataset.goatcounter="https://%s.goatcounter.com/count";document.head.appendChild(g)}}catch(e){}</script>' % GC)
faces = ''.join("@font-face{font-family:%s;font-style:normal;font-weight:%d;font-display:swap;src:url(fonts/%s-latin-%d-normal.woff2) format('woff2')}\n" % (f, w, f.lower(), w)
                for f, ws in (('Archivo', (500, 700, 800)), ('Inter', (400, 500, 600))) for w in ws)
faces += ".svbox{width:100%;box-sizing:border-box;font:12px/1.4 ui-monospace,Menlo,Consolas,monospace;padding:8px;border:1px solid var(--line);border-radius:8px;background:var(--sunk);color:inherit;resize:vertical;margin:6px 0}\n"
faces += ".stars{display:flex;gap:6px;margin:8px 0 4px}.stars button{font-size:30px;line-height:1;width:44px;height:44px;border:1px solid var(--line2);border-radius:10px;background:var(--panel);color:var(--line2);cursor:pointer;padding:0}.stars button.on{color:#e0a400;border-color:#e0a400}.stars button:focus-visible{outline:2px solid var(--brand);outline-offset:2px}\n"
faces += "#fbTx{font:14px/1.5 Inter,system-ui,sans-serif}\n"
faces += ".lnk{background:none;border:0;padding:0;color:var(--brand);text-decoration:underline;cursor:pointer;font:inherit}\n"
faces += ".svopt{display:flex;gap:8px;align-items:center;font-size:14px;margin:6px 0 14px}.svopt input{width:18px;height:18px}\n"
faces += ".sheet a,.status a{color:var(--brand)}.status .lg{margin-left:auto}\n"
R('<style>\n', '<style>\n' + faces)

# --- run save, analytics helpers, toast
R("const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(meta))}catch(e){}};",
  "const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(meta))}catch(e){}};\n"
  "const RUNKEY=KEY+'-run';let _st=0;const saveRun=()=>{clearTimeout(_st);_st=setTimeout(()=>{try{localStorage.setItem(RUNKEY,JSON.stringify(S))}catch(e){}},250)};\n"
  "const GC_ON=()=>{try{return localStorage.getItem('skipgc')!=='t'}catch(e){return false}};\n"
  "const track=(p,t)=>{try{if(GC_ON()&&window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:'evt/'+p,title:t||p,event:true})}catch(e){}};\n"
  "let _tt=0;const note=m=>{const t=document.getElementById('toast');if(!t)return;t.textContent=m;t.classList.add('on');clearTimeout(_tt);_tt=setTimeout(()=>t.classList.remove('on'),2600)};")
R("function render(){\n", "function render(){\nsaveRun();\n")
R("cyc=[1,2,3].includes(cyc)?cyc:(meta.cycle||1);", "cyc=[1,2,3].includes(cyc)?cyc:(meta.cycle||1);track('partie/cycle-'+cyc,'Partie lancée, cycle '+cyc);")
R("function finish(e){if(e==='promo'){S.scr='promo';",
  "function finish(e){if(e==='promo'){track('epreuve/c'+S.cyc+'-e'+(S.lv+1),'Épreuve réussie, cycle '+S.cyc+', échelon '+(S.lv+1));S.scr='promo';")
R("const before=kitOn();S.end=e;", "track('fin/'+e,'Fin : '+(END[e]&&END[e].t||e));const before=kitOn();S.end=e;")

# --- boot: resume the run in progress
R("const boot=d=>{if(d&&d.S&&d.S.inbox&&'lv' in d.S)S=d.S;else start();render();snap()};",
  "const boot=d=>{if(d&&d.S&&d.S.inbox&&'lv' in d.S)S=d.S;else{let r=null;try{r=JSON.parse(localStorage.getItem(RUNKEY)||'null')}catch(e){}if(r&&r.inbox&&'lv' in r)S=r;else start()}render();snap()};")

# --- "Sauvegarde & infos" folder
R("const IC={", "const IC={star:'<path d=\"M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z\"/>',gear:'<circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1\"/>',")
R("${f('sub','Galerie des soumis',Object.keys(meta.subs||{}).length+'','users',1)}</nav>",
  "${f('sub','Galerie des soumis',Object.keys(meta.subs||{}).length+'','users',1)}${f('avis','Donner ton avis','','star')}${f('opt','Sauvegarde et infos','','gear')}</nav>")
R("if(S.folder==='sub')return subGal();", "if(S.folder==='sub')return subGal();if(S.folder==='opt')return optPage();if(S.folder==='avis')return avisPage();")
R("full=S.folder==='gal'||S.folder==='sub'||", "full=S.folder==='gal'||S.folder==='sub'||S.folder==='opt'||S.folder==='avis'||")
R("document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>folder(b.dataset.f));",
  "document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>folder(b.dataset.f));bindOpt();bindAvis();")
R("function folder(f){", r'''function optPage(){return `<div class="sheet"><h1 class="subj">Sauvegarde et informations</h1>
<h2 class="sh">Ta sauvegarde</h2><p class="small">Ta progression (fins trouvées, cycles débloqués, galeries, objets de départ et partie en cours) est enregistrée automatiquement dans ce navigateur, sur cet appareil. Rien n'est envoyé sur un serveur. Pour continuer sur un autre appareil ou un autre navigateur, copie ton code de sauvegarde et colle-le là-bas.</p>
<label class="small" for="svCode">Ton code de sauvegarde</label><textarea id="svCode" class="svbox" rows="4" readonly></textarea>
<div class="row"><button class="go" id="svCopy" type="button">Copier mon code</button></div>
<label class="small" for="svIn">Charger un code venu d'un autre appareil</label><textarea id="svIn" class="svbox" rows="3" placeholder="Colle ici ton code de sauvegarde"></textarea>
<div class="row"><button class="go alt" id="svLoad" type="button">Charger ce code</button><button class="go alt" id="svDel" type="button">Effacer ma sauvegarde</button></div>
<h2 class="sh">Statistiques anonymes</h2><p class="small">Pour savoir si le jeu plaît, nous comptons les visites et quelques étapes de jeu (partie lancée, épreuve réussie, fin atteinte), sans cookie, sans compte et sans donnée qui permette de t'identifier. <a href="confidentialite.html">En savoir plus</a>.</p>
<label class="svopt"><input type="checkbox" id="svGc" ${GC_ON()?'checked':''}> Participer aux statistiques anonymes</label>
<h2 class="sh">Informations</h2><p class="small"><a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Confidentialité</a> · <a href="cgu.html">Conditions d'utilisation</a></p>
<p class="small">Corpo Roguelite est une œuvre de fiction satirique. CorpoKai, ses salariés, ses actionnaires et le Président qui apparaît dans le jeu sont inventés. Toute ressemblance avec des personnes ou des entreprises existantes serait fortuite.</p>
<div class="row"><button class="go" data-f="in" type="button">Retour à la boîte</button></div></div>`}
function bindOpt(){const c=$('svCode');if(!c)return;try{c.value=btoa(unescape(encodeURIComponent(JSON.stringify({v:1,m:meta,s:S}))))}catch(e){c.value=''}
$('svCopy').onclick=()=>{c.select();const ok=()=>note('Code copié. Colle-le sur ton autre appareil.');try{navigator.clipboard.writeText(c.value).then(ok,()=>{document.execCommand('copy');ok()})}catch(e){document.execCommand('copy');ok()}};
$('svLoad').onclick=()=>{try{const d=JSON.parse(decodeURIComponent(escape(atob($('svIn').value.replace(/\s+/g,'')))));if(!d||!d.m||!d.m.ends)throw 0;meta=d.m;save();if(d.s&&d.s.inbox&&'lv' in d.s)S=d.s;else start(meta.cycle||1);S.folder='in';S.open=null;render();note('Sauvegarde chargée.')}catch(e){note('Ce code ne fonctionne pas. Vérifie qu\'il est complet.')}};
let arm=0;$('svDel').onclick=()=>{if(!arm){arm=1;$('svDel').textContent='Confirmer : tout effacer';return}clearTimeout(_st);try{localStorage.removeItem(KEY);localStorage.removeItem(RUNKEY)}catch(e){}location.reload()};
$('svGc').onchange=e=>{try{if(e.target.checked)localStorage.removeItem('skipgc');else localStorage.setItem('skipgc','t')}catch(x){}note(e.target.checked?'Merci ! Statistiques anonymes activées.':'Statistiques désactivées sur cet appareil.')}}
function folder(f){''')

# --- legal links in the desktop status bar
R("<span>Sauvegarde automatique</span>`}",
  "<span>Sauvegarde automatique</span><span class=\"lg\"><a href=\"mentions-legales.html\">Mentions légales</a> · <a href=\"confidentialite.html\">Confidentialité</a> · <a href=\"cgu.html\">CGU</a></span>`}")

# --- "Nouvelle partie" always asks first, so one click never wipes a run
R("$('bNew').onclick=()=>{if((meta.cycle||1)>1&&S.scr!=='newgame'){S.prevScr=S.scr;S.scr='newgame';S.folder='in';render();snap()}else start(1)};",
  "$('bNew').onclick=()=>{if(S.scr!=='newgame'){S.prevScr=S.scr;S.scr='newgame';S.folder='in';render();snap()}};")
R("<p>Tu as débloqué ${cy} cycles. Tu peux recommencer à n'importe lequel. ",
  "<p>${cy>1?`Tu as débloqué ${cy} cycles. Tu peux recommencer à n'importe lequel.`:'Le cycle 2 se débloque en devenant PDG.'} ")
R("t:'Quel cycle veux-tu jouer ?'", "t:cy>1?'Quel cycle veux-tu jouer ?':'Recommencer depuis le stage ?'")

# --- discreet rating and feedback ("Donner ton avis" folder)
MAILTO = 'contact@corporoguelite.fr'
R("function folder(f){", r"""function avisPage(){const r=(meta.rate&&meta.rate.n)||0,lab=['','Pas pour moi','Bof','Sympa','Très bien','Génial'];
return `<div class="sheet"><h1 class="subj">Ton avis sur Corpo Roguelite</h1>
<p class="small">Le jeu est gratuit et fait par une seule personne. Ta note et tes remarques aident à savoir quoi améliorer. Ça prend une minute.</p>
<h2 class="sh">Ta note</h2><div class="stars" role="radiogroup" aria-label="Note de 1 à 5">${[1,2,3,4,5].map(n=>`<button type="button" role="radio" aria-checked="${n===r}" aria-label="${n} sur 5 : ${lab[n]}" data-rt="${n}" class="${n<=r?'on':''}">★</button>`).join('')}</div>
<p class="small" id="rtLab">${r?`Ta note : ${r}/5 (${lab[r]}). Tu peux la changer quand tu veux.`:'Touche une étoile.'}</p>
<h2 class="sh">Une remarque, un bug, une idée ?</h2>
<label class="small" for="fbTx">Ton message</label><textarea id="fbTx" class="svbox" rows="5" maxlength="1500" placeholder="Ce qui t'a fait rire, ce qui t'a agacé, un mail qui bugue, un perso que tu aimerais voir…"></textarea>
<div class="row"><button class="go" id="fbGo" type="button">Envoyer par e-mail</button></div>
<p class="small">Le bouton ouvre ta messagerie avec le message prêt à partir : tu vois tout avant d'envoyer. Si rien ne s'ouvre, écris à <b>${'""" + MAILTO + r"""'}</b> <button class="lnk" id="fbCp" type="button">(copier l'adresse)</button>. Ton adresse e-mail ne sert qu'à te répondre. <a href="confidentialite.html">En savoir plus</a>.</p>
<div class="row"><button class="go alt" data-f="in" type="button">Retour à la boîte</button></div></div>`}
function bindAvis(){if(!$('fbGo'))return;const lab=['','Pas pour moi','Bof','Sympa','Très bien','Génial'];
document.querySelectorAll('[data-rt]').forEach(b=>b.onclick=()=>{const n=+b.dataset.rt,old=meta.rate&&meta.rate.n;meta.rate={n,d:new Date().toISOString().slice(0,10)};save();if(n!==old)track('note/'+n,'Note '+n+'/5');
document.querySelectorAll('[data-rt]').forEach(x=>{const k=+x.dataset.rt;x.classList.toggle('on',k<=n);x.setAttribute('aria-checked',k===n)});$('rtLab').textContent=`Ta note : ${n}/5 (${lab[n]}). Tu peux la changer quand tu veux.`;note('Merci pour ta note !')});
$('fbGo').onclick=()=>{const t=$('fbTx').value.trim();if(!t){note('Écris d\'abord ton message.');$('fbTx').focus();return}
const r=meta.rate&&meta.rate.n,info=`\n\n--\nNote : ${r?r+'/5':'non donnée'} · cycle ${S.cyc||1} · échelon ${(S.lv||0)+1} · fins trouvées : ${Object.keys(meta.ends||{}).length}`;
location.href='mailto:""" + MAILTO + r"""?subject='+encodeURIComponent('Avis sur Corpo Roguelite')+'&body='+encodeURIComponent(t+info);track('retour','Retour envoyé par e-mail')};
$('fbCp').onclick=()=>{const ok=()=>note('Adresse copiée.');try{navigator.clipboard.writeText('""" + MAILTO + r"""').then(ok,()=>note('""" + MAILTO + r"""'))}catch(e){note('""" + MAILTO + r"""')}}}
function folder(f){""")
# a single quiet invitation on end screens, until the player has rated
R("${unl}${meta.runs===1&&!S.cont?", "${unl}${!(meta.rate&&meta.rate.n)&&!S.cont?'<p class=\"small\">Ça te plaît ? <button class=\"lnk\" data-f=\"avis\" type=\"button\">Note le jeu en un clic</button>.</p>':''}${meta.runs===1&&!S.cont?")
# the rating page opens from anywhere, end screens included
R("function reader(){\n", "function reader(){\nif(S.folder==='avis')return avisPage();\n")
# status bar link
R('<a href="cgu.html">CGU</a></span>`}', '<a href="cgu.html">CGU</a> · <button class="lnk" data-f="avis" type="button">Donner ton avis</button></span>`}')

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
