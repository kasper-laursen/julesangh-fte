\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Det kimer nu til julefest"
tempoMark = { \tempo "Højtideligt" 4 = 96 }
melody = \fixed c {
\key d \major \time 3/4
\partial 4
  fis'4 |
  fis'2 fis'4 |
  d'2 fis'4 |
  a'4.( b'8) a'4 |
  fis'2 fis'4 |
  g'2 e'4 |
  fis'2 d'8( e'8) |
  fis'4.( g'8) fis'4 |
  e'2 e'4 |
  e'4( fis'4) g'4 |
  fis'2 fis'4 |
  e'4( fis'4) g'4 |
  fis'2 a'4 |
  d''2 fis'4 |
  e'4.( fis'8) g'4 |
  d'2 cis'8( e'8) |
  d'2
  \bar "|."
}
songChords = \chordmode {
\time 3/4
\partial 4
  d4 |
  d2. |
  d2. |
  d2. |
  d2 b4:m |
  e2:m a4 |
  d2 g4 |
  d2. |
  a2. |
  a2. |
  d2. |
  a2. |
  d2. |
  b2.:m |
  e2.:m |
  d2 a4 |
  d2
}
leftHand = \fixed c {
\clef bass
\key d \major \time 3/4
\partial 4
  <a, d fis>4 |
  d,4 <a, d fis>2 |
  d,4 <a, d fis>2 |
  d,4 <a, d fis>2 |
  <a, d fis>2 <b, d fis>4 |
  <b, e g>2 <cis e a>4 |
  <d fis a>2 <b, d g>4 |
  d,4 <a, d fis>2 |
  a,4 <a, cis e>2 |
  a,4 <a, cis e>2 |
  d,4 <a, d fis>2 |
  a,4 <a, cis e>2 |
  d,4 <a, d fis>2 |
  b,4 <b, d fis>2 |
  e,4 <b, e g>2 |
  <a, d fis>2 <a, cis e>4 |
  d,4 <a, d fis>4
  \bar "|."
}
verseOne = \lyricmode {
  Det ki -- mer nu til ju -- le -- fest, det ki -- mer for den hø -- je gæst,
  som steg til la -- ve hyt -- ter ned med nyt -- års -- ga -- ver: fryd og fred.
}
\include "song-template-piano.ily"
