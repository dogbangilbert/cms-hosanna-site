#!/usr/bin/env python3
"""Génère les aperçus HTML autonomes dans docs/apercu/ (les 23 pages refaites).
Chaque aperçu tient dans un seul fichier : CSS, scripts, polices, icônes et images sont intégrés
(data URI). Les liens pointent vers https://cmshosanna.com/…. Auteur : Gilbert DOGBAN.
Usage : python3 tools/generer-apercus.py"""
import base64, mimetypes, os, re

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://cmshosanna.com'
PAGES = {'accueil': 'index.html', 'outils': 'outils.html', 'prostate': 'prostate.html', 'faq': 'faq.html', 'contact': 'contact.html',
         'services': 'services.html', 'gynecologie': 'gynecologie.html', 'infertilite': 'infertilite.html', 'pvvih': 'pvvih.html',
         'apropos': 'apropos.html', 'temoignages': 'temoignages.html', 'blog': 'blog.html', 'test-sein': 'test-sein.html',
         'octobre-rose': 'octobre-rose.html', 'telecharger': 'telecharger.html', 'grossesse': 'grossesse.html',
         'laboratoire': 'laboratoire.html', 'echographie': 'echographie.html', 'teleconsultation': 'teleconsultation.html',
         'imc': 'imc.html', 'date-accouchement': 'date-accouchement.html', 'fecondite': 'fecondite.html',
         'regles': 'regles.html', 'infertilite-test': 'infertilite-test.html'}

def data_uri(chemin):
    p = os.path.join(RACINE, chemin.lstrip('/'))
    mime = mimetypes.guess_type(p)[0] or 'application/octet-stream'
    if p.endswith('.woff2'): mime = 'font/woff2'
    with open(p, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())

def lire(chemin):
    with open(os.path.join(RACINE, chemin.lstrip('/')), encoding='utf8') as f:
        return f.read()

def css_autonome(css):
    def rep(m):
        u = m.group(1).strip('\'"')
        if u.startswith(('data:', 'http')): return m.group(0)
        try: return 'url(%s)' % data_uri(u)
        except OSError: return m.group(0)
    return re.sub(r'url\(([^)]+)\)', rep, css)

def absolu(url):
    if url.startswith(('http', '#', 'tel:', 'mailto:', 'data:', 'javascript:', 'https:')): return url
    return SITE + '/' + url.lstrip('/')

def fabriquer(nom, fichier):
    t = lire(fichier)
    # le chatbot (service externe) n'est pas intégré aux aperçus autonomes
    t = re.sub(r'<!-- Chatbot Biassé : début -->.*?<!-- Chatbot Biassé : fin -->\n?', '', t, flags=re.S)
    # feuilles de style
    def feuille(m):
        href = m.group(1)
        return '<style>' + css_autonome(lire(href)) + '</style>' if href.startswith('/assets/') else m.group(0)
    t = re.sub(r'<link rel="stylesheet" href="([^"]+)">', feuille, t)
    t = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + css_autonome(m.group(1)) + '</style>', t, flags=re.S)
    t = re.sub(r'<link rel="preload"[^>]*>\n?', '', t)
    # mesure d'audience, compteur d'événements, service worker
    t = re.sub(r'<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->\n?', '', t, flags=re.S)
    t = re.sub(r'<script[^>]*compteur\.js[^>]*></script>\n?', '', t)
    t = re.sub(r'<script>\s*if \("serviceWorker" in navigator\).*?</script>\n?', '', t, flags=re.S)
    # scripts du site
    def script(m):
        src = m.group(1)
        return '<script>' + lire(src).replace('</script>', '<\\/script>') + '</script>' if src.startswith('/assets/') else m.group(0)
    t = re.sub(r'<script src="([^"]+)"[^>]*></script>', script, t)
    # images
    def attr_img(m):
        try: return '%s="%s"' % (m.group(1), data_uri(m.group(2)))
        except OSError: return m.group(0)
    t = re.sub(r'\b(src|srcset)="((?!data:|http)[^"]+\.(?:jpg|jpeg|png|webp|svg))"', attr_img, t)
    # liens
    t = re.sub(r'\bhref="([^"]+)"', lambda m: 'href="%s"' % absolu(m.group(1)) if not m.group(1).startswith(('#',)) else m.group(0), t)
    t = t.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n<meta name="author" content="Gilbert DOGBAN">', 1)
    sortie = os.path.join(RACINE, 'docs', 'apercu', 'apercu-%s.html' % nom)
    with open(sortie, 'w', encoding='utf8') as f: f.write(t)
    print('%-9s %6d Ko' % (nom, len(t.encode()) // 1024))

for nom, fichier in PAGES.items(): fabriquer(nom, fichier)
