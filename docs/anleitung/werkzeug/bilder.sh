#!/bin/bash
# Erzeugt die Bildschirmbilder für die Anleitung (Rohbilder, ohne Markierungen).
set -e
cd /d/GitHub/SimpleGrid
export PATH="$HOME/.cargo/bin:$PATH"
OUT="$1"
mkdir -p "$OUT"
D=(
 --cmd 'cell.set={"cell":"A1","input":"Ware"}'
 --cmd 'cell.set={"cell":"B1","input":"Menge"}'
 --cmd 'cell.set={"cell":"C1","input":"Preis"}'
 --cmd 'cell.set={"cell":"D1","input":"Gesamt"}'
 --cmd 'cell.set={"cell":"A2","input":"Brot"}'
 --cmd 'cell.set={"cell":"B2","input":"2"}'
 --cmd 'cell.set={"cell":"C2","input":"2,50"}'
 --cmd 'cell.set={"cell":"A3","input":"Milch"}'
 --cmd 'cell.set={"cell":"B3","input":"3"}'
 --cmd 'cell.set={"cell":"C3","input":"1,20"}'
 --cmd 'cell.set={"cell":"A4","input":"Äpfel"}'
 --cmd 'cell.set={"cell":"B4","input":"1"}'
 --cmd 'cell.set={"cell":"C4","input":"3,99"}'
 --cmd 'home.numberFormat={"range":"C2:D6","code":"#,##0.00 €"}'
 --cmd 'selection.set={"range":"A1"}'
 --cmd 'view.zoom={"percent":175}'
)
S="cargo run -q -p simplegrid-ui-egui --example snapshot -- --language de --size 1280x640"
# Übersicht mit markierten Zellen A2:A4
$S "${D[@]}" --cmd 'selection.set={"range":"A2:A4"}' "$OUT/markiert.png"
# Rechnen: D2 in der Eingabe
$S "${D[@]}" --cmd 'selection.set={"range":"D2"}' --eingabe '=B2*C2' "$OUT/rechnen.png"
# D2 fertig gerechnet, ausgewählt (Ausfüllkästchen)
$S "${D[@]}" --cmd 'cell.set={"cell":"D2","input":"=B2*C2"}' --cmd 'selection.set={"range":"D2"}' "$OUT/ziehen_vorher.png"
$S "${D[@]}" --cmd 'cell.set={"cell":"D2","input":"=B2*C2"}' --cmd 'cell.set={"cell":"D3","input":"=B3*C3"}' --cmd 'cell.set={"cell":"D4","input":"=B4*C4"}' --cmd 'selection.set={"range":"D2:D4"}' "$OUT/ziehen_nachher.png"
# Summe: C2:C4 markiert, Ziel C5
$S "${D[@]}" --cmd 'selection.set={"range":"C2:C4"}' --summe "$OUT/summe.png"
# Register Schrift und Farbe, Zeilen und Spalten, Drucken
$S "${D[@]}" --cmd 'selection.set={"range":"A1:D1"}' --register 1 "$OUT/schrift.png"
$S "${D[@]}" --cmd 'selection.set={"range":"A3"}' --register 3 "$OUT/zeilen.png"
$S "${D[@]}" --register 4 "$OUT/drucken.png"
$S "${D[@]}" --seitenansicht "$OUT/seitenansicht.png"
echo fertig
