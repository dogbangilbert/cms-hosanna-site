#!/usr/bin/env python3
"""Ajoute (ou met à jour) le chatbot Biassé (MyChatBot) juste avant </body> sur les pages publiques.
Idempotent : le bloc est encadré par deux repères. Exclut les pages internes (redaction, octobre-rose-equipe)
et le fichier de vérification Google. Usage : python3 tools/ajouter-chatbot.py"""
import os, re, subprocess

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUES = {'redaction.html', 'octobre-rose-equipe.html', 'google82e52ec6811742ef.html'}
DEBUT, FIN = '<!-- Chatbot Biassé : début -->', '<!-- Chatbot Biassé : fin -->'
BLOC = DEBUT + '''
<link rel="stylesheet" href="https://storage.googleapis.com/mychatbot-widget-assets/v1/style.css">
<script src="https://storage.googleapis.com/mychatbot-widget-assets/v1/widget.js"></script>
<div id="my-chat-widget-container"></div>
<script>
MyChatBot.mount('#my-chat-widget-container', {
  account_id: "15102ec2-333e-4c61-9c5c-c9bf48d84cd8",
  widget_id: "cmshosanna-site",
  api_url: "https://api.mychatbot.app",
  assistant_name: "Biassé",
  color: "#003399",
  lang: "en",
  ad_widget_title: "Biassé, assistant HOSANNA",
  ad_widget_description: "Posez votre question, jour et nuit",
  ad_popup_messages: ["Bonjour, je suis Biassé ! Une question sur votre santé ou un rendez-vous ? Écrivez-moi."]
});
</script>
''' + FIN + '\n'

fichiers = subprocess.check_output(['git', 'ls-files', '*.html'], cwd=RACINE, text=True).split()
n = 0
for f in fichiers:
    if f.startswith('docs/') or os.path.basename(f) in EXCLUES: continue
    p = os.path.join(RACINE, f)
    t = open(p, encoding='utf8').read()
    t = re.sub(re.escape(DEBUT) + r'.*?' + re.escape(FIN) + r'\n', '', t, flags=re.S)
    if '</body>' not in t:
        print('SANS </body> :', f); continue
    i = t.rindex('</body>')
    open(p, 'w', encoding='utf8').write(t[:i] + BLOC + t[i:])
    n += 1
print(n, 'pages mises à jour')
