\version "2.26.0"
% Forlæg: Nodetjenesten (Dansk Sang), 15215-M.
music = \fixed c' {
  \time 4/4
  g4 e g f8[e] | g4 g g c' | g4 e8[d] c4 e | e2 d4 r | \break
  g4 e g f8[e] | g4 g g c' | b4 a8[a] g4 fis | a2 g4 r | \break
  a4 f a c'8[a] | g4 e g c' | f4 e8[e] d4 c | e2 d4 r | \break
  g4 e g f8[e] | g4 g g c' | g4 e8[d] c4 e | d2 c4 r | \bar "|."
}
songChords = \chordmode {
  \set chordNoteNamer = #(lambda (pitch ignored) ((chord-name:markup 'english) pitch #t))
  c1 | c | c2/e c | c/g g |
  c1 | c2. a4:m | g/b c:6 g/d d | d2:7 g |
  f1 | c/e | g4/b c f:6 fis:dim | c2/g g |
  c/e c | c4/e g:7/d c f | c2/e c | g:7 c |
}
verseOne = \lyricmode {
  "O," du dej -- li -- "ge," grøn -- ne "træ," som strå -- ler til ju -- lens æ -- "re!"
  Stu -- en duf -- ter så grønt og "godt," hvor kom -- mer du "fra," du kæ -- "re?"
  Stod du skjult mel -- lem birk og "bøg." hvor ek -- ko i sko -- ven run -- "ger?"
  Fik du tit af en ræv be -- søg der le -- "ged'" med si -- ne un -- "ger?"
}
\include "score.ily"
