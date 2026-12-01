\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Juletræet med sin pynt"
tempoMark = { \tempo "Moderato" 4 = 104 }
melody = \fixed c {
\key d \major \time 4/4
  a'4 a'4 g'4 fis'4 |
  e'4 fis'4 d'4 r4 |
  b4 cis'4 d'4 a4 |
  e'4 a4 fis'4 r4 |
  fis'4 g'4 fis'4 e'4 |
  d'4 fis'4 e'4 r4 |
  a'4 b'4 a'4 gis'4 |
  fis'4 gis'4 a'4 r4 |
  d''4 d''4 b'4 d''4 |
  a'4 g'4 fis'4 r4 |
  b'4 a'4 g'4 fis'4 |
  e'4 fis'4 d'4 r4 |
  \bar "|."
}
songChords = \chordmode {
\time 4/4
  d2 g2 |
  a2:7 d2 |
  g2 d2 |
  a2:7 d2 |
  b1:m |
  b2:m e2:7 |
  a2 e2:7 |
  b4:m e4:7 a2 |
  d2 g2 |
  a4 b4:dim b2:m |
  b2:m e2:m7 |
  a2:7 d2
}
leftHand = \fixed c {
\clef bass
\key d \major \time 4/4
  <a, d fis>2 <b, d g>2 |
  <g, a, cis>2 <fis, a, d>2 |
  <g, b, d>2 <fis, a, d>2 |
  <g, a, cis>2 <fis, a, d>2 |
  b,2 <fis, b, d>2 |
  <fis, b, d>2 <gis, d e>2 |
  <a, cis e>2 <gis, d e>2 |
  <b, d fis>4 <gis, d e>4 <a, cis e>2 |
  <a, d fis>2 <b, d g>2 |
  <a, cis e>4 <b, d f>4 <b, d fis>2 |
  <b, d fis>2 <g, d e>2 |
  <g, a, cis>2 <fis, a, d>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Ju -- le -- træ -- et med sin pynt ven -- ter på, vi får be -- gyndt.
  Al -- drig har det vær't så grønt, al -- drig har det vær't så kønt.
  Og fra sel -- ve him -- len gled vist den sto -- re stjer -- ne ned.
}
\include "song-template-piano.ily"
