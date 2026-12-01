\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "En rose så jeg skyde"
tempoMark = { \tempo "Roligt" 4 = 80 }
melody = \fixed c {
\key d \major \time 2/4
  a'2 |
\time 4/4
  a'4 a'4 b'4 a'4 |
\time 6/4
  a'2 fis'2 g'2 |
  fis'4 e'4 e'4( d'2) cis'4 |
\time 4/4
  d'2 a'2 |
  a'4 a'4 b'4 a'4 |
\time 6/4
  a'2 fis'2 g'2 |
  fis'4 e'4 e'4( d'2) cis'4 |
\time 4/4
  d'2 r4 fis'4 |
  e'4 cis'4 d'4 b4 |
  a2 r4 a'4 |
  a'4 a'4 b'4 a'4 |
\time 6/4
  a'2 fis'2 g'2 |
  fis'4 e'4 e'4( d'2) cis'4 |
\time 4/4
  d'1 |
  \bar "|."
}
songChords = \chordmode {
\time 2/4
  d2 |
\time 4/4
  d4 a4 g4 d4 |
\time 6/4
  a2 b2:m g2 |
  b2:m e2.:m a4 |
\time 4/4
  d1 |
  d4 a4 g4 d4 |
\time 6/4
  a2 b2:m g2 |
  b2:m e2.:m a4 |
\time 4/4
  d1 |
  a1 |
  a2. d4 |
  d4 a4 g4 d4 |
\time 6/4
  a2 b2:m g2 |
  b2:m e2.:m a4 |
\time 4/4
  d1
}
leftHand = \fixed c {
\clef bass
\key d \major \time 2/4
  d,4 <a, d fis>4 |
\time 4/4
  <a, d fis>4 <a, cis e>4 <g, b, d>4 <fis, a, d>4 |
\time 6/4
  <e, a, cis>2 <fis, b, d>2 <g, b, d>2 |
  <fis, b, d>2 <g, b, e>2. <a, cis e>4 |
\time 4/4
  d,2 <a, d fis>2 |
  <a, d fis>4 <a, cis e>4 <g, b, d>4 <fis, a, d>4 |
\time 6/4
  <e, a, cis>2 <fis, b, d>2 <g, b, d>2 |
  <fis, b, d>2 <g, b, e>2. <a, cis e>4 |
\time 4/4
  d,2 <a, d fis>2 |
  a,2 <a, cis e>2 |
  <a, cis e>2. <a, d fis>4 |
  <a, d fis>4 <a, cis e>4 <g, b, d>4 <fis, a, d>4 |
\time 6/4
  <e, a, cis>2 <fis, b, d>2 <g, b, d>2 |
  <fis, b, d>2 <g, b, e>2. <a, cis e>4 |
\time 4/4
  d,2 <a, d fis>2 |
  \bar "|."
}
verseOne = \lyricmode {
  En ro -- se så jeg sky -- de op af den fros -- ne jord.
  Alt som os for -- dum spå -- de pro -- fe -- tens trø -- ste -- ord.
  Den ro -- se spi -- red frem midt i den kol -- de vin -- ter
  om nat ved Bet -- le -- hem.
}
\include "song-template-piano.ily"
