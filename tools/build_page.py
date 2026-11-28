#!/usr/bin/env python3
"""Assembla src/gioco.html in docs/index.html e genera docs/sw.js.

src/gioco.html e' il gioco cosi' come gira negli artifact di Claude: inizia con
<title>, i font e lo <style>, poi la <canvas> e lo <script>. Qui lo si avvolge in
una pagina completa con manifest, icone e service worker per GitHub Pages.
"""
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "gioco.html"
DOCS = ROOT / "docs"

HEAD = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Gioco d'azione per cellulare: Kiko l'esploratore salta tra le liane, nuota nel fiume tra i coccodrilli e corre tra le rovine fino al Tempio di Smeraldo.">
<meta name="theme-color" content="#0c1f17">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Smeraldo">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
"""

EXTRA_STYLE = """<style>
/* Fuori dagli artifact: tiene HUD e pulsanti lontani da notch e barre di sistema. */
html { padding: env(safe-area-inset-top, 0px) env(safe-area-inset-right, 0px) env(safe-area-inset-bottom, 0px) env(safe-area-inset-left, 0px); }
</style>
"""

SW_REGISTER = """<script>
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
</script>
"""


def main():
    src = SRC.read_text(encoding="utf-8")
    cut = src.index("<canvas")
    head_part, body_part = src[:cut].rstrip(), src[cut:].strip()
    page = HEAD + head_part + "\n" + EXTRA_STYLE + "</head>\n<body>\n" + body_part + "\n" + SW_REGISTER + "</body>\n</html>\n"
    (DOCS / "index.html").write_text(page, encoding="utf-8")

    version = hashlib.sha256(page.encode("utf-8")).hexdigest()[:10]
    sw = (ROOT / "src" / "sw.js").read_text(encoding="utf-8").replace("__VERSIONE__", version)
    (DOCS / "sw.js").write_text(sw, encoding="utf-8")
    print(f"docs/index.html e docs/sw.js aggiornati (versione {version})")


if __name__ == "__main__":
    main()
