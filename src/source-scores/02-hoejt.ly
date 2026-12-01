\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-hzzjtfratrzetsgrzznnetop, revision 24.12.2017.
music = \fixed c' {
  \numericTimeSignature \time 4/4
  \set Score.tempoHideNote = ##t \tempo 4 = 100
  e8[g] f[d] e[c'] g4 |
  a8.[g16] e8[c] d4 e | \break
  d8[g] b[d] d8.[c16] b,4 |
  b,8[d] g[b,] a,4 g, | \break
  a,8[b,] c[e] g8.[f16] e4 |
  d8[e] f[a] c'8.[bes16] a4 | \break
  g8[c'] a[f] d4 e |
  f8[a] f[d] b,4 c | \bar "|."
}
songChords = \chordmode {
  c4 g c2 | f4 c g c |
  g2 d4 g | g2 d4 g |
  f4 c g2 | c4:7 f c:7 f |
  c4 f g c | f2 g4 c |
}
verseOne = \lyricmode {
  Højt fra træ -- ets grøn -- ne top strå -- ler ju -- le -- glan -- sen
  spil -- le -- mand, spil lys -- tigt op nu be -- gyn -- der dan -- sen.
  Læg nu smukt din hånd i min ik -- ke rør' ved den ro -- sin!
  Først skal træ -- et vi -- ses si -- den skal det spi -- ses.
}
\include "score.ily"
