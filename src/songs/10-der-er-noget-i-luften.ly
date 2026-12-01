\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Der er noget i luften"
tempoMark = { \tempo "Vuggende" 4. = 58 }
melody = \fixed c {
\key f \major \time 6/8
\partial 4
  r8 c'16 c'16 |
  f'8. e'16 d'8 d'8 c'8 e'8 |
  g'8. f'16 g'8 a'4 c'8 |
  f'8. e'16 d'8 d'8 c'8 e'8 |
  g'8. f'16 e'8 f'4 f'16 f'16 |
  g'8. f'16 g'8 a'8 f'8 a'8 |
  bes'8. a'16 g'8 c''8 a'8 c''8 |
  d''4. c''4 a'8 |
  g'2~ g'8 c'8 |
  f'8. g'16 a'8 c'8 f'8 a'8 |
  c''4. a'4 f'8 |
  g'4. f'4 c'8 |
  f'2~ f'8 r8 |
  \bar "|."
}
songChords = \chordmode {
\time 6/8
\partial 4
  f4 |
  f2. |
  c4.:7 f4. |
  f2. |
  c4.:7 f4. |
  c4.:7 f4. |
  c4.:7 f4. |
  bes4. f4. |
  c2.:7 |
  bes4. f4. |
  c4. f8 bes4 |
  f4. c4.:7 |
  f2.
}
leftHand = \fixed c {
\clef bass
\key f \major \time 6/8
\partial 4
  <a, c f>4 |
  f,4. <a, c f>4. |
  <bes, c e>4. <a, c f>4. |
  f,4. <a, c f>4. |
  <bes, c e>4. <a, c f>4. |
  <bes, c e>4. <a, c f>4. |
  <bes, c e>4. <a, c f>4. |
  <bes, d f>4. <a, c f>4. |
  c,4. <bes, c e>4. |
  <bes, d f>4. <a, c f>4. |
  <g, c e>4. <a, c f>8 <bes, d f>4 |
  <a, c f>4. <bes, c e>4. |
  f,4. <a, c f>4. |
  \bar "|."
}
verseOne = \lyricmode {
  Der er no -- get i luf -- ten, jeg ved ik -- ke hvad,
  som for -- år, skønt sko -- ven har mi -- stet hvert blad.
  Der er no -- get i luf -- ten, som ro -- ser -- nes duf -- ten,
  som fug -- le -- nes fryd, skønt ro -- sen er fal -- met,
  og fug -- len er dra -- get mod syd.
}
\include "song-template-piano.ily"
