\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-gladejul, revision 19.12.2021.
music = \fixed c' {
  \time 3/4 \key a \major
  \set Score.tempoHideNote = ##t
  \tempo 4 = 120
  e4. fis8 e4 | cis2. | e4. fis8 e4 | cis2. |
  b2 b4 | gis2 gis4 | a2 a4 | e2. | \break
  fis2 fis4 | a4. gis8 fis4 | e4. fis8 e4 | cis2. |
  fis2 fis4 | a4. gis8 fis4 | e4. fis8 e4 | cis2. | \break
  b4. b8 b4 | d'4 b gis | a2. | cis'2. |
  a4. e8 cis4 | e4 d b, | a,2. | \bar "|."
}
songChords = \chordmode {
  a2. | s2.*3 | e2.:7 | s2. | a2. | s2. |
  d2. | s2. | a2. | s2. | d2. | s2. | a2. | s2. |
  e2.:7 | s2. | a2. | s2.*2 | e2.:7 | a2. |
}
verseOne = \lyricmode {
  Gla -- de jul, __ \skip 1 dej -- li -- ge jul, eng -- le da -- ler ned i skjul!
  Hid de fly -- ver med pa -- ra -- dis -- grønt,
  hvor de ser, __ \skip 1 hvad for Gud er kønt,
  løn -- lig i -- blandt os de går, __ \skip 1
  løn -- lig i -- blandt os de går!
}
\include "score.ily"
