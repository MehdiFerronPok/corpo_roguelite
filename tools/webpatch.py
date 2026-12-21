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
R("const IC={", "const IC={gear:'<circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1\"/>',")
R("${f('sub','Galerie des soumis',Object.keys(meta.subs||{}).length+'','users',1)}</nav>",
  "${f('sub','Galerie des soumis',Object.keys(meta.subs||{}).length+'','users',1)}${f('opt','Sauvegarde et infos','','gear')}</nav>")
R("if(S.folder==='sub')return subGal();", "if(S.folder==='sub')return subGal();if(S.folder==='opt')return optPage();")
R("full=S.folder==='gal'||S.folder==='sub'||", "full=S.folder==='gal'||S.folder==='sub'||S.folder==='opt'||")
R("document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>folder(b.dataset.f));",
  "document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>folder(b.dataset.f));bindOpt();")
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

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
