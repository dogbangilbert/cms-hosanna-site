#!/usr/bin/env python3
"""Menu et pied de page : « Gynécologie et grossesse », « Infertilité du couple » puis « PVVIH » en tête des activités phares.
Idempotent. Usage : python3 tools/maj-menu.py"""
import os, re, subprocess
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GYN = '<li><a href="/gynecologie"%s>Gynécologie et grossesse</a></li>'
INF = '<li><a href="/infertilite"%s>Infertilité du couple</a></li>'
ACT = ' class="active"'
ancien = re.compile(r'<li><a href="/infertilite"( class="active")?>Infertilité</a></li>')
actif = {'gynecologie.html': 'gyn', 'grossesse.html': 'gyn', 'infertilite.html': 'inf'}
n = 0
for f in subprocess.check_output(['git', 'ls-files', '*.html'], cwd=RACINE, text=True).split():
    if f.startswith('docs/'): continue
    p = os.path.join(RACINE, f); t = open(p, encoding='utf8').read()
    if '<a href="/gynecologie">Gynécologie et grossesse' in t and f not in actif: continue
    if not (ancien.search(t) or f in actif): continue
    a = actif.get(f); premier = [True]
    def rep(m):
        est_actif = premier[0] and (a is not None or m.group(1)); premier[0] = False
        return GYN % (ACT if est_actif and a == 'gyn' else '') + '\n        ' + INF % (ACT if (est_actif and a == 'inf') or (m.group(1) and a is None) else '')
    t2 = ancien.sub(rep, t) if ancien.search(t) else t
    if f in actif and '/gynecologie">Gynécologie et grossesse' in t and not ancien.search(t):
        # page déjà mise à jour : recaler l'entrée active du menu du haut
        t2 = re.sub(r'(<li><a href="/gynecologie")( class="active")?(>)', lambda m: m.group(1) + (ACT if a == 'gyn' else '') + m.group(3), t, count=1)
        t2 = re.sub(r'(<li><a href="/infertilite")( class="active")?(>)', lambda m: m.group(1) + (ACT if a == 'inf' else '') + m.group(3), t2, count=1)
    if t2 != t: open(p, 'w', encoding='utf8').write(t2); n += 1
# menu du haut : libellés courts (place limitée) ; pied de page : libellés complets
for f in subprocess.check_output(['git', 'ls-files', '*.html'], cwd=RACINE, text=True).split():
    if f.startswith('docs/'): continue
    p = os.path.join(RACINE, f); t = open(p, encoding='utf8').read()
    t2 = re.sub(r'<nav id="nav">.*?</nav>', lambda m: m.group(0).replace('>Gynécologie et grossesse</a>', '>Gynécologie</a>').replace('>Infertilité du couple</a>', '>Infertilité</a>'), t, flags=re.S)
    if t2 != t: open(p, 'w', encoding='utf8').write(t2)
print(n, 'pages mises à jour')
