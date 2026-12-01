\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Højt fra træets grønne top"
tempoMark = { \tempo "Lystigt, ikke for hurtigt" 4 = 80 }
melody = \fixed c {
\key f \major \time 4/4
  a'8 c''8 bes'8 g'8 a'8 f''8 c''4 |
  d''8 c''8 a'8 f'8 g'4 a'4 |
  g'8 c''8 e''8 g'8 g'8. f'16 e'4 |
  e'8 g'8 c''8 e'8 d'4 c'4 |
  d'8 e'8 f'8 a'8 c''8. bes'16 a'4 |
  g'8 a'8 bes'8 d''8 f''8. ees''16 d''4 |
  c''8 f''8 d''8 bes'8 g'4 a'4 |
  bes'8 d''8 bes'8 g'8 e'4 f'4 |
  \bar "|."
}
songChords = \chordmode {
\time 4/4
  f1 |
  c2:7 f2 |
  c1:7 |
  c2:7 f2 |
  f1 |
  bes2 f2 |
  c1:7 |
  c2:7 f2
}
leftHand = \fixed c {
\clef bass
\key f \major \time 4/4
  f,2 <a, c f>2 |
  <bes, c e>2 <a, c f>2 |
  c,2 <bes, c e>2 |
  <bes, c e>2 <a, c f>2 |
  f,2 <a, c f>2 |
  <bes, d f>2 <a, c f>2 |
  c,2 <bes, c e>2 |
  <bes, c e>2 <a, c f>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Højt fra træ -- ets grøn -- ne top strå -- ler ju -- le -- glan -- sen;
  spil -- le -- mand, spil lys -- tigt op, nu be -- gyn -- der dan -- sen.
  Læg nu smukt din hånd i min, ik -- ke rør' ved den ro -- sin!
  Først skal træ -- et vi -- ses, si -- den skal det spi -- ses.
}
\include "song-template-piano.ily"
