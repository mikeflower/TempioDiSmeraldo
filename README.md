# Tempio di Smeraldo

Gioco d'azione per cellulare: guidi Kiko l'esploratore attraverso la giungla fino al Tempio di Smeraldo.

**Gioca:** https://mikeflower.github.io/TempioDiSmeraldo/

## Come si gioca

1. **Le Liane** – tocca lo schermo per lasciare la liana: Kiko vola in avanti con lo slancio e deve afferrare quella successiva. Se cade, finisce nella palude.
2. **Il Fiume** – tieni premuto per immergerti, lascia per tornare a galla. Schiva coccodrilli, piranha e rocce. Kiko respira solo in superficie: tieni d'occhio la barra dell'aria e prendi le bolle.
3. **Le Rovine** – Kiko corre da solo. Tocca a destra per saltare massi, serpenti, rovi e crepacci; tocca a sinistra per scivolare sotto tronchi e frecce.

In cima al tempio Kiko prende lo smeraldo e parte una nuova spedizione, più veloce. Ogni spedizione completata dà una vita in più (fino a 5).

- **Meglio in orizzontale.** In verticale sotto il gioco compaiono i pulsanti grandi.
- **Schermo intero:** il pulsante in alto a destra (su Android gira anche lo schermo in orizzontale).
- **Sulla schermata Home:** dal menu del browser scegli "Aggiungi a schermata Home"; poi si apre a tutto schermo e funziona anche senza rete.
- **Da computer:** spazio o freccia su per saltare, freccia giù per scivolare (e per immergerti), P pausa, M audio.
- Il record resta salvato nel telefono.

## Struttura

| Percorso | Cosa contiene |
| --- | --- |
| `docs/` | il sito pubblicato da GitHub Pages (`index.html`, `sw.js`, manifest e icone) |
| `src/gioco.html` | il gioco: grafica, suoni e logica in un solo file, senza librerie |
| `src/sw.js` | modello del service worker per giocare senza rete |
| `tools/build_page.py` | assembla `src/` in `docs/index.html` e genera `docs/sw.js` |
| `tools/icone.js` | disegna le icone dell'app in `docs/` (serve Playwright) |

## Modificare il gioco

Si modifica `src/gioco.html`, poi si rigenera la pagina pubblicata:

```bash
python3 tools/build_page.py
```

Grafica, personaggi e livelli sono originali, disegnati via codice sulla `<canvas>`; i font sono Lilita One e Nunito da Google Fonts.
