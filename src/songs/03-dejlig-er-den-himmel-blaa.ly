\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Dejlig er den himmel blå"
tempoMark = { \tempo "Roligt" 4 = 88 }
melody = \fixed c {
\key d \major \time 4/4
  d'4 e'4 fis'4 g'4 |
  a'4 d''4 a'2 |
  b'4. a'8 g'4 fis'4 |
  a'4 a'4 e'2 |
  e'4. fis'8 g'4 e'4 |
  fis'4. g'8 a'4 fis'4 |
  e'4. fis'8 g'4 e'4 |
  fis'4. g'8 a'4 fis'4 |
  a'4 d''4 a'4 fis'4 |
  g'4 e'4 fis'2 |
  a'4 d''4 a'4 fis'4 |
  g'2 e'2 |
  d'1 |
  \bar "|."
}
songChords = \chordmode {
\time 4/4
  d1 |
  d1 |
  g2 d2 |
  d2 a2:7 |
  a1:7 |
  d1 |
  a1:7 |
  d1 |
  d2 b2:m |
  a2:7 d2 |
  d2 b2:m |
  e2:m a2:7 |
  d1
}
leftHand = \fixed c {
\clef bass
\key d \major \time 4/4
  d,2 <a, d fis>2 |
  d,2 <a, d fis>2 |
  <b, d g>2 <a, d fis>2 |
  <a, d fis>2 <cis g a>2 |
  a,2 <cis g a>2 |
  d,2 <d fis a>2 |
  a,2 <cis g a>2 |
  d,2 <d fis a>2 |
  <d fis a>2 <b, d fis>2 |
  <cis g a>2 <d fis a>2 |
  <d fis a>2 <b, d fis>2 |
  <b, e g>2 <cis g a>2 |
  d,2 <d fis a>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Dej -- lig er den him -- mel blå, lyst det er at se der -- på,
  hvor de gyld -- ne stjer -- ner blin -- ke, hvor de smi -- le, hvor de vin -- ke,
  os fra jor -- den op til sig, os fra jor -- den op til sig.
}
\include "song-template-piano.ily"
