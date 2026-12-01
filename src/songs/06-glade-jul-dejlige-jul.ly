\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Glade jul, dejlige jul"
tempoMark = { \tempo "Roligt" 4. = 50 }
melody = \fixed c {
\key c \major \time 6/8
  g'8. a'16 g'8( e'4.) |
  g'8. a'16 g'8 e'4. |
  d''4 d''8 b'4 b'8 |
  c''4 c''8 g'4. |
  a'4 a'8 c''8. b'16 a'8 |
  g'8. a'16 g'8 e'4. |
  a'4 a'8 c''8.( b'16) a'8 |
  g'8. a'16 g'8 e'4. |
  d''8. d''16 d''8 f''8 d''8 b'8 |
  c''4.( e''4.) |
  c''8. g'16 e'8 g'8 f'8 d'8 |
  c'4. r4. |
  \bar "|."
}
songChords = \chordmode {
\time 6/8
  c2. |
  c2. |
  g2.:7 |
  c2. |
  f2. |
  c2. |
  f2. |
  c2. |
  g2.:7 |
  c2. |
  g2.:7 |
  c2.
}
leftHand = \fixed c {
\clef bass
\key c \major \time 6/8
  c,4. <g, c e>4. |
  c,4. <g, c e>4. |
  g,4. <b, f g>4. |
  c,4. <c e g>4. |
  f,4. <c f a>4. |
  c,4. <c e g>4. |
  f,4. <c f a>4. |
  c,4. <c e g>4. |
  g,4. <b, f g>4. |
  c,4. <c e g>4. |
  g,4. <b, f g>4. |
  c,4. <c e g>4. |
  \bar "|."
}
verseOne = \lyricmode {
  Gla -- de jul, dej -- li -- ge jul, eng -- le da -- ler ned i skjul!
  Hid de fly -- ver med pa -- ra -- dis -- grønt, hvor de ser, hvad for Gud er kønt,
  løn -- lig i -- blandt os de går, løn -- lig i -- blandt os de går!
}
\include "song-template-piano.ily"
