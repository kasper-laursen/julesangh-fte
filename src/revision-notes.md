# Kilde- og revisionsnoter, 17. november 2026

Den historiske audit i `output/quality/rapport.html` beskriver udgaven før
rettelserne. Den aktuelle acceptkontrol står i
`output/quality/corrections-verification.json`. Ingen fysisk klaverprøve eller
lydaflytning er registreret som gennemført.

## Valgte melodier

Alle eksterne filer er fastlåst i `output/quality/references/`; de præcise URL'er,
hentningsdatoer og SHA-256 fremgår af det tilhørende manifest og
`src/validated-sources.json`. Toneart og register er bevidst valgt til denne
klaverudgave. B er i datakilderne engelsk B/dansk H; Bb er dansk B.

| Nr. | Kilde | Tilpasning til hæftet |
| --- | --- | --- |
| 1 | Spillefolk xx-juletrzet, kontrolleret mod Furefolk | C til D (+2 halvtoner); 12-taktsudgaven beholdes. Oktaverne er rettet. |
| 2 | Nodedyrene HoejtFraTraeetsGroenneTop | F-dur, uændret melodi og rytme. |
| 3 | Spillefolk xx-dejligerdenhimmel, Commons JGM og KB nr. 29 b | D-dur. Sluttonen er helnode som Commons-noden frem for Spillefolks MIDI-pause. Spillefolks forkerte komponistkreditering er ikke overtaget. |
| 4 | Spillefolk xx-sikkenvoldsom, kontrolleret mod Commons | C til F (+5); begge omkvædsgennemgange skrives ud. Melismer ved to kadencer. |
| 5 | Spillefolk xx-pzzzloftetsidder, 23.11.2024 | D/G-dur, hele melodien én oktav ned; optakten og pausen følger kilden. |
| 6 | Spillefolk xx-gladejul | A til C (+3), nodeværdier halveret til 6/8; tre konkrete melismer. Kildens sidste tavshed vises som pause. |
| 7 | Spillefolk xx-enroseszzzjegskyde | Samme toner og varigheder; 3/2 noteres som 6/4. Kildebuerne er gendannet. |
| 8 | Furefolk O-du-dejlige-gronne-trae | Kildens klingende C-dur-melodi transponeres til G. Den oktaverende diskantnøgle respekteres; klaverregister G3-G4. |
| 9 | Spillefolk xx-detkimer og KB nr. 24 | C til D (+2); punkteringer og syv melismer gendannes. |
| 10 | Østjyderne Der-er-noget-i-luften, Violin 1 | F-dur, optakt og hele melodien bevares. Det usikre årstal udelades. |
| 11 | Spillefolk xx-julenharbragt; tekstfraser kontrolleret mod KB nr. 36 | D-dur, lavere register A3-H4; den tomme MIDI-indledning udelades. Fire melismer retter tekstforskydningen. |
| 12 | Spillefolk xx-szzrenbanjomus, 18.12.2021 | Første omkvæd: 31 takter. Den alternative sidste slutning står særskilt og erstatter den sidste takt; separat øve-MIDI. |
| 13 | Spillefolk xx-dejligerjorden og Commons | C til D (+2); fem melismer og helnode til slut. |
| 14 | Nodedyrene NuDetJulIgen | G-dur; alle 39 toneangreb og deres varigheder følger MIDI'en. Kildens udvidede slutfrase noteres eksplicit med en sidste 4/4-takt, så hele forløbet er metrisk læsbart. |

PDF/MIDI fra samme udgiver er én kildefamilie. Nyere MIDI-filers korte
noteafslutninger (gating) normaliseres til noterede værdier, ikke til nye pauser.
Eventuelle varianter fra andre kilder erstattes ikke automatisk.

## Klaver og tekst

Venstrehånden er arrangeret på ny med enkelte bastoner og tætte treklange.
Septimakkorder bruger grundtone, terts og septim; kvinten kan udelades. Der er
højst tre samtidige toner, ingen greb over en oktav og ingen tangenter, som
begge hænder skal spille samtidig. Melodien ændres ikke for at gøre et greb
lettere. Tempoerne er forslag og kan sættes ned under indstudering.
Akkompagnementets fortegn staves efter akkordernes funktion, eksempelvis
dis i H7 og es i A-formindsket, så nodebilledet følger becifringerne.

Alle 14 sange bruger `song-template-piano.ily`: teksten følger melodistemmen,
inklusive konkrete buer og bindinger. Den kunstige tekstpuls er fjernet. De
fulde familietekster og navnevarianter er bevaret i `src/lyrics.json`.

MIDI eksporteres fra en separat score med præcis to hørbare klaverstemmer.
Becifringer er kun med i den trykte node. Den ekstra slutning til nr. 12 har
sin egen MIDI-fil; den almindelige 14-fil-ZIP indeholder de 14 hovedsatser.

## Bygning og historik

Den aktuelle PDF samles med Python, ReportLab og pypdf, som bevarer LilyPonds
vektornoder. Indholdsfortegnelsens sidetal beregnes fra det faktiske layout.
Alle vers får mindst 10,5 pt tekst og flyttes til fortsættelsessider frem for
at blive presset ned i lille skrift. Arial eller DejaVu Sans indlejres.

Den tidligere udgave med kilder, PDF og MIDI er gemt i
`output/archive/2026-11-16-before-corrections.zip`. Den gamle ZIP med syv
'korrigerede' MIDI-filer flyttes også til arkivet. De ældre LaTeX-filer er
sekundære teksteksporter; `build_book.py` er den gældende PDF-byggevej.

Den engangs-generator, der udførte kildeomlægningen, er
`src/revise_from_references.py`. Den behøver den arkiverede udgave og skal ikke
køres ved en almindelig bygning. Normalt redigeres LilyPond og lyrics.json
direkte; ændrede melodier kræver opdateret, begrundet kildevalidering.
