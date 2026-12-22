#!/usr/bin/env python3
"""Generate the legal pages of Corpo Roguelite."""
import os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/MehdiFerronPok/corpo_roguelite'
CONTACT = '<a href="mailto:contact@corporoguelite.fr">contact@corporoguelite.fr</a>'
UPDATED = '21 décembre 2026'

CSS = """@font-face{font-family:Archivo;font-weight:800;font-display:swap;src:url(fonts/archivo-latin-800-normal.woff2) format('woff2')}
@font-face{font-family:Inter;font-weight:400;font-display:swap;src:url(fonts/inter-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:Inter;font-weight:600;font-display:swap;src:url(fonts/inter-latin-600-normal.woff2) format('woff2')}
:root{color-scheme:light dark;--bg:light-dark(#e7eaf1,#0b0e15);--panel:light-dark(#fff,#151925);--ink:light-dark(#141a2b,#e8ebf3);--mut:light-dark(#5a6378,#9aa3b8);--line:light-dark(#dde2ec,#262c3b);--brand:light-dark(#1d3fc4,#8aa2ff)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif}
header{background:#1d3fc4;color:#fff;padding:14px 20px;display:flex;gap:12px;align-items:center}
header .mark{width:32px;height:32px;border-radius:8px;background:#fff;color:#1d3fc4;display:grid;place-items:center;font:800 17px Archivo,sans-serif}
header a{color:#fff;text-decoration:none;font-weight:600}
main{max-width:760px;margin:24px auto;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:28px 32px}
h1{font:800 30px/1.2 Archivo,sans-serif;margin:0 0 6px}h2{font:800 19px/1.3 Archivo,sans-serif;margin:28px 0 6px}
.upd{color:var(--mut);font-size:14px;margin:0 0 18px}a{color:var(--brand)}
nav.f{max-width:760px;margin:0 auto 32px;padding:0 8px;font-size:14px;color:var(--mut)}nav.f a{margin-right:14px}
@media(max-width:600px){main{margin:0;border-radius:0;border-left:0;border-right:0;padding:20px 18px}}"""

def page(fname, title, body):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Corpo Roguelite</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<header><span class="mark">C</span><a href="./">← Retour au jeu</a></header>
<main>
<h1>{title}</h1>
<p class="upd">Dernière mise à jour : {UPDATED}</p>
{body}
</main>
<nav class="f"><a href="./">Jouer</a><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a><a href="cgu.html">Conditions d'utilisation</a></nav>
</body>
</html>
"""
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)

page('mentions-legales.html', 'Mentions légales', f"""
<h2>Éditeur du site</h2>
<p>Corpo Roguelite est un jeu gratuit, édité à titre non professionnel par une personne physique. Conformément à l'article 6, III, 2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique, l'éditeur a choisi de ne pas rendre publics son nom et son adresse ; ses éléments d'identification ont été communiqués à l'hébergeur.</p>
<p>Directeur de la publication : l'éditeur.</p>
<p>Contact : {CONTACT}.</p>

<h2>Hébergement</h2>
<p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. <a href="https://github.com">github.com</a></p>

<h2>Mesure d'audience</h2>
<p>Statistiques anonymes fournies par GoatCounter (<a href="https://www.goatcounter.com">goatcounter.com</a>), sans cookie. Détails dans la <a href="confidentialite.html">politique de confidentialité</a>.</p>

<h2>Propriété intellectuelle</h2>
<p>Le jeu, ses textes, ses personnages, ses illustrations et son code sont protégés par le droit d'auteur. Sauf autorisation écrite de l'éditeur, toute reproduction ou réutilisation en dehors du jeu est interdite. La consultation du code source sur GitHub ne vaut pas licence.</p>
<p>Polices : Archivo (The Archivo Project Authors) et Inter (The Inter Project Authors), sous licence SIL Open Font License 1.1, hébergées avec le site.</p>

