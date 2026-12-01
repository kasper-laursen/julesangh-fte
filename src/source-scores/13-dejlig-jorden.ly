\version "2.26.0"
% Forlæg: assets/scores/13-dejlig-jorden.png
music = \fixed c' {
  \numericTimeSignature \time 4/4
  c2 c4 c | d4 b, c2 | e4 e e e | f4 d e2 | g2 c'4 a | \break
  g2 f4 e | f2 e | d1 | g2 a4 g | g4 e f2 | \break
  f2 g4 f | f4 d e e | e4 e g f | e2 d | c1 | \bar "|."
}
songChords = \chordmode {
  c2 a:m | d4:m g c2 | c2 a:m | d4:m g c2 | c2 f |
  c2 g4:7 c | d2:m a:m6 | g1 | a:7 | d:m |
  g:7 | c | a2:m c4 d:m | c2 g:7 | c1 |
}
verseOne = \lyricmode {
  Dej -- lig er jor -- \skip 1 den,
  præg -- tig er Guds him -- \skip 1 mel,
  skøn er sjæ -- \skip 1 le -- nes pil -- grims -- gang!
  Gen -- nem de fag -- \skip 1 re
  ri -- ger på jor -- \skip 1 den
  gå vi til pa -- ra -- dis med sang!
}
\include "score.ily"
