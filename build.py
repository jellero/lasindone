# -*- coding: utf-8 -*-
"""Genera le pagine statiche della demo La Sindone.
Uso: python build.py  (scrive i file .html nella cartella del progetto)"""
import json, pathlib

ROOT = pathlib.Path(__file__).parent
SITE = "La Sindone Onoranze Funebri"
TEL_CELL = "+393384326940"; TEL_CELL_TXT = "338 432 6940"
TEL_FISSO = "+390433466119"; TEL_FISSO_TXT = "0433 466119"
FAX_TXT = "0433 457668"
EMAIL = "info@onoranzelasindone.it"
WA = "https://wa.me/393384326940"
PIVA = "02791340306"
NECROLOGI_LIVE = "https://www.onoranzelasindone.it/epigrafi-online"
CATALOGO_LIVE = "https://www.onoranzelasindone.it/catalogo/"

SEDI = [
    ("Sede", "Tolmezzo", "Via Morgagni 2/A", "33028 Tolmezzo (UD)"),
    ("Agenzia", "Pontebba", "Via Zardini 34", "33016 Pontebba (UD)"),
]

ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>',
 "hosp": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M12 8v6M9 11h6"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
 "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 21c8 0 14-6 14-16-10 0-16 6-16 14 0 .7.1 1.4.2 2z"/><path d="M5 21 14 12"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg>',
 "stone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 21V9a6 6 0 0 1 12 0v12M4 21h16M12 9v6M9.5 11.5h5"/></svg>',
 "candle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 21V11h6v10M12 11V8M12 3c1.5 1.7 1.5 3.3 0 5-1.5-1.7-1.5-3.3 0-5z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
}

NAV = [
    ("index.html", "Home"),
    ("cosa-fare.html", "Cosa fare subito"),
    ("servizi-funebri.html", "Servizi funebri"),
    ("cremazione.html", "Cremazione"),
    ("servizi-cimiteriali.html", "Lapidi e cimitero"),
    ("necrologi.html", "Necrologi"),
    ("chi-siamo.html", "Chi siamo"),
]

