# La Sindone Onoranze Funebri – demo

Demo statica del restyling di <https://www.onoranzelasindone.it/>, pubblicata su GitHub Pages:
<https://jellero.github.io/lasindone/>

Sviluppo web: Jacopo Ellero — [JDevPro](https://www.jdevpro.it/).

La versione di produzione è in Astro, in un repository separato.
`demo-astra/` contiene la build Astro in modalità demo (<https://jellero.github.io/lasindone/demo-astra/>), identica al sito di produzione salvo barra demo e `noindex`.

## Build
HTML/CSS/JS statici, nessuna dipendenza. Le pagine si generano da `build.py`:
```bash
python build.py
```

## Struttura
- `build.py`: contenuti, header/footer condivisi, schema.org; scrive i file `*.html`
- `assets/css/style.css`, `assets/js/main.js`
- `assets/img/`: immagini WebP ottimizzate

Tutte le pagine hanno `noindex` e la barra "Demo di restyling".
