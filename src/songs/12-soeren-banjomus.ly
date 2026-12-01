\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Søren Banjomus"
tempoMark = { \tempo "Muntert" 4 = 120 }
melody = \fixed c {
\key a \major \time 2/4
  \tuplet 3/2 { e'8 e'8 e'8 } e'8. cis'16 |
  fis'8. gis'16 fis'4 |
  \tuplet 3/2 { e'8 e'8 e'8 } e'8. cis'16 |
  fis'4. r8 |
  e'8. e'16 e'8. e'16 |
  fis'8. fis'16 fis'8. fis'16 |
  gis'8. a'16 gis'8. fis'16 |
  e'4. r8 |
  \tuplet 3/2 { fis'8 fis'8 fis'8 } fis'8. d'16 |
  gis'8. a'16 gis'4 |
  \tuplet 3/2 { fis'8 fis'8 fis'8 } fis'8. d'16 |
  gis'4. r8 |
  fis'8. fis'16 fis'8. fis'16 |
  gis'8. a'16 gis'8. fis'16 |
  e'8. fis'16 e'8. fis'16 |
  e'4 r8 e'8 |
  a'8. a'16 a'8. a'16 |
  a'8. e'16 fis'8. g'16 |
  g'8. fis'16 fis'8. f'16 |
  fis'4 r8 fis'8 |
  b'8. b'16 b'8. b'16 |
  b'8. fis'16 gis'8. a'16 |
  gis'8. gis'16 a'8. ais'16 |
  b'4. r8 |
  \tuplet 3/2 { e'8 e'8 e'8 } e'8. cis'16 |
  fis'8. gis'16 fis'4 |
  \tuplet 3/2 { e'8 e'8 e'8 } e'8. cis'16 |
  gis'4. r8 |
  fis'8. f'16 fis'8. g'16 |
  gis'4 e'4 |
  a'2 |
  \bar "|."
}
songChords = \chordmode {
\time 2/4
  a2 |
  fis2:m |
  a2 |
  fis2:m |
  a2 |
  a2:dim |
  e2:7 |
  e2:7 |
  b2:m |
  e2:7 |
  b2:m |
  e2:7 |
  b2:m |
  e2:7 |
  a2 |
  e2:7 |
  a2 |
  d2 |
  b2:7 |
  e2:7 |
  a2 |
  d2 |
  e2:7 |
  b2:7 |
  a2 |
  fis2:m |
  a2 |
  fis2:7 |
  b2:7 |
  e2:7 |
  a2
}
leftHand = \fixed c {
\clef bass
\key a \major \time 2/4
  a,4 <a, cis e>4 |
  fis,4 <a, cis fis>4 |
  a,4 <a, cis e>4 |
  fis,4 <a, cis fis>4 |
  a,4 <a, cis e>4 |
  a,4 <a, c ees>4 |
  e,4 <gis, d e>4 |
  e,4 <gis, d e>4 |
  b,4 <b, d fis>4 |
  e,4 <gis, d e>4 |
  b,4 <b, d fis>4 |
  e,4 <gis, d e>4 |
  b,4 <b, d fis>4 |
  e,4 <gis, d e>4 |
  a,4 <a, cis e>4 |
  e,4 <gis, d e>4 |
  a,4 <a, cis e>4 |
  d,4 <a, d fis>4 |
  b,4 <a, b, dis>4 |
  e,4 <gis, d e>4 |
  a,4 <a, cis e>4 |
  d,4 <a, d fis>4 |
  e,4 <gis, d e>4 |
  b,4 <a, b, dis>4 |
  a,4 <a, cis e>4 |
  fis,4 <a, cis fis>4 |
  a,4 <a, cis e>4 |
  fis,4 <ais, e fis>4 |
  b,4 <a, b, dis>4 |
  e,4 <gis, d e>4 |
  a,4 <a, cis e>4 |
  \bar "|."
}
verseOne = \lyricmode {
  Skil -- le -- ma -- din -- ke din -- ke -- du, skil -- le -- ma -- din -- ke -- du.
  Hør på Sø -- ren Ban -- jo -- mus, han spil -- ler nem -- lig nu.
  Skil -- le -- ma -- din -- ke din -- ke -- du, skil -- le -- ma -- din -- ke -- du.
  Kom og syng og dans med os, det syn's vi, at I sku'.
  Vi glæ -- der os til ju -- le -- af -- ten, så bli'r træ -- et tændt,
  og vi får fi -- ne ju -- le -- ga -- ver, ih, hvor er vi spændt.
  Skil -- le -- ma -- din -- ke din -- ke -- du, skil -- le -- ma -- din -- ke -- du,
  bar' det alt -- så snart var jul.
}
endingMelody = \fixed c {
\key a \major \time 2/4
  a'8. a'16 gis'8. a'16 |
  gis'8 fis'4. |
  fis'8. f'16 fis'8. g'16 |
  gis'4 e'4 |
  a'2 |
  \bar "|."
}
endingLeft = \fixed c {
\clef bass
\key a \major \time 2/4
  a,4 <a, cis e>4 |
  fis,4 <ais, e fis>4 |
  b,4 <a, b, dis>4 |
  e,4 <gis, d e>4 |
  a,4 <a, cis e>4 |
  \bar "|."
}
endingChords = \chordmode {
\time 2/4
  a2 |
  fis2:7 |
  b2:7 |
  e2:7 |
  a2
}
endingLyrics = \lyricmode { jul, ka' ik -- ke ven -- te, bar' det alt -- så snart var jul. }
\include "song-template-piano.ily"
\include "song-ending.ily"
