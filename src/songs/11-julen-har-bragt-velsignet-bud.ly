\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Julen har bragt velsignet bud"
tempoMark = { \tempo "Andante" 4. = 56 }
melody = \fixed c {
\key d \major \time 6/8
  fis'8 d'8 fis'8 a'4 fis'8 |
  d'4 e'8 fis'4 d'8 |
  b'4 b'8 a'8. g'16 fis'8 |
  e'4. a8 r8 a'8 |
  fis'8 d'8 fis'8 a'4 fis'8 |
  d'4 e'8 fis'4 a'8 |
  e'8. fis'16 e'8 a'8.( gis'16) a'8 |
  b'4. a'4 r8 |
  e'8. d'16 e'8 fis'4 fis'8 |
  g'4 e'8 fis'4 d'8 |
  g'4 fis'8 e'8. fis'16 e'8 |
  e'4. a8 r8 a'8 |
  a'8 fis'8 g'8 a'4 fis'8 |
  e'8( g'8) fis'8 e'4 a'8 |
  fis'8 g'8 b'8 a'8.( g'16) fis'8 |
  fis'4 e'8( d'4.) |
  \bar "|."
}
songChords = \chordmode {
\time 6/8
  d2. |
  b4:m a8 d4. |
  g4. d4. |
  a2. |
  d2. |
  d4. a4. |
  a4. fis4.:m |
  e4.:7 a4. |
  a4.:7 d4. |
  e4:m a8 d4. |
  d4:7 g8 d8. e8.:7 |
  a2. |
  d2. |
  a2. |
  d8 g4 a4. |
  b4:m a8 d4.
}
leftHand = \fixed c {
\clef bass
\key d \major \time 6/8
  d,4. <a, d fis>4. |
  <b, d fis>4 <a, cis e>8 <a, d fis>4. |
  <b, d g>4. <a, d fis>4. |
  a,4. <a, cis e>4. |
  d,4. <a, d fis>4. |
  <a, d fis>4. <a, cis e>4. |
  <a, cis e>4. <a, cis fis>4. |
  <gis, d e>4. <a, cis e>4. |
  <g, a, cis>4. <fis, a, d>4. |
  <g, b, e>4 <a, cis e>8 <a, d fis>4. |
  <c d fis>4 <b, d g>8 <a, d fis>8. <gis, d e>8. |
  a,4. <a, cis e>4. |
  d,4. <a, d fis>4. |
  a,4. <a, cis e>4. |
  <a, d fis>8 <b, d g>4 <a, cis e>4. |
  <b, d fis>4 <a, cis e>8 <a, d fis>4. |
  \bar "|."
}
verseOne = \lyricmode {
  Ju -- len har bragt vel -- sig -- net bud; nu glæ -- des gam -- le og un -- ge:
  hvad eng -- le -- ne sang i ver -- den ud, nu al -- le små børn skal sjun -- ge.
  Gre -- nen fra li -- vets træ står skønt med lys som fug -- le på kvis -- te.
  Det barn, som sig glæ -- der fromt og kønt, skal al -- drig den glæ -- de mi -- ste.
}
\include "song-template-piano.ily"
