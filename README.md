# La Sindone Onoranze Funebri – demo restyling

Proposta di restyling di <https://www.onoranzelasindone.it/> (La Sindone di Floreani Sandra, Tolmezzo – UD).
Sito statico (HTML/CSS/JS, nessuna dipendenza). Le pagine si rigenerano con `python build.py`.

> Demo non ufficiale: tutte le pagine hanno `noindex` e una barra "Demo di restyling". Vanno tolte alla messa online.

## Pagine
| File | Contenuto |
|---|---|
| `index.html` | Home: chiamata 24h in evidenza, cosa fare per situazione, servizi, Sandra, necrologi, zone servite, sedi, FAQ |
| `cosa-fare.html` | Guida passo passo (casa, ospedale/RSA, estero, straniero residente, documenti) |
| `servizi-funebri.html` | Camera ardente, vestizione, cofani, trasporti, pratiche, epigrafi, fiori |
| `cremazione.html` | Volontà, dispersione/affidamento ceneri, come avviene |
| `servizi-cimiteriali.html` | Lapidi, manutenzione tombe, esumazioni, bronzi + link al catalogo attuale |
| `previdenza-funeraria.html` | Polizza previdenza funeraria |
| `necrologi.html` | Ricerca annunci: da collegare al widget Rete Imprese Funebri / annuncifunebri.it già in uso |
| `chi-siamo.html` | Sandra Floreani, valori, esclusiva Rete Imprese Funebri per l'Alto Friuli |
| `contatti.html` | Telefoni, WhatsApp, email, modulo (apre una mail precompilata), 2 sedi con mappa |

## Cosa cambia rispetto al sito attuale
- **Il telefono 24h è sempre visibile**: barra in alto, box in hero e su mobile pulsanti fissi "Chiama ora" e "WhatsApp".
- **Nuova guida "Cosa fare subito"**: è la prima ricerca di chi ha appena perso qualcuno. Il concorrente più forte della zona (De Franceschi, Paluzza) la ha già.
- **Fiducia**: il volto di Sandra è in primo piano ("una persona, non un centralino"), con le 2 sedi e l'esclusiva Rete Imprese Funebri.
- **SEO locale**: title e H1 nominano Tolmezzo, la Carnia e l'Alto Friuli. Ci sono i dati strutturati `FuneralHome` con le 2 sedi, una pagina per ogni servizio e l'elenco delle zone servite. Questo serve anche a non confondersi con l'omonima "La Sindone" di Torino/Moncalieri (onoranzefunebrilasindone.it).
- **Correzioni**: rimossi i testi duplicati, i refusi ("Via Morgani", "il servizi", "di svolge", "una caro") e i link a "#" (Facebook, catalogo).
- **Accessibilità**: testo grande, contrasto alto, pulsanti larghi e navigazione da tastiera.

## Foto: cosa è stato tenuto e cosa no
Tenute, perché autentiche o coerenti:
- Sandra in ufficio (2 foto)
- Sala cofani
- Camera ardente
- Composizioni floreali
- Foto della rosa sul cofano (sfondo hero, fornita dal cliente) e nuovo ritratto di Sandra in alta risoluzione
- Prato di iris (non più usato in home)
- Urna, candela, epigrafi, bronzi, firma della previdenza

**Scartate**:
- `Lavori-Cimiteriali*.jpg` e `manutenzione-tombe.jpg`: sono tombe-giardino di cimiteri tedeschi, con nomi leggibili sulle lapidi. Non sono coerenti con i cimiteri friulani e mostrano dati di terzi.
- `Firma-cremazione.jpg`: il documento è in inglese.
- La "Creazione di Adamo" (`crea.jpg`): non c'entra con il servizio.
- Angelo in plastica (`Funerale-previdenza.jpg`): kitsch.
- Il cofanetto con il logo sovrapposto: fotomontaggio di bassa qualità.
- Carro funebre: è una foto da catalogo e non il mezzo dell'agenzia, quindi non è usata in pagina.

Nessun fornitore è citato per nome. La foto dei bronzi è generica, ma viene dal catalogo di un fornitore: da sostituire con una foto propria se possibile.

Le foto originali sono piccole (circa 540 px). **Servono foto nuove**: sede, sala cofani, mezzi, Sandra e lo staff, cimiteri locali con lapidi posate dall'agenzia.

## Da confermare con l'agenzia prima della messa online
- [ ] WhatsApp sul 338 432 6940 (risulta dalle directory, non dal sito)
- [ ] Indirizzo corretto: Via Morgagni 2/A (il sito attuale riporta "Morgani")
- [ ] Anno di fondazione e storia: non presenti sul sito, utili contro i concorrenti ("dal 1964", "dal 1978")
- [ ] Orari d'ufficio delle 2 sedi
- [ ] Pagina Facebook (ora il link va a "#") e numero verde ("in attivazione")
- [ ] Disponibilità di una sala del commiato / casa funeraria (Piazza e De Franceschi la promuovono)
- [ ] Integrazione del widget necrologi annuncifunebri.it (Rete Imprese Funebri)
- [ ] Invio reale del modulo contatti (ora apre il client di posta)
- [ ] Unificare le 3 schede duplicate su PagineGialle e verificare la scheda Google Business
