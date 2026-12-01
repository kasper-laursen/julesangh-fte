\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-enroseszzzjegskyde, revision 19.12.2021.
music = \fixed c' {
  \key d \major \time 2/2 \tempo 4 = 80 \partial 2
  a2 | a4 a b a |
  \time 3/2 a2 fis g | fis4 e e( d2) cis4 |
  % The source splits this cut-time bar across the system break.
  \time 2/2 d2 \bar "|" \break a2 |
  a4 a b a |
  \time 3/2 a2 fis g | fis4 e e( d2) cis4 |
  \time 2/2 d2 r4 \bar "" \break fis |
  e4 cis d b, | a,2 r4 a | a4 a b a |
  \time 3/2 a2 fis g | fis4 e e( d2) cis4 |
  \set Timing.measureLength = #1
  d1 | \bar "|."
}
sourceHarmony = \fixed c' {
  \key d \major
  fis2 | fis4 e g fis |
  cis2 d b, | d4 b, b,4. a,8 b,4 a, |
  a,2 fis2 |
  fis4 e g fis |
  cis2 d b, | d4 b, b,4. a,8 b,4 a, |
  a,2 r4 d |
  b,4 a, a, gis, | a,8[b, cis d] e4 fis | fis e g fis |
  cis2 d b, | d4 b,( cis4. d8 e4) e |
  a,1 |
}
songChords = \chordmode {
  \semiGermanChords
  d2 | s4 a g d |
  a2 b:m g | b2:m e2.:m a4 |
  d2 d2 |
  s4 a g d |
  a2 b:m g | b2:m e2.:m a4 |
  d1 |
  a2 d4 e | a2. d4 | s4 a g d |
  a2 b:m g | b2:m e2.:m a4 |
  d1 |
}
verseOne = \lyricmode {
  En ro -- se så jeg sky -- de op af den fros -- ne jord,
  alt som os for -- dum spå' -- de pro -- fe -- tens trø -- ste -- ord.
  Den ro -- se spi -- red frem midt i den kol -- de vin -- ter
  om nat ved Bet -- le -- hem.
}
\include "score.ily"
