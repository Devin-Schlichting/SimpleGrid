# Anleitung neu erzeugen

1. Rohbilder aus dem echten Programm: `bash docs/anleitung/werkzeug/bilder.sh docs/anleitung/roh`
2. Rote Rahmen, Nummern und Knopfbilder: `python -I docs/anleitung/werkzeug/markieren.py docs/anleitung/roh docs/anleitung/bilder assets/fonts/Inter-Bold.ttf` (im Ordner `docs/anleitung` ausführen, Pfade dort relativ)
3. PDF mit Edge: `msedge --headless=new --no-pdf-header-footer --print-to-pdf=docs/anleitung/SimpleGrid-Anleitung.pdf docs/anleitung/anleitung.html`
4. Seiten zur Kontrolle als Bilder: `powershell -File docs/anleitung/werkzeug/pdfbilder.ps1 -Pdf <pdf> -Ziel <ordner>`

Die Markierungen in `markieren.py` sind Bildpunkt-Koordinaten (Fenster 1280×640, Zoom 175 %); ändert sich die Oberfläche, müssen sie angepasst werden.
