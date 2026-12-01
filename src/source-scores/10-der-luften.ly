\version "2.26.0"
% Forlæg: assets/scores/10-der-luften.png
music = \fixed c' {
  \time 6/8 \key f \major \partial 8 c16[c] |
  a8.[g16 f8] f[c f] | g8.[f16 g8] a4 c8 |
  a8.[g16 f8] f[c f] | g8.[f16 e8] f4 f16[f] | \break
  g8.[f16 g8] a[f a] | bes8.[a16 g8] c'[a c'] |
  d'4. c'4 a8 | g4.~ g4 c8 | \break
  d8.[e16 f8] c[f a] | c'4. a4 f8 |
  a4. g4 e8 | f4.~ f4 \bar "|."
}
songChords = \chordmode {
  \semiGermanChords
  s8 |
  f2. | c4.:7 f | f2. | c4.:7 f |
  c4.:7 f | c:7 f | bes f | g:m7 c:7 |
  bes f/a | c/g f4 b8:dim |
  f4./c c:7 | f4. s4
}
verseOne = \lyricmode {
  \override LyricText.font-size = #-1.5
  \override LyricHyphen.minimum-distance = #0.45
  \set ignoreMelismata = ##t
  Der er
  no -- get i luf -- ten, jeg ved ik -- ke hvad, som
  for -- år, skønt sko -- ven har mis -- tet hvert blad. Der er
  no -- get i luf -- ten, som ro -- ser -- nes duf -- ten, som
  fug -- le -- nes fryd, \skip 1 skønt
  ro -- sen er fal -- met, og fug -- len er
  dra -- get mod syd. \skip 1
}
\include "score.ily"
