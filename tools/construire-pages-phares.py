#!/usr/bin/env python3
"""Construit les deux pages phares « Infertilité du couple » (infertilite.html) et
« Gynécologie, grossesse et accouchement » (gynecologie.html) à partir de la page grossesse.html
(même tête, même en-tête, même pied de page). Seuls les textes de la page changent.
Usage : python3 tools/construire-pages-phares.py   (idempotent, à relancer après toute modification du gabarit)"""
import json, os, re

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAB = open(os.path.join(RACINE, 'grossesse.html'), encoding='utf8').read()
WA = 'https://wa.me/22890038313?text=Bonjour%20CMS%20HOSANNA%2C%20'

def btn_wa(msg, texte='Prendre rendez-vous sur WhatsApp'):
    return ('<a href="%s%s" class="btn btn-primary" target="_blank" rel="noopener noreferrer">'
            '<img src="/img/whatsapp.svg" alt="" width="20" height="20"> %s</a>') % (WA, msg, texte)

BTN_TEL = '<a href="tel:+22890038313" class="btn btn-outline"><i class="ic ic-phone" aria-hidden="true"></i> 90 03 83 13</a>'

def carte(ic, titre, texte, lien=None):
    suite = ' <a href="%s" class="link">En savoir plus →</a>' % lien if lien else ''
    return ('<div class="card reveal"><div class="icon"><i class="ic ic-%s" aria-hidden="true"></i></div>'
            '<h3>%s</h3><p>%s%s</p></div>') % (ic, titre, texte, suite)

def faq_html(faq):
    return ''.join('    <div class="faq-item">\n      <h3>%s</h3>\n      <p>%s</p>\n    </div>\n' % (q, r) for q, r in faq)