def schema():
    data = {
        "@context": "https://schema.org",
        "@type": "FuneralHome",
        "name": SITE,
        "legalName": "La Sindone di Floreani Sandra",
        "vatID": "IT" + PIVA,
        "url": "https://www.onoranzelasindone.it/",
        "logo": "https://www.onoranzelasindone.it/assets/img/logo.png",
        "telephone": TEL_FISSO, "email": EMAIL,
        "openingHours": "Mo-Su 00:00-23:59",
        "areaServed": ["Tolmezzo", "Carnia", "Alto Friuli", "Val Degano", "Resiutta", "Val Resia", "Moggio Udinese", "Pontebba", "Canal del Ferro", "Val Canale", "Tarvisio", "Italia", "Estero"],
        "address": {"@type": "PostalAddress", "streetAddress": "Via Morgagni 2/A", "postalCode": "33028",
                    "addressLocality": "Tolmezzo", "addressRegion": "UD", "addressCountry": "IT"},
        "department": [
            {"@type": "FuneralHome", "name": f"{SITE} – Agenzia di {c}", "telephone": TEL_CELL,
             "address": {"@type": "PostalAddress", "streetAddress": v, "postalCode": cap.split()[0],
                         "addressLocality": c, "addressRegion": "UD", "addressCountry": "IT"}}
            for (_, c, v, cap) in SEDI[1:]
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- DEMO: rimuovere noindex alla messa online sul dominio ufficiale -->
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta name="theme-color" content="#6b2a2c">
<link rel="icon" href="assets/img/favicon.png">
<link rel="stylesheet" href="assets/css/style.css">
{schema() if page == "index.html" else ""}
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<div class="demo-bar"><strong>Demo di restyling</strong> · proposta grafica non ufficiale, contenuti da validare con l'agenzia</div>
<div class="topbar"><div class="wrap">
  <span><span class="dot" aria-hidden="true"></span>Reperibili <strong>24 ore su 24</strong>, anche festivi</span>
  <span><a href="tel:{TEL_CELL}">{TEL_CELL_TXT}</a><span class="hide-sm"> &nbsp;·&nbsp; Ufficio <a href="tel:{TEL_FISSO}">{TEL_FISSO_TXT}</a></span></span>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html" aria-label="La Sindone Onoranze Funebri – Home"><img src="assets/img/logo.png" alt="La Sindone Onoranze Funebri di Floreani Sandra" width="134" height="54"></a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Menu principale"><ul>
    {''.join(f'<li><a href="{h}"' + (' aria-current="page"' if h == page else '') + f'>{t}</a></li>' for h, t in NAV)}
    <li><a class="btn btn-primary btn-sm" href="contatti.html">Contatti</a></li>
  </ul></nav>
</div></header>
<main id="main">
"""

def foot():
    sedi = "".join(f"<li><strong>{c}</strong> – {v}</li>" for (_, c, v, _) in SEDI)
    return f"""</main>
<section class="cta-band"><div class="wrap">
  <div><h2>Siamo qui, in qualsiasi momento</h2>
  <p>Se vi trovate ad affrontare una perdita, chiamateci: vi ascoltiamo, vi spieghiamo i passi da fare e ci occupiamo noi di tutto il resto.</p></div>
  <div class="actions">
    <a class="btn btn-light" href="tel:{TEL_CELL}">{ICON['phone']} Chiama {TEL_CELL_TXT}</a>
    <a class="btn btn-ghost" style="border-color:#fff;color:#fff" href="{WA}" target="_blank" rel="noopener">{ICON['wa']} WhatsApp</a>
  </div>
</div></section>
<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="foot-logo" href="index.html"><img src="assets/img/logo.png" alt="La Sindone Onoranze Funebri"></a>
      <p>Onoranze funebri a Tolmezzo e in tutto l'Alto Friuli: Carnia, Canal del Ferro e Val Canale. Organizziamo funerali ovunque in Italia e all'estero. Riti religiosi e civili, cremazione, trasporti, lavori cimiteriali.</p>
      <div class="rete"><img src="assets/img/rete-imprese-funebri.png" alt="Rete Imprese Funebri"><span>Esclusivista per l'Alto Friuli<br>Rete Imprese Funebri</span></div>
    </div>
    <div><h3>Contatti</h3><ul>
      <li>Reperibilità 24h: <a href="tel:{TEL_CELL}">{TEL_CELL_TXT}</a></li>
      <li>Ufficio: <a href="tel:{TEL_FISSO}">{TEL_FISSO_TXT}</a></li>
      <li>Fax: {FAX_TXT}</li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul></div>
    <div><h3>Sedi</h3><ul>{sedi}</ul></div>
    <div><h3>Servizi</h3><ul>
      <li><a href="cosa-fare.html">Cosa fare in caso di decesso</a></li>
      <li><a href="servizi-funebri.html">Servizi funebri</a></li>
      <li><a href="cremazione.html">Cremazione</a></li>
      <li><a href="servizi-cimiteriali.html">Lapidi e lavori cimiteriali</a></li>
      <li><a href="previdenza-funeraria.html">Previdenza funeraria</a></li>
      <li><a href="necrologi.html">Necrologi e cordoglio</a></li>
    </ul></div>
  </div>
  <div class="foot-bottom">
    <span>© La Sindone di Floreani Sandra · P.IVA {PIVA}</span>
    <span class="credit">Sviluppo web: <a href="https://www.jdevpro.it/" rel="noopener noreferrer" target="_blank">Jacopo Ellero — JDevPro</a></span>
    <span><a href="privacy.html">Privacy</a> · <a href="cookie.html">Cookie</a></span>
  </div>
</div></footer>
<div class="callbar" role="navigation" aria-label="Contatto rapido">
  <a class="btn btn-primary" href="tel:{TEL_CELL}">{ICON['phone']} Chiama ora</a>
  <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ICON['wa']} WhatsApp</a>
</div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""

def page_hero(crumb, eyebrow, h1, lead):
    return f"""<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> › {crumb}</div>
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</div></section>"""

def card(icon, title, text, href=None, more="Approfondisci"):
    link = f'<a class="more" href="{href}">{more}</a>' if href else ""
    return f'<div class="card"><div class="card-ico">{ICON[icon]}</div><h3>{title}</h3><p>{text}</p>{link}</div>'

def imgcard(src, alt, title, text, href=None, more="Approfondisci"):
    link = f'<a class="more" href="{href}">{more}</a>' if href else ""
    return f'<div class="card img"><div class="ph"><img src="assets/img/{src}" alt="{alt}" loading="lazy"></div><div class="body"><h3>{title}</h3><p>{text}</p>{link}</div></div>'

def sedi_block():
    out = ""
    for tipo, c, v, cap in SEDI:
        q = f"{v}, {cap}".replace(" ", "+")
        out += f"""<div class="sede"><span class="tag">{tipo}</span><h3>{c}</h3>
<address>{v}<br>{cap}</address>
<a class="btn btn-ghost btn-sm" href="https://www.google.com/maps/search/?api=1&query={q}" target="_blank" rel="noopener">{ICON['pin']} Indicazioni</a></div>"""
    return f'<div class="grid g2 sedi">{out}</div>'

# ------------------------------------------------------------------ pagine
PAGES = {}

PAGES["index.html"] = ("Onoranze funebri a Tolmezzo e in Carnia | La Sindone – Alto Friuli",
"La Sindone Onoranze Funebri: sede a Tolmezzo e agenzia a Pontebba. Reperibili 24 ore su 24 in tutto l'Alto Friuli. Funerali, cremazione, trasporti, lapidi.",
f"""
<section class="hero" aria-labelledby="hero-title"><div class="wrap">
  <div>
    <span class="eyebrow">Onoranze funebri a Tolmezzo · Alto Friuli</span>
    <h1 id="hero-title">Vi accompagniamo con <em>cura</em> nel momento più difficile</h1>
    <p class="lead">Ci occupiamo di ogni aspetto del commiato, con discrezione e rispetto per le vostre volontà e convinzioni, così che possiate dedicarvi a ciò che conta.</p>
    <div class="hero-ctas">
      <a class="btn btn-primary" href="tel:{TEL_CELL}">{ICON['phone']} Chiama 24h · {TEL_CELL_TXT}</a>
      <a class="btn btn-ghost" href="cosa-fare.html">Cosa fare subito</a>
    </div>
    <p class="hero-note">Sede a Tolmezzo · Agenzia a Pontebba · Interveniamo in abitazioni, ospedali e case di riposo</p>
  </div>

</div></section>
<section class="urgent-strip"><div class="wrap">
  <aside class="urgent-card urgent-row" aria-label="È appena mancato un vostro caro">
    <h2>È appena mancata una persona cara?</h2>
    <p style="color:var(--ink-soft);margin:0">Chiamateci a qualsiasi ora, anche di notte e nei giorni festivi:</p>
    <a class="phone-big" href="tel:{TEL_CELL}">{TEL_CELL_TXT}</a>
    <ol>
      <li>Vi rispondiamo e vi diciamo cosa fare subito</li>
      <li>Arriviamo a casa, in ospedale o in struttura</li>
      <li>Pensiamo noi a pratiche, permessi e organizzazione</li>
    </ol>
  </aside>
</div></section>

<section aria-labelledby="situazioni"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Cosa fare in caso di decesso</span>
  <h2 id="situazioni">Ogni situazione ha i suoi passi. Vi guidiamo noi.</h2>
  <p class="lead">Nessuno è mai pronto ad affrontare, insieme al dolore, le incombenze pratiche e burocratiche. Ecco come vi assistiamo, caso per caso.</p></div>
  <div class="grid g4">
    {card("home","Decesso in casa","Vi siamo accanto passo dopo passo: dal medico curante alla visita necroscopica, fino alla vestizione e alla camera ardente.","cosa-fare.html#casa","Cosa fare")}
    {card("hosp","In ospedale o casa di riposo","Se la morte sopraggiunge in ospedale o in una struttura, potete affidarci l'intera organizzazione del funerale.","cosa-fare.html#struttura","Cosa fare")}
    {card("globe","Decesso all'estero","Ci occupiamo delle procedure di rimpatrio della salma quando un vostro caro viene a mancare in un altro paese.","cosa-fare.html#estero","Cosa fare")}
    {card("leaf","Straniero residente in Italia","Organizziamo il funerale secondo il rito della religione di appartenenza o il rimpatrio nel paese di origine.","cosa-fare.html#straniero","Cosa fare")}
  </div>
</div></section>

<section class="alt" aria-labelledby="servizi"><div class="wrap">
  <div class="section-head"><span class="eyebrow">I nostri servizi</span>
  <h2 id="servizi">Tutto ciò che serve, in un unico riferimento</h2>
  <p class="lead">Cerimonie religiose e civili, trasporti ovunque, cremazione e dispersione delle ceneri, lapidi, bronzi, fiori e articoli religiosi.</p></div>
  <div class="grid g3">
    {imgcard("camera-ardente.webp","Camera ardente allestita con cofano in legno e candelieri","Funerali e camera ardente","Organizzazione completa del rito, civile o religioso, allestimento della camera ardente e trasporti in Italia e all'estero.","servizi-funebri.html")}
    {imgcard("urna.webp","Persona in abito scuro accanto a un'urna cineraria con una calla","Cremazione","Vi spieghiamo con chiarezza ogni passaggio e seguiamo l'intero iter: dispersione o affidamento delle ceneri.","cremazione.html")}
    {imgcard("bronzi.webp","Lampade votive e portafiori in bronzo","Lapidi e lavori cimiteriali","Posa di lapidi, manutenzione di tombe e cappelle di famiglia, esumazioni e tumulazioni. Sopralluogo e preventivo gratuiti.","servizi-cimiteriali.html")}
    {imgcard("fiori.webp","Composizioni floreali di rose rosse e fiori bianchi","Fiori in tutto il mondo","Dal mazzo più semplice all'addobbo più particolare: copribara, cuscini e ciotole, anche con consegna a distanza.","servizi-funebri.html#fiori")}
    {imgcard("epigrafi.webp","Epigrafi, libro delle firme e ricordini","Annunci ed epigrafi","Realizziamo epigrafi e annunci, li affiggiamo nelle bacheche e li pubblichiamo online, nella sezione Necrologi del sito.","necrologi.html")}
    {imgcard("previdenza.webp","Firma di un documento su una cartellina","Previdenza funeraria","Decidere per tempo il proprio commiato, nel rispetto delle proprie volontà e senza gravare sui familiari.","previdenza-funeraria.html")}
  </div>
</div></section>

<section aria-labelledby="sandra"><div class="wrap split">
  <div>
    <div class="photo"><img src="assets/img/sandra-ritratto.webp" alt="Sandra Floreani, titolare di La Sindone, nel suo ufficio di Tolmezzo" loading="lazy" width="960" height="958"></div>
  </div>
  <div>
    <span class="eyebrow">Chi vi risponde</span>
    <h2 id="sandra">Una persona, non un centralino</h2>
    <p class="lead">La Sindone è l'agenzia di <strong>Sandra Floreani</strong>. Quando chiamate, parlate con chi seguirà davvero il vostro caro, dal primo momento fino all'ultimo saluto.</p>
    <ul class="checklist">
      <li>Reperibilità 24 ore su 24, anche nei fine settimana e nei giorni festivi</li>
      <li>Riti civili e religiosi, nel rispetto di ogni convinzione e credo</li>
      <li>Un unico riferimento per pratiche, cerimonia, cimitero e fiori</li>
      <li>Presenti a Tolmezzo e Pontebba</li>
    </ul>
    <a class="btn btn-ghost" href="chi-siamo.html">Conosci La Sindone</a>
  </div>
</div></section>

<section class="sage" aria-labelledby="necro"><div class="wrap">
  <div class="section-head center" style="text-align:center"><span class="eyebrow">Necrologi</span>
  <h2 id="necro">Annunci funebri e messaggi di cordoglio</h2>
  <p class="lead">Cercate una persona per nome, cognome o paese: potete leggere l'annuncio, conoscere orari e luogo delle esequie e lasciare un pensiero alla famiglia.</p></div>
  <form class="search-box" action="necrologi.html" role="search">
    <label for="q" class="skip">Cerca un necrologio</label>
    <input id="q" name="q" type="search" placeholder="Nome, cognome o paese">
    <button class="btn btn-primary" type="submit">Cerca</button>
  </form>
  <p class="placeholder-note"><a href="necrologi.html">Vedi tutti gli annunci →</a></p>
</div></section>

<section aria-labelledby="zone"><div class="wrap" style="text-align:center">
  <span class="eyebrow">Dove operiamo</span>
  <h2 id="zone">In tutto l'Alto Friuli, e ovunque in Italia e all'estero</h2>
  <p class="lead center" style="max-width:60ch">Interveniamo in qualsiasi ospedale, clinica, casa di riposo o abitazione privata, e organizziamo trasporti ovunque sia necessario, in Italia e all'estero.</p>
  <div class="zones" style="margin:28px 0 48px">
    <span>Tolmezzo</span><span>Carnia</span><span>Val Degano</span><span>Resiutta</span><span>Val Resia</span><span>Moggio Udinese</span><span>Canal del Ferro</span><span>Val Canale</span><span>Tarvisio</span>
  </div>
  {sedi_block()}
</div></section>

<section class="alt" aria-labelledby="faq"><div class="wrap narrow">
  <div class="section-head"><span class="eyebrow">Domande frequenti</span><h2 id="faq">Le risposte alle domande più comuni</h2></div>
  <div class="faq">
    <details><summary>Cosa devo fare per prima cosa se un familiare muore in casa?</summary><div>Chiamate il medico curante (o la guardia medica, di notte e nei festivi) per la constatazione del decesso, poi chiamate noi: vi diremo cosa preparare e penseremo a tutto il resto, compresa la richiesta della visita necroscopica all'ASL. <a href="cosa-fare.html#casa">Leggi la guida</a>.</div></details>
    <details><summary>Posso scegliere un'agenzia diversa da quella dell'ospedale?</summary><div>Sì. La scelta dell'impresa funebre spetta sempre alla famiglia, anche quando il decesso avviene in ospedale o in casa di riposo. Basta chiamarci: ci occupiamo noi dei contatti con la struttura.</div></details>
    <details><summary>Organizzate funerali civili, non religiosi?</summary><div>Sì, organizziamo qualsiasi tipo di rito, civile o religioso, rispettando le convinzioni e le credenze della persona e della famiglia.</div></details>
    <details><summary>Come funziona la cremazione e dove si possono disperdere le ceneri?</summary><div>Seguiamo tutto l'iter previsto dalla normativa. Le ceneri possono essere affidate ai familiari, tumulate o disperse nei luoghi consentiti. <a href="cremazione.html">Approfondisci</a>.</div></details>
    <details><summary>Posso chiedere un preventivo senza impegno?</summary><div>Certo. Potete chiamarci, scriverci su WhatsApp o venire in una delle nostre sedi: vi illustriamo con chiarezza le soluzioni e i costi. Per lapidi e lavori cimiteriali sopralluogo e preventivo sono gratuiti.</div></details>
  </div>
</div></section>
""")

PAGES["cosa-fare.html"] = ("Cosa fare in caso di decesso – guida passo passo | La Sindone Tolmezzo",
"Cosa fare quando muore una persona cara: in casa, in ospedale, all'estero. La guida di La Sindone Onoranze Funebri, Tolmezzo. Reperibili 24 ore su 24.",
page_hero("Cosa fare subito", "Guida pratica", "Cosa fare quando viene a mancare una persona cara",
 "Indicazioni semplici per i primi momenti. Non dovete ricordare tutto: chiamateci e vi guideremo noi, passo dopo passo.") + f"""
<section><div class="wrap split" style="align-items:start">
  <div class="prose">
    <div class="callout"><strong>Il primo passo è sempre lo stesso:</strong> chiamateci al <a href="tel:{TEL_CELL}">{TEL_CELL_TXT}</a>, a qualsiasi ora. Ci occupiamo noi di avvisare le persone giuste e di avviare le pratiche.</div>

    <h2 id="casa">Se il decesso avviene in casa</h2>
    <ol class="steps">
      <li><strong>Chiamate il medico curante</strong><span>Di notte o nei festivi la guardia medica. Il medico constata il decesso e compila il certificato.</span></li>
      <li><strong>Chiamate La Sindone</strong><span>Vi diciamo cosa preparare e arriviamo da voi. Richiediamo noi all'ASL la visita necroscopica.</span></li>
      <li><strong>Vestizione e camera ardente</strong><span>Il nostro personale si occupa della vestizione e della sistemazione della salma con gli abiti che sceglierete.</span></li>
      <li><strong>Organizzazione del rito</strong><span>Insieme decidiamo cerimonia, epigrafi, fiori e sepoltura o cremazione. Le pratiche le seguiamo noi.</span></li>
    </ol>

    <h2 id="struttura">In ospedale o in casa di riposo</h2>
    <p>La struttura avvisa i familiari e si occupa della constatazione del decesso. <strong>La scelta dell'impresa funebre spetta sempre alla famiglia</strong>: chiamateci e prenderemo noi i contatti con l'ospedale o la casa di riposo.</p>
    <p>Ottenuti i permessi per la consegna della salma, ci affiderete gli abiti con i quali desiderate che il vostro caro venga accompagnato. Allestiamo la camera ardente presso la struttura o dove preferite.</p>

    <h2 id="estero">Se il decesso avviene all'estero</h2>
    <p>Ci occupiamo delle procedure di rimpatrio della salma o delle ceneri, delle autorizzazioni consolari e del trasporto fino in Friuli, e delle pratiche per la trascrizione dell'atto in Italia.</p>

    <h2 id="straniero">Decesso di una persona straniera residente in Italia</h2>
    <p>Organizziamo il funerale secondo il rito della religione di appartenenza, oppure il rimpatrio della salma nel paese di origine, con tutte le autorizzazioni necessarie.</p>

    <h2>Documenti utili da tenere a portata di mano</h2>
    <ul class="checklist">
      <li>Documento d'identità e tessera sanitaria della persona defunta</li>
      <li>Eventuali volontà scritte (ad esempio sulla cremazione)</li>
      <li>Abiti per la vestizione</li>
      <li>Una fotografia per l'epigrafe e i ricordini</li>
    </ul>
    <p>Se manca qualcosa, non preoccupatevi: vi aiutiamo noi a recuperarlo.</p>
  </div>
  <aside class="sticky-aside">
    <div class="urgent-card">
      <h2>Serve aiuto adesso?</h2>
      <p style="color:var(--ink-soft)">Siamo reperibili 24 ore su 24, festivi compresi.</p>
      <a class="phone-big" href="tel:{TEL_CELL}">{TEL_CELL_TXT}</a>
      <p style="margin:14px 0 0"><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ICON['wa']} Scrivici su WhatsApp</a></p>
    </div>
    <div class="photo" style="margin-top:24px"><img src="assets/img/sandra-telefono.webp" alt="Sandra Floreani al telefono nel suo ufficio" loading="lazy"></div>
  </aside>
</div></section>
""")

PAGES["servizi-funebri.html"] = ("Servizi funebri a Tolmezzo e in Carnia | La Sindone",
"Funerali religiosi e civili, trasporti funebri in Italia e all'estero, camera ardente, cofani, epigrafi e fiori. La Sindone Onoranze Funebri, Tolmezzo e Alto Friuli.",
page_hero("Servizi funebri", "Servizi funebri", "Cerimonie religiose e civili, ovunque",
 "Seguiamo ogni dettaglio dell'ultimo saluto, dalle pratiche al rito, con la cura che vorremmo per i nostri cari.") + f"""
<section><div class="wrap split">
  <div class="photo"><img src="assets/img/camera-ardente.webp" alt="Camera ardente allestita con cofano in legno, candelieri e tendaggi" loading="lazy"></div>
  <div class="prose"><span class="eyebrow">Allestimento</span><h2 style="margin-top:0">Camera ardente</h2>
  <p>Ci occupiamo della preparazione della salma e dell'allestimento della camera ardente presso ospedali, strutture di accoglienza pubbliche e private, case di cura, abitazioni private e in qualunque altro luogo avvenga il decesso.</p>
  <h3>Vestizione e sistemazione della salma</h3>
  <p>I familiari ci affidano gli abiti scelti; il nostro personale provvede con delicatezza alla vestizione e alla sistemazione.</p></div>
</div></section>

<section class="alt"><div class="wrap split rev">
  <div class="photo"><img src="assets/img/sala-cofani.webp" alt="Sala esposizione cofani dell'agenzia La Sindone" loading="lazy"></div>
  <div class="prose"><span class="eyebrow">Nella nostra sala</span><h2 style="margin-top:0">Cofani</h2>
  <p>Un'ampia scelta di cofani nelle diverse essenze, <strong>larice, mogano, rovere, olmo, frassino</strong> e altre: dai legni più semplici ed essenziali ai più importanti, con finiture classiche e moderne. L'interno è abbinato a imbottiture in raso di vari colori, per la sepoltura e per la cremazione.</p>
  <p>Potete vederli di persona nella nostra sede: vi aiutiamo a scegliere con calma, senza pressioni.</p></div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><span class="eyebrow">Inoltre</span><h2>Ci occupiamo di tutto il resto</h2></div>
  <div class="grid g3">
    {card("globe","Trasporti in Italia e all'estero","Trasporto delle salme su tutto il territorio nazionale e verso l'estero, con autorizzazioni e pratiche necessarie alla sepoltura.")}
    {card("doc","Disbrigo pratiche","Pratiche funerarie e cimiteriali, permessi, comunicazioni con Comune e ASL: ve ne liberiamo noi.")}
    {card("candle","Annunci ed epigrafi","Realizziamo l'epigrafe, la affiggiamo nelle bacheche e la pubblichiamo online, nella sezione Necrologi del sito.","necrologi.html","Necrologi online")}
  </div>
</div></section>

<section class="alt" id="fiori"><div class="wrap split">
  <div class="prose"><span class="eyebrow">Fiori in tutto il mondo</span><h2 style="margin-top:0">I fiori possono dire più di mille parole</h2>
  <p>Realizziamo qualsiasi composizione floreale, dal mazzo più semplice all'addobbo più particolare: <strong>copribara, cuscini e ciotole</strong>. Possiamo far recapitare un omaggio floreale anche se siete lontani.</p>
  <a class="btn btn-ghost" href="contatti.html">Ordina un omaggio floreale</a></div>
  <div class="photo"><img src="assets/img/fiori.webp" alt="Composizioni floreali funebri di rose rosse e fiori misti" loading="lazy"></div>
</div></section>

<section id="sede"><div class="wrap split">
  <div class="photo" style="width:100%;max-width:480px;justify-self:center"><img src="assets/img/sandra-sede.webp" alt="Sandra Floreani davanti alla vetrina de La Sindone Onoranze Funebri a Tolmezzo" loading="lazy" width="640" height="640"></div>
  <div class="prose"><span class="eyebrow">Vi aspettiamo in sede</span><h2 style="margin-top:0">Venite a trovarci a Tolmezzo</h2>
  <p>Ogni scelta si fa meglio di persona, con calma. Nella nostra sede di <strong>Via Morgagni 2/A</strong> potete vedere cofani, urne, bronzi e articoli religiosi, e parlare direttamente con Sandra di ciò che desiderate per il vostro caro.</p>
  <p>Se non potete spostarvi, veniamo noi da voi.</p>
  <p style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="tel:{TEL_CELL}">{ICON['phone']} Chiama {TEL_CELL_TXT}</a>
  <a class="btn btn-ghost" href="https://www.google.com/maps/search/?api=1&query=Via+Morgagni+2/A,+33028+Tolmezzo+(UD)" target="_blank" rel="noopener">{ICON['pin']} Indicazioni</a></p></div>
</div></section>
""")

PAGES["cremazione.html"] = ("Cremazione a Tolmezzo e in Alto Friuli: come funziona | La Sindone",
"Cremazione, dispersione e affidamento delle ceneri: come esprimere la volontà, cosa prevede la legge, come avviene. La Sindone Onoranze Funebri, Tolmezzo.",
page_hero("Cremazione", "Cremazione", "Cremazione, dispersione e affidamento delle ceneri",
 "Vi diamo informazioni chiare sulla procedura e seguiamo per voi l'intero iter, nel pieno rispetto della normativa e delle volontà della persona.") + f"""
<section><div class="wrap split" style="align-items:start">
  <div class="prose">
    <h2 style="margin-top:0">Come esprimere la volontà di essere cremati</h2>
    <p>Chi desidera essere cremato dovrebbe formalizzare questa volontà, preferibilmente con una dichiarazione sottoscritta presso il Comune di residenza, oppure comunicandola al coniuge o al parente più prossimo. In assenza di una volontà scritta, i familiari possono decidere per la cremazione con una dichiarazione firmata.</p>
    <h2>Conservazione e dispersione delle ceneri</h2>
    <p>La legge consente la dispersione delle ceneri quando la persona l'ha indicata per iscritto, precisando il luogo. Le ceneri possono essere disperse nelle aree apposite dei cimiteri, in natura lontano dai centri abitati, in mare, nei laghi e nei fiumi alle distanze previste, o in aree private con il consenso dei proprietari.</p>
    <p>In alternativa l'urna può essere <strong>affidata ai familiari</strong> e custodita in casa, purché riporti il nome della persona e non venga mai aperta, oppure tumulata al cimitero.</p>
    <div class="callout">Le regole su dispersione e affidamento possono variare da Comune a Comune: vi indichiamo noi cosa è possibile nel vostro caso.</div>
    <h2>Come avviene</h2>
    <p>La cremazione si svolge in un impianto autorizzato. Al termine, le ceneri vengono raccolte nell'urna cineraria e consegnate ai familiari o destinate secondo le volontà espresse. Noi ci occupiamo del trasporto, delle autorizzazioni e di tutti i passaggi intermedi.</p>
  </div>
  <div>
    <div class="photo"><img src="assets/img/urna.webp" alt="Urna cineraria con una calla bianca" loading="lazy"></div>
    <div class="photo" style="margin-top:24px"><img src="assets/img/candela.webp" alt="Mani che custodiscono una candela accesa" loading="lazy"></div>
  </div>
</div></section>
""")

PAGES["servizi-cimiteriali.html"] = ("Lapidi e lavori cimiteriali in Carnia e Alto Friuli | La Sindone",
"Posa di lapidi, manutenzione di tombe e cappelle di famiglia, esumazioni, tumulazioni, bronzi e accessori. Sopralluogo e preventivo gratuiti. La Sindone, Tolmezzo.",
page_hero("Lapidi e cimitero", "Servizi cimiteriali", "Lapidi, tombe e lavori cimiteriali",
 "Ci prendiamo cura dei luoghi del ricordo anche dopo il funerale. Sopralluogo e preventivo sono sempre gratuiti.") + f"""
<section><div class="wrap">
  <div class="grid g3">
    {card("stone","Lapidi e posa in opera","Consulenza per la scelta della lapide, realizzazione e posa in opera. Sopralluogo e preventivo gratuiti.")}
    {card("shield","Manutenzione tombe e cappelle","Manutenzione ordinaria e straordinaria: sistemazione dei monumenti, ristrutturazione di loculi, riordino di tombe e cappelle di famiglia.")}
    {card("doc","Esumazioni, tumulazioni, traslazioni","Seguiamo le operazioni cimiteriali e le relative pratiche con i Comuni.")}
  </div>
</div></section>
<section class="alt"><div class="wrap split">
  <div class="photo"><img src="assets/img/bronzi.webp" alt="Lampade votive, vaso e portafiori in bronzo" loading="lazy"></div>
  <div class="prose"><span class="eyebrow">Bronzi e accessori</span><h2 style="margin-top:0">Portafiori, lampade, croci, fotoceramiche</h2>
  <p>Abbiamo selezionato fornitori di bronzi e accessori funerari di qualità, per offrirvi un'ampia scelta di portafiori, lampade, croci, fotoceramiche e vasi, garantendone qualità e durata. Ci occupiamo anche della sostituzione degli accessori esistenti.</p>
  <p><a class="btn btn-ghost" href="{CATALOGO_LIVE}" target="_blank" rel="noopener">Sfoglia il catalogo</a></p></div>
</div></section>
""")

PAGES["previdenza-funeraria.html"] = ("Previdenza funeraria: organizzare per tempo il proprio funerale | La Sindone",
"Con la previdenza funeraria decidete per tempo come sarà il vostro commiato, senza gravare sui familiari. La Sindone Onoranze Funebri, Tolmezzo.",
page_hero("Previdenza funeraria", "Previdenza funeraria", "Decidere per tempo, con serenità",
 "Organizzare in anticipo il proprio commiato significa essere certi che le proprie volontà saranno rispettate e sollevare i propri cari da scelte ed oneri in un momento di dolore.") + f"""
<section><div class="wrap split">
  <div class="prose">
    <h2 style="margin-top:0">Come funziona</h2>
    <p>Attraverso una <strong>polizza di previdenza funeraria</strong> potete stabilire fin da ora come desiderate che sia organizzato il funerale: ad esempio la scelta della cremazione, il luogo delle esequie, il tipo di cerimonia. La copertura previdenziale copre preventivamente le spese relative.</p>
    <ul class="checklist">
      <li>Le vostre volontà, messe nero su bianco</li>
      <li>Nessun onere economico improvviso per la famiglia</li>
      <li>Un colloquio senza impegno, con calma, quando preferite</li>
    </ul>
    <a class="btn btn-primary" href="contatti.html">Fissa un colloquio</a>
  </div>
  <div class="photo"><img src="assets/img/previdenza.webp" alt="Firma di un documento su una cartellina" loading="lazy"></div>
</div></section>
""")

PAGES["necrologi.html"] = ("Necrologi e annunci funebri – Tolmezzo, Carnia, Canal del Ferro | La Sindone",
"Annunci funebri ed epigrafi online curati da La Sindone: cerca per nome o paese e lascia un messaggio di cordoglio alla famiglia.",
page_hero("Necrologi", "Necrologi", "Annunci funebri e messaggi di cordoglio",
 "Qui trovate gli annunci delle persone che accompagniamo, con le informazioni sulle esequie. Potete lasciare un pensiero che consegneremo alla famiglia.") + f"""
<section><div class="wrap">
  <form class="search-box" action="{NECROLOGI_LIVE}" role="search" target="_blank">
    <label for="q2" class="skip">Cerca un necrologio</label>
    <input id="q2" name="q" type="search" placeholder="Nome, cognome o paese di residenza">
    <button class="btn btn-primary" type="submit">Cerca</button>
  </form>
  <div class="memo-grid" aria-label="Anteprima grafica degli annunci">
    {''.join(f'<div class="memo"><div class="portrait">{ICON["user"]}</div><h3>Nome Cognome</h3><div class="meta">di __ anni · Paese</div><a href="{NECROLOGI_LIVE}" target="_blank" rel="noopener">Lascia un messaggio</a></div>' for _ in range(4))}
  </div>
  <p class="placeholder-note">Anteprima grafica: nella versione definitiva qui verranno mostrati in automatico gli annunci del servizio Rete Imprese Funebri già in uso.<br>
  <a href="{NECROLOGI_LIVE}" target="_blank" rel="noopener">Consulta ora gli annunci sul sito attuale →</a></p>
</div></section>
<section class="alt"><div class="wrap split">
  <div class="photo"><img src="assets/img/epigrafi.webp" alt="Epigrafi, libro delle firme e ricordini" loading="lazy"></div>
  <div class="prose"><span class="eyebrow">Epigrafi e annunci</span><h2 style="margin-top:0">Annunciare con rispetto</h2>
  <p>Realizziamo l'epigrafe e l'annuncio funebre, li affiggiamo nelle bacheche dei paesi e li pubblichiamo online nella sezione Necrologi del sito, occupandoci di ogni aspetto della pubblicazione dell'estremo saluto.</p></div>
</div></section>
""")

PAGES["chi-siamo.html"] = ("Chi siamo – La Sindone di Floreani Sandra, Tolmezzo",
"La Sindone Onoranze Funebri di Floreani Sandra: sede a Tolmezzo e agenzia a Pontebba. Esclusivista Rete Imprese Funebri per l'Alto Friuli.",
page_hero("Chi siamo", "Chi siamo", "La Sindone, di Floreani Sandra",
 "Un punto di riferimento affidabile per le famiglie dell'Alto Friuli, che sanno di poter contare su di noi in ogni momento.") + f"""
<section><div class="wrap split">
  <div class="photo"><img src="assets/img/sandra-ritratto.webp" alt="Sandra Floreani nel suo ufficio" loading="lazy"></div>
  <div class="prose">
    <p class="lead">La fiducia che le famiglie ripongono in noi nasce da un impegno semplice: alleggerire il peso dell'organizzazione e delle incombenze, perché un momento così difficile sia il più possibile sereno.</p>
    <p>Affrontiamo questo compito con <strong>sensibilità e discrezione</strong>, offrendo un'assistenza immediata e completa. Siamo sempre reperibili, 24 ore su 24, fine settimana e festivi compresi, e organizziamo qualsiasi rito, civile o religioso, nel rispetto di ogni convinzione e credo.</p>
    <p>Con la sede di Tolmezzo e l'agenzia di Pontebba seguiamo le famiglie della Carnia, del Canal del Ferro e della Val Canale. E quando serve andiamo oltre: organizziamo funerali e trasporti ovunque in Italia e all'estero.</p>
  </div>
</div></section>
<section class="alt"><div class="wrap">
  <p class="quote">«L'ultimo messaggio, il saluto definitivo di chi rimane: la natura ci accompagna per tutta la vita e anche nel momento del distacco.»</p>
</div></section>
<section><div class="wrap">
  <div class="section-head"><span class="eyebrow">I nostri valori</span><h2>Come lavoriamo</h2></div>
  <div class="grid g3">
    {card("shield","Presenza","Sempre reperibili, giorno e notte. Quando chiamate, risponde una persona che conosce il territorio.")}
    {card("leaf","Rispetto","Ogni famiglia, ogni fede, ogni volontà. Riti civili e religiosi seguiti con la stessa cura.")}
    {card("doc","Chiarezza","Vi spieghiamo ogni passaggio e ogni costo, senza fretta e senza sorprese.")}
  </div>
  <div class="rete" style="justify-content:center;margin-top:40px;color:var(--ink-soft)"><img src="assets/img/rete-imprese-funebri.png" alt="Rete Imprese Funebri"><span><strong>Esclusivista per l'Alto Friuli</strong> della Rete Imprese Funebri</span></div>
</div></section>
""")

PAGES["contatti.html"] = ("Contatti – La Sindone Onoranze Funebri, Tolmezzo · Pontebba",
"Contatti e sedi di La Sindone Onoranze Funebri: Tolmezzo e Pontebba. Reperibilità 24h al 338 432 6940.",
page_hero("Contatti", "Contatti", "Parlate con noi",
 "Per un'urgenza chiamateci a qualsiasi ora. Per informazioni, preventivi o un colloquio potete anche scriverci.") + f"""
<section><div class="wrap split" style="align-items:start">
  <div>
    <div class="grid g2">
      <div class="card"><div class="card-ico">{ICON['phone']}</div><h3>Reperibilità 24h</h3><p><a href="tel:{TEL_CELL}" style="font-size:1.3rem;font-weight:600">{TEL_CELL_TXT}</a><br>anche festivi e di notte</p></div>
      <div class="card"><div class="card-ico">{ICON['wa']}</div><h3>WhatsApp</h3><p><a href="{WA}" target="_blank" rel="noopener">Scrivici un messaggio</a><br>per informazioni e foto</p></div>
      <div class="card"><div class="card-ico">{ICON['home']}</div><h3>Ufficio</h3><p><a href="tel:{TEL_FISSO}">{TEL_FISSO_TXT}</a><br>Fax {FAX_TXT}</p></div>
      <div class="card"><div class="card-ico">{ICON['doc']}</div><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    </div>
  </div>
  <div class="card" style="padding:32px">
    <h2 style="font-size:1.9rem">Scrivici</h2>
    <form class="form" id="contact-form" novalidate>
      <div class="row">
        <div><label for="nome">Nome e cognome</label><input id="nome" name="nome" autocomplete="name" required></div>
        <div><label for="tel">Telefono</label><input id="tel" name="tel" type="tel" autocomplete="tel" required></div>
      </div>
      <div><label for="motivo">Motivo</label>
        <select id="motivo" name="motivo">
          <option>Informazioni su un funerale</option><option>Cremazione</option><option>Lapidi e lavori cimiteriali</option>
          <option>Previdenza funeraria</option><option>Omaggio floreale</option><option>Altro</option>
        </select></div>
      <div><label for="msg">Messaggio</label><textarea id="msg" name="msg" rows="5"></textarea></div>
      <label class="check"><input type="checkbox" required> <span>Ho letto l'<a href="privacy.html" target="_blank">informativa privacy</a></span></label>
      <button class="btn btn-primary" type="submit">Invia richiesta</button>
      <small>Per un'urgenza non usate il modulo: chiamate il {TEL_CELL_TXT}.</small>
    </form>
  </div>
</div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Le nostre sedi</span><h2>Dove trovarci</h2></div>
  {sedi_block()}
</div></section>
""")


PAGES["privacy.html"] = ("Privacy policy | La Sindone Onoranze Funebri",
"Informativa sul trattamento dei dati personali di La Sindone di Floreani Sandra, Tolmezzo.",
f"""<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> › Privacy</div>
  <h1>Informativa sulla privacy</h1>
</div></section>
<section><div class="wrap narrow prose">
<p class="lead">Informativa ai sensi degli articoli 13 e 14 del Regolamento (UE) 2016/679 ("GDPR") per chi visita questo sito e per chi ci contatta.</p>

<h2>Titolare del trattamento</h2>
<p><strong>La Sindone di Floreani Sandra</strong><br>Via Morgagni 2/A, 33028 Tolmezzo (UD)<br>P.IVA 02791340306<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a> · Tel. <a href="tel:{TEL_FISSO}">{TEL_FISSO_TXT}</a></p>

<h2>Quali dati trattiamo</h2>
<h3>Dati di navigazione</h3>
<p>Il server che ospita il sito registra automaticamente alcuni dati tecnici necessari al suo funzionamento e alla sua sicurezza: indirizzo IP, data e ora della richiesta, pagina visitata, tipo di browser e sistema operativo. Questi dati non vengono usati per identificare i visitatori né per finalità di marketing.</p>
<h3>Dati che ci fornite voi</h3>
<p>Quando ci contattate per telefono, email, WhatsApp o tramite il modulo della pagina Contatti, trattiamo i dati che ci comunicate (nome, recapiti, contenuto della richiesta). Il modulo del sito non salva nulla: apre il vostro programma di posta con il messaggio già compilato, che decidete voi se inviare.</p>
<h3>Dati relativi al servizio funebre</h3>
<p>Per organizzare un servizio trattiamo i dati della persona defunta e dei familiari necessari per le pratiche con Comuni, ASL, cimiteri, parrocchie ed enti, per la pubblicazione di epigrafi e necrologi e per la fatturazione. Eventuali informazioni sulle convinzioni religiose sono trattate solo per organizzare il rito che ci viene richiesto.</p>

<h2>Perché li trattiamo e su quale base</h2>
<ul>
  <li><strong>Rispondere alle vostre richieste ed eseguire i servizi richiesti</strong>: esecuzione di un contratto o di misure precontrattuali (art. 6.1.b GDPR).</li>
  <li><strong>Adempiere agli obblighi di legge</strong> (fiscali, contabili, di polizia mortuaria): obbligo legale (art. 6.1.c GDPR).</li>
  <li><strong>Garantire la sicurezza e il funzionamento del sito</strong>: legittimo interesse del titolare (art. 6.1.f GDPR).</li>
  <li><strong>Pubblicare epigrafi e necrologi</strong>: su incarico e con il consenso dei familiari.</li>
</ul>

<h2>Per quanto tempo li conserviamo</h2>
<ul>
  <li>Richieste di informazioni non seguite da un incarico: fino a 12 mesi.</li>
  <li>Documenti contabili e fiscali: 10 anni, come previsto dalla legge.</li>
  <li>Dati di navigazione: per il tempo strettamente necessario alla sicurezza del sito.</li>
</ul>

<h2>A chi possono essere comunicati</h2>
<p>I dati non vengono diffusi né venduti. Possono essere comunicati, solo per le finalità indicate, a:</p>
<ul>
  <li>enti pubblici e privati coinvolti nel servizio (Comuni, ASL, cimiteri, crematori, parrocchie);</li>
  <li>testate e servizi di pubblicazione di necrologi, su incarico della famiglia;</li>
  <li>fornitori che ci supportano (hosting del sito, consulente fiscale), nominati responsabili del trattamento.</li>
</ul>
<p>I dati sono trattati in Italia e nell'Unione europea.</p>

<h2>Collegamenti a servizi esterni</h2>
<p>Il sito contiene semplici link a servizi di terzi (Google Maps, WhatsApp). Il sito non incorpora questi servizi e non trasmette loro dati: solo se cliccate un link venite indirizzati al servizio esterno, che tratta i dati secondo la propria informativa.</p>

<h2>I vostri diritti</h2>
<p>Potete chiedere in ogni momento l'accesso ai vostri dati, la rettifica, la cancellazione, la limitazione del trattamento, la portabilità e opporvi al trattamento (artt. 15–22 GDPR), scrivendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Avete inoltre il diritto di proporre reclamo al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">www.garanteprivacy.it</a>).</p>

<p><small>Ultimo aggiornamento: dicembre 2026.</small></p>
</div></section>
""")

PAGES["cookie.html"] = ("Cookie policy | La Sindone Onoranze Funebri",
"Cookie policy del sito di La Sindone Onoranze Funebri: il sito non usa cookie né strumenti di tracciamento.",
f"""<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> › Cookie</div>
  <h1>Cookie policy</h1>
</div></section>
<section><div class="wrap narrow prose">
<p class="lead">Questo sito non utilizza cookie né altri strumenti di tracciamento.</p>

<h2>Cosa significa</h2>
<ul>
  <li>Nessun cookie tecnico, analitico o di profilazione viene salvato sul vostro dispositivo.</li>
  <li>Nessun servizio di statistiche (come Google Analytics) e nessun pixel pubblicitario.</li>
  <li>Nessun contenuto di terze parti incorporato: i caratteri tipografici e le immagini sono ospitati sul nostro server.</li>
</ul>
<p>Per questo non vi chiediamo alcun consenso e non mostriamo banner sui cookie.</p>

<h2>Link a siti esterni</h2>
<p>Alcuni link portano a servizi di terzi (Google Maps, WhatsApp). Se li aprite, quei siti possono usare i propri cookie, secondo le loro informative.</p>

<h2>Come gestire i cookie nel browser</h2>
<p>Potete comunque controllare e cancellare i cookie dalle impostazioni del vostro browser (Chrome, Firefox, Safari, Edge).</p>

<h2>Aggiornamenti</h2>
<p>Se in futuro introdurremo strumenti che usano cookie, aggiorneremo questa pagina e, dove previsto dalla legge, vi chiederemo il consenso prima di attivarli.</p>
<p>Per domande: <a href="mailto:{EMAIL}">{EMAIL}</a>. Vedi anche l'<a href="privacy.html">informativa privacy</a>.</p>

<p><small>Ultimo aggiornamento: dicembre 2026.</small></p>
</div></section>
""")

for name, (title, desc, body) in PAGES.items():
    (ROOT / name).write_text(head(title, desc, name) + body + foot(), encoding="utf-8")
    print("scritto", name)
