\version "2.26.0"
% Forlæg: assets/scores/09-det-kimer.png
music = \fixed c' {
  \time 6/4 \partial 4 e4 \bar "||"
  e2 e4 c2 e4 | g4. a8 g4 e2 e4 | f2 d4 e2 c8[d] | \break
  e4. f8 e4 d2 d4 | d4 e f e2 e4 | d4 e f e2 g4 |
  c'2 e4 d4. e8 f4 | c2 b,8[d] c2 r4 | \bar "|."
}
songChords = \chordmode {
  s4
  c1. | g2. c2 a4:m | d2:m g4 c2 d4:7 |
  c2. g | g c | g c | a:m d:m | c2 g4:7 c2. |
}
verseOne = \lyricmode {
  Det ki -- mer nu til ju -- \skip 1 le -- fest,
  det ki -- mer for den __ \skip 1 hø -- \skip 1 je gæst,
  som steg __ \skip 1 til la -- ve hyt -- \skip 1 ter ned
  med nyt -- års -- ga -- \skip 1 ver: fryd og __ \skip 1 fred.
}
\include "score.ily"
