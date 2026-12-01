\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Nu er det jul igen"
tempoMark = { \tempo "Rask" 4 = 180 }
melody = \fixed c {
\key g \major \time 3/4
  g'4 g'4 g'4 |
  d'4 b4 d'4 |
  g'4 g'4 g'4 |
  d'4 b4 d'4 |
  g'4 fis'4 g'4 |
  a'4 b'4 c''4 |
  d''2 d''4~ |
  d''4 r2 |
  c''4 c''4 e''4 |
  c''4 c''2 |
  b'4 b'4 d''4 |
  b'4 b'4 b'4 |
  a'4 b'4 c''4 |
  a'4 g'4 fis'4 |
\time 4/4
  a'2 g'2 |
  \bar "|."
}
songChords = \chordmode {
\time 3/4
  g2. |
  d2. |
  g2. |
  d2. |
  g2. |
  c2. |
  d2. |
  d2. |
  c2. |
  c2. |
  g2. |
  e2.:m |
  a2.:m |
  d2.:7 |
\time 4/4
  g1
}
leftHand = \fixed c {
\clef bass
\key g \major \time 3/4
  g,4 <b, d g>2 |
  d,4 <a, d fis>2 |
  g,4 <b, d g>2 |
  d,4 <a, d fis>2 |
  g,4 <b, d g>2 |
  c,4 <c e g>2 |
  d,4 <a, d fis>2 |
  d,4 <a, d fis>2 |
  c,4 <c e g>2 |
  c,4 <c e g>2 |
  g,4 <b, d g>2 |
  e,4 <b, e g>2 |
  a,4 <c e a>2 |
  d,4 <c d fis>2 |
\time 4/4
  g,2 <b, d g>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Nu' det jul i -- gen, og nu' det jul i -- gen, og ju -- len va -- rer li' til på -- ske.
  Nej, det' ik -- ke sandt, nej, det' ik -- ke sandt, for ind i -- mel -- lem kom -- mer fa -- sten.
}
\include "song-template-piano.ily"
