\version "2.26.0"
% Forlæg: assets/scores/05-loftet.png
music = \fixed c' {
  \time 2/2 \key d \major \partial 4 a,4 |
  d8.[cis16 d8. e16] fis8.[e16 fis8. g16] |
  b4 a a4. fis8 | a4 g g4. e8 | g4 fis fis4. a,8 | \break
  d8.[cis16 d8. e16] fis8.[e16 fis8. g16] |
  b4 a a4. fis8 | a4 g g8.[g16 cis8. cis16] | d4 fis d d |
  \bar "||" \key g \major \break
  b8.[a16 g8. fis16] a8.[g16 fis8. e16] |
  d2 b,4 d8[d] | c2 a,4 e8[e] | d2 b,4 d | \break
  b8.[a16 g8. fis16] a8.[g16 fis8. e16] |
  d2 b,4 d8[d] | e4 a g8[fis e fis] | g2 r2 | \bar "|."
}
songChords = \chordmode {
  s4 |
  d1 | d | a:7 | d | d | d | a:7 | d |
  g2 c | g1 | d:7 | g |
  g2 c | g1 | a2:m d:7 | g1 |
}
verseOne = \lyricmode {
  På lof -- tet sid -- der nis -- sen med sin ju -- le -- grød,
  sin ju -- le -- grød, så god og sød,
  han nik -- ker, og han spi -- ser, og han er så glad
  for ju -- le -- grød __ \skip 1 er __ \skip 1 hans bed -- ste mad.
  Men rundt om -- kring står al -- le de små rot -- ter,
  og de skot -- ter, og de skot -- ter:
  "\"Vi" vil så ger -- ne ha' lidt ju -- le -- god -- "ter,\""
  og‿de dan -- ser, dan -- ser rundt i ring.
}
\include "score.ily"
