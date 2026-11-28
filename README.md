# Tempio di Smeraldo

Gioco d'azione per cellulare: guidi Kiko l'esploratore attraverso la giungla fino al Tempio di Smeraldo.

**Gioca:** https://mikeflower.github.io/TempioDiSmeraldo/

## Come si gioca

Si gioca con un **joystick**: appoggia il pollice dove vuoi sullo schermo e il joystick compare lì.

1. **Le Liane** – tocca lo schermo (o spingi il joystick in su) per lasciare la liana: Kiko vola in avanti con lo slancio e deve afferrare quella successiva. Se cade, finisce nella palude.
2. **Il Fiume** – joystick giù per immergerti, su per risalire (a riposo Kiko torna piano a galla), avanti e indietro per nuotare più veloce o più piano. Schiva coccodrilli, piranha e rocce. Kiko respira solo in superficie: tieni d'occhio la barra dell'aria e prendi le bolle.
3. **Le Rovine** – Kiko corre da solo. Joystick su per saltare massi, serpenti, rovi e crepacci (va bene anche un tocco); giù per scivolare sotto tronchi e frecce, finché lo tieni giù.

In cima al tempio Kiko prende lo smeraldo e parte una nuova spedizione, più veloce. Ogni spedizione completata dà una vita in più (fino a 5).

- **Meglio in orizzontale.** In verticale il joystick sta nella fascia sotto il gioco.
- **Schermo intero:** il pulsante in alto a destra (su Android gira anche lo schermo in orizzontale).
- **Sulla schermata Home:** dal menu del browser scegli "Aggiungi a schermata Home"; poi si apre a tutto schermo e funziona anche senza rete.
- **Da computer:** frecce o WASD come joystick (su/spazio salta, giù scivola e si immerge, sinistra/destra nel fiume), P pausa, M audio.
- Il record resta salvato nel telefono.

## Struttura

| Percorso | Cosa contiene |
| --- | --- |
| `docs/` | il sito pubblicato da GitHub Pages (`index.html`, `sw.js`, manifest e icone) |
| `index.html` | rimanda a `docs/` se GitHub Pages pubblica la cartella principale invece di `/docs` |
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
