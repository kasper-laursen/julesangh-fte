\version "2.26.0"
% Forlæg: assets/scores/03-dejlig-himmel.png
music = \fixed c' {
  \numericTimeSignature \time 4/4
  c4 d e f | g4 c' g2 | a4. g8 f4 e | g4 g d2 \bar "||"
  d4. e8 f4 d | e4. f8 g4 e | \break
  d4. e8 f4 d | e4. f8 g4 e \bar "||"
  g4 c' g e | f4 d e2 \bar "||"
  g4 c' g e | f2 d | c1 | \bar "||"
}
songChords = \chordmode {
  c1 | c | f | g | g:7 | c |
  g:7 | c | c | g2:7 c | c1 | f2 g | c1 |
}
verseOne = \lyricmode {
  Dej -- lig er den him -- mel blå, lyst det er at se der -- på,
  hvor de gyld -- ne stjer -- ner blin -- ke, hvor de smi -- le, hvor de vin -- ke
  os fra jor -- den op til sig, os fra jor -- den op til sig.
}
\include "score.ily"
