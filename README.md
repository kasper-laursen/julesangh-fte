# Julesange 2026

Sanghæftet har 14 sange. Hver sang har én A4-side med melodi og
becifringer over den samlede familietekst. Første vers står også
stavelsesdelt under melodinoderne. Siden med den første sang er side 1,
og indholdsfortegnelsen er uden sidetal. Vers, omkvæd og slutning læses spaltevis oppefra og ned.
Hver verselinje sættes som én trykt linje.
Sangteksten under noderne står i 11 pt med fælles grundafstand. Der er
plads til lidt ekstra luft, hvor noder og tekst ellers ville støde sammen.

## Nodeforlæg og kontrol

De 14 PNG-filer i [assets/scores](assets/scores/) er de konkrete nodeforlæg.
De tilsvarende LilyPond-filer i [src/source-scores](src/source-scores/)
følger forlæggenes tonearter, taktarter, melodier, pauser, gentagelser og
becifringer. Becifringerne står over melodien. H og B♭ følger
forlæggenes navngivning, og formindskede akkorder vises med °.

Kontrol-PDF'en har 28 sider. Hver sang starter med det originale PNG øverst
og LilyPond-transskriptionen nederst. Derefter følger sangens side fra
sanghæftet. Originale billeder kan have beskåret kildetekst i kanterne.
Stavelserne fra første vers står under de transskriberede noder.
Søren Banjomus følger teksten under noderne i Spillefolks forlæg.
På sangsiderne står de fulde familietekster samlet nedenunder.

Sangsiderne og kontrolsiderne har klikbare links til nodeforlæggene.

Juletræet med sin pynt, Højt fra træets grønne top, Glade jul,
En rose så jeg skyde og Søren Banjomus bruger forlæg fra Folkets Hus
Spillefolk. De fem kontrolbilleder viser
nodedelen af de publicerede PDF'er.

### Glade jul, dejlige jul

Hæftet bruger [Folkets Hus Spillefolks version](https://www.spillefolk.dk/nodesamling/visnode.php?key=xx-gladejul)
i A-dur og 3/4. Kontrolsiden viser nodedelen af Spillefolks PDF, og
sangsiden viser de fire vers i familiens tekstversion. Becifringerne
står over melodien i samme placering i takterne som i forlægget.

## Spillenoter

- **Juletræet med sin pynt.** Spillefolks version står i C-dur.
- **Sikken voldsom trængsel og alarm.** Spil gentagelsen som markeret i nodeforlægget.
  Komponistangivelsen i hæftet følger billedets kreditering.
- **På loftet sidder nissen med sin julegrød.** Forlægget skifter fra D-dur til G-dur.
- **En rose så jeg skyde.** Sangsiden viser melodistemmen med becifringer. MIDI gengiver begge stemmer fra forlægget.
- **Søren Banjomus.** Familiens rækkefølge er omkvæd, vers 1, omkvæd,
  vers 2 og omkvæd. Familiens slutningsord står sammen med de øvrige vers.
  Begge noterede slutninger står i samme nodeblok.

## Bygning

Kør fra projektmappen med Python 3.12+, LilyPond 2.26 og Ghostscript:

    python -m pip install -r requirements.txt
    python src/build_book.py
    python src/verify_build.py

LilyPond findes på PATH, via miljøvariablen LILYPOND eller i den
lokale, portable Windows-installation. Ghostscript bruges til at beskære
node-PDF'erne med afstandene fra LilyPonds sideopsætning. Det findes på PATH
eller i den portable Windows-installation. Bygningen bruger Georgia til
titler, vers og sangteksten under noderne på macOS og Windows. Krediteringer
og kilder står i Arial. På Linux bruges installerede DejaVu- eller Liberation-fonte.

PDF'erne ligger i output/pdf/. Bygningen eksporterer også 14 MIDI-filer
fra de samme melodistemmer i output/midi-melodi/ samt en samlet ZIP.
MIDI bruger klaverlyd og følger de noterede stemmer og gentagelser.
Kør kommandoen nedenfor for at opdatere
ZIP-filen med kildefiler i output/source/.

    python src/build_book.py --package-only