<h2>Œuvre de fiction</h2>
<p>Corpo Roguelite est une satire humoristique du monde du travail. L'entreprise CorpoKai, ses salariés, ses actionnaires, ses administrateurs, les journalistes, les ministres et le Président de la République qui apparaissent dans le jeu sont entièrement inventés. Toute ressemblance avec des personnes, des entreprises ou des institutions existantes serait fortuite.</p>
""")

page('confidentialite.html', 'Politique de confidentialité', f"""
<p>En bref : pas de compte, pas de cookie, pas de publicité. Ta sauvegarde reste dans ton navigateur. Nous comptons seulement les visites et quelques étapes de jeu, de façon anonyme, pour savoir si le jeu plaît. Tu peux refuser ce comptage à tout moment dans le jeu. Si tu nous écris pour donner ton avis, nous recevons ton message et ton adresse e-mail, qui ne servent qu'à te répondre.</p>

<h2>Responsable du traitement</h2>
<p>L'éditeur du site (voir les <a href="mentions-legales.html">mentions légales</a>). Contact : {CONTACT}.</p>

<h2>Ta sauvegarde</h2>
<p>Ta progression (partie en cours, fins trouvées, cycles débloqués, galeries, objets de départ) est enregistrée dans le stockage local de ton navigateur (« localStorage », avec une copie de secours dans « IndexedDB »), sur ton appareil. Elle n'est jamais envoyée à l'éditeur ni à un serveur. Ce stockage est strictement nécessaire au service que tu demandes (sauvegarder ta partie) ; il ne nécessite donc pas de consentement (article 82 de la loi Informatique et Libertés).</p>
<p>Tu peux l'effacer à tout moment depuis le dossier « Sauvegarde et infos » du jeu, ou en effaçant les données de site de ton navigateur. Le code et le fichier de sauvegarde que tu peux copier ou télécharger dans le jeu contiennent uniquement ta progression ; ils restent chez toi et tu en fais ce que tu veux.</p>

<h2>Statistiques anonymes</h2>
<p><b>Finalité :</b> mesurer l'audience du jeu (nombre de visites, parties lancées, épreuves réussies, fins atteintes, note de 1 à 5 donnée au jeu) afin de savoir s'il plaît et de l'améliorer. Ces données ne servent à rien d'autre : pas de publicité, pas de profilage, pas de revente.</p>
<p><b>Outil :</b> GoatCounter, un service de statistiques conçu pour respecter la vie privée. Il ne dépose aucun cookie et n'utilise aucun identifiant persistant.</p>
<p><b>Données traitées :</b> la page ou l'étape de jeu, le site d'où tu viens, le type de navigateur et de système, la taille d'écran et le pays (déduit de l'adresse IP, qui n'est pas conservée). Pour ne pas compter deux fois une même visite, un identifiant temporaire, non réversible, est calculé puis supprimé au bout de quelques heures. L'éditeur n'a accès qu'à des totaux.</p>
<p><b>Base légale :</b> l'intérêt légitime de l'éditeur à connaître l'audience de son jeu (article 6.1.f du RGPD). Cette mesure est limitée à des statistiques anonymes, conformément aux conditions d'exemption de consentement définies par la CNIL pour les traceurs de mesure d'audience.</p>
<p><b>Durée de conservation :</b> 25 mois au maximum pour les statistiques.</p>
<p><b>Te retirer :</b> décoche « Participer aux statistiques anonymes » dans le dossier « Sauvegarde et infos » du jeu. Ton choix est retenu sur cet appareil.</p>
<p><b>Destinataire :</b> GoatCounter (<a href="https://www.goatcounter.com/help/privacy">politique de confidentialité de GoatCounter</a>), qui agit pour le compte de l'éditeur.</p>

<h2>Ta note et tes messages</h2>
<p><b>La note :</b> la note que tu donnes au jeu (de 1 à 5 étoiles) est enregistrée dans ton navigateur et comptée de façon anonyme dans les statistiques ci-dessus, avec les mêmes garanties et la même possibilité de refus. Elle n'est rattachée à aucune identité.</p>
<p><b>Les messages :</b> le bouton « Envoyer par e-mail » du dossier « Donner ton avis » ouvre ta propre messagerie avec un message prérempli ; rien n'est envoyé tant que tu ne l'envoies pas toi-même. Le message contient ton texte et quelques informations de jeu (ta note, ton cycle, ton échelon, le nombre de fins trouvées). En l'envoyant, tu transmets aussi ton adresse e-mail et ce que tu choisis d'écrire.</p>
<p><b>Finalité :</b> lire tes remarques pour améliorer le jeu et, si besoin, te répondre. Ton adresse n'est jamais utilisée pour de la prospection ni transmise à quiconque. <b>Base légale :</b> l'intérêt légitime de l'éditeur à recevoir les retours des joueurs et à y répondre (article 6.1.f du RGPD). <b>Durée de conservation :</b> le temps de traiter ta demande, et au plus 3 ans après ton dernier message. <b>Destinataires :</b> l'éditeur seul ; les messages sont hébergés par le service de messagerie d'OVH (OVH SAS, France). Tu peux demander à tout moment l'effacement de tes messages à {CONTACT}.</p>

