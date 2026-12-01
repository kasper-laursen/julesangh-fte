\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "O, du dejlige grønne træ"
tempoMark = { \tempo "Roligt" 4 = 100 }
melody = \fixed c {
\key g \major \time 4/4
  d'4 b4 d'4 c'8 b8 |
  d'4 d'4 d'4 g'4 |
  d'4 b8 a8 g4 b4 |
  b2 a4 r4 |
  d'4 b4 d'4 c'8 b8 |
  d'4 d'4 d'4 g'4 |
  fis'4 e'8 e'8 d'4 cis'4 |
  e'2 d'4 r4 |
  e'4 c'4 e'4 g'8 e'8 |
  d'4 b4 d'4 g'4 |
  c'4 b8 b8 a4 g4 |
  b2 a4 r4 |
  d'4 b4 d'4 c'8 b8 |
  d'4 d'4 d'4 g'4 |
  d'4 b8 a8 g4 b4 |
  a2 g4 r4 |
  \bar "|."
}
songChords = \chordmode {
\time 4/4
  g2 g2:dim |
  a2:m d2 |
  g2 e2:m |
  a2:m d2 |
  g2 g2:dim |
  d4:7 a4:7 d2 |
  a4 b4:m fis4:7 a4:7 |
  d1 |
  c2 g2 |
  a2:m a2:7 |
  g2 d2 |
  g1 |
  g2 g2:dim |
  a2:m d2 |
  g2 e2:m |
  d2 g2
}
leftHand = \fixed c {
\clef bass
\key g \major \time 4/4
  <g, b, d>2 <g, bes, des>2 |
  <e, a, c>2 <fis, a, d>2 |
  <g, b, d>2 <g, b, e>2 |
  <a, c e>2 <fis, a, d>2 |
  <g, b, d>2 <g, bes, des>2 |
  <fis, c d>4 <g, a, cis>4 <fis, a, d>2 |
  <e, a, cis>4 <fis, b, d>4 <e, fis, ais,>4 <g, a, cis>4 |
  d,2 <fis, a, d>2 |
  <e, g, c>2 <d, g, b,>2 |
  <e, a, c>2 <g, a, cis>2 |
  <g, b, d>2 <fis, a, d>2 |
  g,2 <g, b, d>2 |
  <g, b, d>2 <g, bes, des>2 |
  <e, a, c>2 <fis, a, d>2 |
  <g, b, d>2 <g, b, e>2 |
  <fis, a, d>2 <g, b, d>2 |
  \bar "|."
}
verseOne = \lyricmode {
  O, du dej -- li -- ge, grøn -- ne træ, som strå -- ler til ju -- lens æ -- re!
  Stu -- en duf -- ter så grønt og godt, hvor kom -- mer du fra, du kæ -- re?
  Stod du skjult mel -- lem birk og bøg, hvor ek -- ko i sko -- ven run -- ger?
  Fik du tit af en ræv be -- søg, der le -- ged' med si -- ne un -- ger?
}
\include "song-template-piano.ily"
