\version "2.26.0"
% Forlæg: assets/scores/11-jul-bud.png
music = \fixed c' {
  \time 6/8 \key d \major
  fis8[d fis] a4 fis8 | d4 e8 fis4 d8 |
  b4 b8 a8.[g16 fis8] | e4. a,4 a8 |
  fis8[d fis] a4 fis8 | d4 e8 fis4 a8 | \break
  e8.[fis16 e8] a8.[gis16 a8] | b4. a4 r8 |
  e8.[d16 e8] fis4 fis8 | g4 e8 fis4 d8 |
  g4 fis8 e8.[fis16 e8] | \break
  e4. a,4 a8 | a8[fis g] a4 fis8 | e8[g fis] e4 a8 |
  fis8[g b] a8.[g16 fis8] | fis4 e8 d4 r8 | \bar "||"
}
songChords = \chordmode {
  d2. | g4. d | g d | a2. | d | g4. d |
  a2. | e4. a | a:7 d | e4:m a8 d4. | g e |
  a2. | d | a | d4 g8 d4. | d4 a8 d4. |
}
verseOne = \lyricmode {
  Ju -- len har bragt vel -- sig -- net bud.
  Nu glæ -- des gam -- le og un -- ge:
  Hvad eng -- le -- ne sang i ver -- den ud,
  nu al -- le små børn __ \skip 1 skal sjun -- ge.
  Gre -- nen fra li -- vets træ står skønt
  med lys som fug -- le på kvis -- te.
  Det barn, som sig glæ -- der fromt __ \skip 1 og kønt,
  skal al -- drig den glæ -- \skip 1 de mi -- ste __ \skip 1
}
\include "score.ily"