def faq_jsonld(url, faq):
    d = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq",
         "mainEntity": [{"@type": "Question", "name": re.sub('<[^>]+>', '', q),
                         "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', r)}} for q, r in faq]}
    return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n</script>\n'

PAGES = {}

# ---------------------------------------------------------------- Infertilité du couple
FAQ_INF = [
    ("À partir de quand consulter pour un problème de fertilité ?",
     "Après 12 mois de rapports réguliers sans contraception et sans grossesse si la femme a moins de 35 ans, après 6 mois entre 35 et 39 ans, et sans attendre à partir de 40 ans. Il faut aussi consulter sans attendre en cas d'antécédent important (règles très irrégulières ou absentes, endométriose, infection génitale, grossesse extra-utérine, chirurgie du ventre, problème connu chez l'homme)."),
    ("Faut-il venir à deux ?",
     "C'est préférable : le bilan concerne la femme et l'homme, car l'un, l'autre ou les deux peuvent être concernés. Si votre conjoint ne peut pas venir au premier rendez-vous, vous pouvez commencer seule et il complète le bilan ensuite."),
    ("L'infertilité vient-elle toujours de la femme ?",
     "Non. L'homme peut aussi être concerné, parfois les deux. C'est pourquoi nous évaluons le couple ensemble, sans chercher un coupable."),
    ("Le test en ligne remplace-t-il une consultation ?",
     "Non. L'outil « Infertilité du couple : où en sommes-nous ? » aide à savoir quand faire un bilan. Il ne pose pas de diagnostic et ne remplace jamais l'avis d'un médecin."),
    ("Que se passe-t-il si le bilan trouve une cause ?",
     "Nous vous expliquons les résultats avec des mots simples, nous proposons le suivi possible au centre et, si besoin, nous vous orientons vers des spécialistes partenaires."),
]
MAIN_INF = '''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Une de nos activités phares</span>
    <h1>Infertilité du couple à Lomé</h1>
    <p>Un accompagnement médical, équilibré et sans pression, pour les femmes, les hommes et les couples qui attendent un enfant.</p>
  </div>
</section>

<section>
  <div class="container texte-geo" style="max-width:760px;">
    <div class="reponse-courte"><p style="margin:0;"><strong>En bref :</strong> le CMS HOSANNA, à Attiégou (Lomé), accompagne les couples qui n'arrivent pas à avoir d'enfant. Le bilan concerne la femme et l'homme, avec une écoute attentive, des examens sur place et des explications claires, sans promesse irréaliste.</p></div>
    <h2>Quand faire un bilan ?</h2>
    <p>L'Organisation mondiale de la santé parle d'infertilité lorsqu'il n'y a pas de grossesse après 12 mois ou plus de rapports réguliers sans contraception. On consulte plus tôt selon l'âge de la femme :</p>
    <ul>
      <li>Moins de 35 ans : après 12 mois d'essais.</li>
      <li>De 35 à 39 ans : après 6 mois d'essais.</li>
      <li>À partir de 40 ans : sans attendre.</li>
    </ul>
    <p>Il ne faut pas attendre non plus en cas d'antécédent important : règles très irrégulières ou absentes, règles très douloureuses ou endométriose, infection génitale, grossesse extra-utérine, opération du ventre ou du bassin, ou problème connu chez l'homme (testicule non descendu, oreillons avec testicules gonflés, troubles de l'érection ou de l'éjaculation, traitement d'un cancer). Après deux fausses couches ou plus, une consultation est aussi conseillée.</p>
    <p>Ces repères sont indicatifs : le médecin décide avec vous.</p>
    <p style="margin-top:22px;"><a href="/infertilite-test" class="btn btn-outline"><i class="ic ic-calculator" aria-hidden="true"></i> Faire le point : où en sommes-nous ?</a></p>
  </div>
</section>

<section class="about">
  <div class="container">
    <div class="section-head reveal">
      <span class="tag">Le bilan au CMS HOSANNA</span>
      <h2>Un bilan pour les deux</h2>
      <p>L'infertilité touche autant les hommes que les femmes. Nous évaluons le couple ensemble.</p>
    </div>
    <div class="grid-2">
      %(c1)s
      %(c2)s
      %(c3)s
      %(c4)s
    </div>
  </div>
</section>

<section>
  <div class="container split reveal">
    <div>
      <span class="tag-left">Comment ça se passe</span>
      <h2>Un parcours simple, à votre rythme</h2>
      <ol>
        <li><strong>Le premier rendez-vous.</strong> Nous écoutons le couple : depuis quand vous essayez, les cycles, les antécédents, la santé de chacun.</li>
        <li><strong>L'examen et le bilan.</strong> Consultation et examen clinique, bilans biologiques et hormonaux, échographie pelvienne, et explorations adaptées chez l'homme.</li>
        <li><strong>Les résultats.</strong> Ils vous sont expliqués ensemble, avec des mots simples et les options réelles.</li>
        <li><strong>La suite.</strong> Un suivi au centre quand il est possible et, si besoin, une orientation vers des spécialistes partenaires.</li>
      </ol>
    </div>
    <div class="panel-dark">
      <h3>Notre engagement</h3>
      <ul class="list-check">
        <li><i class="ic ic-check" aria-hidden="true"></i> Pas de pression</li>
        <li><i class="ic ic-check" aria-hidden="true"></i> Pas de fausses promesses</li>
        <li><i class="ic ic-check" aria-hidden="true"></i> Pas de jugement</li>
        <li><i class="ic ic-check" aria-hidden="true"></i> Confidentialité</li>
      </ul>
      <p style="color:#E4EDF8; margin-top:16px; font-size:.92rem;">Selon l'OMS, environ une personne sur six est concernée par l'infertilité au cours de sa vie. Ce n'est ni une faute, ni une fatalité.</p>
    </div>
  </div>
</section>

<section class="faq-geo">
  <div class="container" style="max-width:760px;">
    <div class="section-head">
      <span class="tag">Questions fréquentes</span>
      <h2>Vos questions, nos réponses</h2>
    </div>
%(faq)s  </div>
</section>
%(faqjson)s
<section style="text-align:center;">
  <div class="container reveal">
    <h2 style="margin-bottom:16px;">Envie d'en parler avec un médecin ?</h2>
    <p style="color:#6b7280; margin-bottom:28px;">Une première consultation permet déjà de clarifier la situation et les prochaines étapes.</p>
    <p>%(wa)s %(tel)s</p>
  </div>
</section>

'''
PAGES['infertilite'] = dict(
    url='https://cmshosanna.com/infertilite',
    titre="Infertilité du couple à Lomé : bilan femme et homme | CMS HOSANNA",
    desc="Infertilité du couple à Lomé (Attiégou) : bilan de la femme et de l'homme, repères pour consulter, examens sur place, sans pression ni fausses promesses.",
    faq=FAQ_INF,
    main=lambda: MAIN_INF % dict(
        c1=carte('stethoscope', "Le bilan de la femme", "Consultation et examen clinique, bilans biologiques et hormonaux, échographie pelvienne."),
        c2=carte('microscope', "Le bilan de l'homme", "Consultation et explorations adaptées à la fertilité masculine, sans tabou."),
        c3=carte('message-circle', "Des explications claires", "Des mots simples, sans jargon, sur les causes possibles et les options réelles."),
        c4=carte('handshake', "Un accompagnement à deux", "Nous accompagnons l'homme et la femme ensemble, et nous orientons vers des spécialistes partenaires si besoin."),
        faq=faq_html(FAQ_INF), faqjson=faq_jsonld('https://cmshosanna.com/infertilite', FAQ_INF),
        wa=btn_wa('nous%20souhaitons%20un%20bilan%20de%20fertilit%C3%A9.'), tel=BTN_TEL))

# ---------------------------------------------------------------- Gynécologie, grossesse et accouchement
FAQ_GYN = [
    ("Quelles consultations de gynécologie propose le CMS HOSANNA ?",
     "Des consultations de diagnostic et de suivi, la planification familiale, le suivi de grossesse, l'accouchement et le suivi après la naissance, dans un cadre confidentiel."),
    ("Quelles méthodes de planification familiale sont proposées ?",
     "Le centre conseille et accompagne sur les méthodes disponibles, hors méthodes chirurgicales. Le choix se fait avec le médecin ou la sage-femme, selon votre situation et vos souhaits."),
    ("Où faire suivre sa grossesse et accoucher à Lomé ?",
     "Le CMS HOSANNA, à Attiégou (Lomé), assure le suivi complet de la grossesse, l'accouchement et le suivi après la naissance, avec des sages-femmes qualifiées. Le centre est ouvert 24h/24 et 7j/7."),
    ("Comment prendre rendez-vous ?",
     "Par appel au 90 03 83 13 ou au 96 65 89 89, par WhatsApp, ou depuis la page contact du site."),
]
MAIN_GYN = '''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Une de nos activités phares</span>
    <h1>Gynécologie, grossesse et accouchement à Lomé</h1>
    <p>Consultations, planification familiale, suivi de grossesse et accouchement, dans un cadre confidentiel et rassurant.</p>
  </div>
</section>

<section>
  <div class="container texte-geo" style="max-width:760px;">
    <div class="reponse-courte"><p style="margin:0;"><strong>En bref :</strong> le CMS HOSANNA, à Attiégou (Lomé), accompagne les femmes à chaque étape : consultations gynécologiques, planification familiale, suivi de grossesse, accouchement et suivi après la naissance. Le centre est ouvert 24h/24 et 7j/7.</p></div>
  </div>
</section>

<section class="about">
  <div class="container">
    <div class="section-head reveal">
      <span class="tag">Ce que nous proposons</span>
      <h2>Une prise en charge à chaque étape</h2>
    </div>
    <div class="grid-2">
      %(c1)s
      %(c2)s
      %(c3)s
      %(c4)s
      %(c5)s
      %(c6)s
    </div>
  </div>
</section>

<section>
  <div class="container texte-geo" style="max-width:760px;">
    <h2>Quand consulter en gynécologie ?</h2>
    <ul>
      <li>Des règles très douloureuses, très irrégulières ou absentes (l'outil <a href="/regles">Règles et cycle</a> peut vous orienter).</li>
      <li>Des pertes inhabituelles ou des douleurs du bas-ventre.</li>
      <li>Un souhait de contraception ou de planification familiale.</li>
      <li>Un désir d'enfant qui tarde à se réaliser : voir la page <a href="/infertilite">Infertilité du couple</a>.</li>
      <li>Un examen des seins ou un dépistage : voir la page <a href="/test-sein">Santé des seins</a>.</li>
      <li>Une grossesse, pour le premier rendez-vous de suivi.</li>
    </ul>
    <p>Venez sans attendre, de jour comme de nuit, en cas de saignement important, de douleur très forte au ventre, ou de saignement ou de douleur pendant la grossesse.</p>
    <p style="margin-top:22px;">%(wa)s %(tel)s</p>
  </div>
</section>

<section class="about">
  <div class="container">
    <div class="section-head reveal">
      <span class="tag">Outils gratuits</span>
      <h2>Pour mieux vous repérer</h2>
      <p>Des outils d'information, qui ne remplacent pas une consultation.</p>
    </div>
    <div class="grid-2">
      %(o1)s
      %(o2)s
      %(o3)s
      %(o4)s
    </div>
  </div>
</section>

<section class="faq-geo">
  <div class="container" style="max-width:760px;">
    <div class="section-head">
      <span class="tag">Questions fréquentes</span>
      <h2>Vos questions, nos réponses</h2>
    </div>
%(faq)s  </div>
</section>
%(faqjson)s
'''
PAGES['gynecologie'] = dict(
    url='https://cmshosanna.com/gynecologie',
    titre="Gynécologie, grossesse et accouchement à Lomé | CMS HOSANNA",
    desc="Gynécologie à Lomé (Attiégou) : consultations, planification familiale, suivi de grossesse et accouchement, dans un cadre confidentiel. Ouvert 24h/24.",
    faq=FAQ_GYN,
    main=lambda: MAIN_GYN % dict(
        c1=carte('stethoscope', "Consultations gynécologiques", "Diagnostic et suivi, dans un cadre confidentiel et rassurant."),
        c2=carte('calendar-days', "Planification familiale", "Conseil et accompagnement sur les méthodes disponibles (hors méthodes chirurgicales)."),
        c3=carte('baby', "Suivi de grossesse", "Consultations prénatales et postnatales, bilan au laboratoire du centre et cours prénataux gratuits.", '/grossesse'),
        c4=carte('heart', "Accouchement", "L'accouchement et la consultation après la naissance, pour la maman comme pour le nouveau-né, avec des sages-femmes qualifiées."),
        c5=carte('radio', "Échographie", "Échographies obstétricales, pelviennes et mammaires réalisées sur place.", '/echographie'),
        c6=carte('users', "Infertilité du couple", "Bilan de la femme et de l'homme, sans pression ni fausses promesses.", '/infertilite'),
        o1=carte('calendar-days', "Date d'accouchement", "Calculez votre date prévue d'accouchement.", '/date-accouchement'),
        o2=carte('calculator', "Règles et cycle", "Comprendre vos règles et savoir quand consulter.", '/regles'),
        o3=carte('calculator', "Fécondité", "Repérer vos jours les plus fertiles.", '/fecondite'),
        o4=carte('ribbon', "Santé des seins", "Un test de risque en deux minutes.", '/test-sein'),
        faq=faq_html(FAQ_GYN), faqjson=faq_jsonld('https://cmshosanna.com/gynecologie', FAQ_GYN),
        wa=btn_wa('je%20souhaite%20un%20rendez-vous%20de%20gyn%C3%A9cologie.'), tel=BTN_TEL))


def construire(nom, p):
    t = GAB
    anc_titre = re.search(r'<title>(.*?)</title>', t).group(1)
    anc_desc = re.search(r'<meta name="description" content="(.*?)">', t).group(1)
    anc_desc_og = re.search(r'<meta property="og:description" content="(.*?)">', t).group(1)
    t = t.replace('<title>' + anc_titre + '</title>', '<title>' + p['titre'] + '</title>')
    t = t.replace('content="' + anc_titre + '"', 'content="' + p['titre'] + '"')
    t = t.replace('"name": "' + anc_titre + '"', '"name": "' + p['titre'] + '"')
    for a in (anc_desc, anc_desc_og):
        t = t.replace('content="' + a + '"', 'content="' + p['desc'] + '"').replace('"description": "' + a + '"', '"description": "' + p['desc'] + '"')
    t = t.replace('https://cmshosanna.com/grossesse', p['url'])
    i, j = t.index('<section class="page-hero">'), t.index('<footer>')
    t = t[:i] + p['main']() + t[j:]
    open(os.path.join(RACINE, nom + '.html'), 'w', encoding='utf8').write(t)
    print(nom, len(p['desc']), 'caractères de description')


if __name__ == '__main__':
    for nom, p in PAGES.items():
        construire(nom, p)
