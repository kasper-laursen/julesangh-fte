\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-juletrzet, revision 22.12.2021.
music = \fixed c' {
  \numericTimeSignature \time 4/4
  \set Score.tempoHideNote = ##t \tempo 4 = 120
  g4 g f e | d e c r | a, b, c g, | d g, e r | \break
  e f e d | c e d r | g a g fis | e fis g r | \break
  c' c' a c' | g f e r | a g f e | d e c r | \bar "|."
}
songChords = \chordmode {
  c2 f | g:7 c | f c | g c |
  a:m e | a:m d | g d:dim | a4:m d:7 g2 |
  c2 f | g4 d:dim a2:m | a:m e:m | g:7 c |
}
verseOne = \lyricmode {
  Ju -- le -- træ -- et med sin pynt ven -- ter på, vi får be -- gyndt.
  Al -- drig har det vær't så grønt, al -- drig har det vær't så kønt.
  Og fra sel -- ve him -- len gled vist den sto -- re stjer -- ne ned.
}
\include "score.ily"