<h2>Hébergement</h2>
<p>Le site est hébergé par GitHub Pages (GitHub, Inc., États-Unis). Comme tout hébergeur, GitHub enregistre l'adresse IP des visiteurs dans ses journaux techniques, pour des raisons de sécurité. L'éditeur n'a pas accès à ces journaux. Voir la <a href="https://docs.github.com/fr/site-policy/privacy-policies/github-general-privacy-statement">déclaration de confidentialité de GitHub</a>.</p>

<h2>Tes droits</h2>
<p>Tu disposes d'un droit d'accès, de rectification, d'effacement, d'opposition et de limitation sur les données qui te concernent. Hors des messages que tu choisis de nous envoyer, l'éditeur ne détient aucune donnée permettant de t'identifier : ces droits s'exercent donc pour l'essentiel directement dans le jeu (effacer ta sauvegarde, refuser les statistiques) ou en nous écrivant pour tes messages. Pour toute question : {CONTACT}. Tu peux aussi adresser une réclamation à la CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>
""")

page('cgu.html', "Conditions générales d'utilisation", f"""
<h2>1. Objet</h2>
<p>Les présentes conditions encadrent l'utilisation du jeu Corpo Roguelite, accessible gratuitement en ligne. Jouer vaut acceptation de ces conditions.</p>

<h2>2. Accès au jeu</h2>
<p>Le jeu est gratuit, sans inscription, sans achat et sans publicité. Il fonctionne dans un navigateur récent, sur ordinateur ou sur mobile. L'éditeur peut le modifier, le suspendre ou l'arrêter à tout moment, sans préavis ni indemnité.</p>

<h2>3. Contenu</h2>
<p>Corpo Roguelite est une satire humoristique, absurde et volontairement caricaturale du monde de l'entreprise. La « soumission » du jeu est un ressort comique. Le jeu évoque avec humour des situations de bureau, la politique, les médias, l'alcool en afterwork ou des figures religieuses parodiées. Il est recommandé à partir de 12 ans. Tous les personnages, entreprises et institutions du jeu sont fictifs.</p>

<h2>4. Sauvegarde</h2>
<p>Ta progression est enregistrée dans ton navigateur, sur ton appareil. Elle peut être perdue si tu effaces les données de ton navigateur, utilises la navigation privée ou changes d'appareil. Pour la conserver ou la transférer, utilise le code ou le fichier de sauvegarde du dossier « Sauvegarde et infos ». L'éditeur ne peut pas récupérer une sauvegarde perdue.</p>

<h2>5. Propriété intellectuelle</h2>
<p>Le jeu, ses textes, ses personnages, ses illustrations et son code appartiennent à l'éditeur. Tu peux jouer, faire des captures d'écran et des vidéos, et partager le lien du jeu. Toute autre reproduction ou réutilisation nécessite l'accord de l'éditeur.</p>

<h2>6. Responsabilité</h2>
<p>Le jeu est fourni « en l'état ». L'éditeur s'efforce qu'il fonctionne correctement, sans garantir l'absence de bugs ni une disponibilité permanente. Les conseils de management donnés par les personnages ne doivent en aucun cas être appliqués dans la vraie vie.</p>

<h2>7. Données personnelles</h2>
<p>Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>

<h2>8. Contact</h2>
<p>{CONTACT}</p>

<h2>9. Droit applicable</h2>
<p>Les présentes conditions sont soumises au droit français. L'éditeur peut les modifier ; la version en ligne fait foi.</p>
""")
print('ok')
