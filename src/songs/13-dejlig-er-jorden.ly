\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Dejlig er jorden"
tempoMark = { \tempo "Højtideligt" 4 = 84 }
melody = \fixed c {
\key d \major \time 4/4
  d'2 d'4 d'4 |
  e'4( cis'4) d'2 |
  fis'4 fis'4 fis'4 fis'4 |
  g'4( e'4) fis'2 |
  a'2 d''4 b'4( |
  a'2) g'4 fis'4 |
  g'2 fis'2 |
  e'2. r4 |
  a'2 b'4 a'4 |
  a'4( fis'4) g'2 |
  g'2 a'4 g'4 |
  g'4( e'4) fis'4 fis'4 |
  fis'4 fis'4 a'4 g'4 |
  fis'2 e'2 |
  d'1 |
  \bar "|."
}
songChords = \chordmode {
\time 4/4
  d1 |
  e4:m a4:7 d2 |
  d1 |
  g4 a4:7 d2 |
  d2 g2 |
  d2 a4:7 d4 |
  e2:m b2:m |
  a1:7 |
  b1:7 |
  e4:m a4:7 d2 |
  a1:7 |
  d1 |
  b2:m d4 g4 |
  d2 a2:7 |
  d1
}
leftHand = \fixed c {
\clef bass
\key d \major \time 4/4
  d,2 <a, d fis>2 |
  <b, e g>4 <cis g a>4 <d fis a>2 |
  d,2 <d fis a>2 |
  <b, d g>4 <cis g a>4 <d fis a>2 |
  <d fis a>2 <b, d g>2 |
  <a, d fis>2 <cis g a>4 <d fis a>4 |
  <b, e g>2 <b, d fis>2 |
  a,2 <cis g a>2 |
  b,2 <a, b, dis>2 |
  <g, b, e>4 <g, a, cis>4 <fis, a, d>2 |
  a,2 <g, a, cis>2 |
  d,2 <fis, a, d>2 |
  <fis, b, d>2 <fis, a, d>4 <g, b, d>4 |
  <fis, a, d>2 <g, a, cis>2 |
  d,2 <fis, a, d>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Dej -- lig er jor -- den, præg -- tig er Guds him -- mel,
  skøn er sjæ -- le -- nes pil -- grims -- gang!
  Gen -- nem de fag -- re ri -- ger på jor -- den gå vi til pa -- ra -- dis med sang!
}
\include "song-template-piano.ily"
