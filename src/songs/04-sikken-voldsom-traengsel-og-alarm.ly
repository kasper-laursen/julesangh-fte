\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "Sikken voldsom trængsel og alarm"
tempoMark = { \tempo "Let vals" 4 = 144 }
melody = \fixed c {
\key f \major \time 3/4
  f'8 g'8 a'8 c''8 bes'8 g'8 |
  c''4 a'4 f''4 |
  f'8 g'8 a'8 c''8 bes'8 g'8 |
  a'4 g'4 f'4 |
  f'8 g'8 a'8 c''8 bes'8 g'8 |
  c''4 a'4 f''4 |
  e''8 d''8 c''8 g'8 b'8 g'8 |
  c''4 g'4 c'4 |
  bes'8 a'8 g'8 d''8 c''8 bes'8 |
  a'4 f''4 c''4 |
  bes'8 a'8 g'8 d''8 c''8 bes'8 |
  a'4 f''4 c''4 |
  a'8 c''8 bes'8 a'8 g'8 f'8 |
  bes'4 c''4 d''4 |
  c''8 f''8 a'8 c''8 f'8 a'8 |
  c''4 g'8 a'8( f'4) |
  f'4 a'4 c''4 |
  f''4 e''4 d''4 |
  c''8 c''8 d''8 d''8 bes'8 bes'8 |
  a'4 bes'4 g'4 |
  f'4 a'4 c''4 |
  f''4 e''4 d''4 |
  c''8 c''8 d''8 d''8 bes'8 bes'8 |
  a'4 bes'4 g'4( |
  f'2.) |
  \bar "|."
}
songChords = \chordmode {
\time 3/4
  f4. c4.:7 |
  f2. |
  f4. c4.:7 |
  f4 c4:7 f4 |
  f4. c4.:7 |
  a4:m d2:m |
  c2. |
  g4:7 c2:7 |
  c2.:7 |
  f2. |
  c2.:7 |
  f2. |
  f4. f4.:7 |
  bes4 c4:7 bes4 |
  f2. |
  c4:7 f2 |
  f4 a4:m f4 |
  d4:m a4:m bes4 |
  f4 bes2 |
  g4:m c2:7 |
  f4 a4:m f4 |
  d4:m a4:m bes4 |
  f4 bes2 |
  g4:m c2:7 |
  f2.
}
leftHand = \fixed c {
\clef bass
\key f \major \time 3/4
  <a, c f>4. <bes, c e>4. |
  f,4 <a, c f>2 |
  <a, c f>4. <bes, c e>4. |
  <a, c f>4 <bes, c e>4 <a, c f>4 |
  <a, c f>4. <bes, c e>4. |
  <a, c e>4 <a, d f>2 |
  c,4 <g, c e>2 |
  <b, f g>4 <bes, c e>2 |
  c,4 <bes, c e>2 |
  f,4 <a, c f>2 |
  c,4 <bes, c e>2 |
  f,4 <a, c f>2 |
  <a, c f>4. <a, ees f>4. |
  <bes, d f>4 <bes, c e>4 <bes, d f>4 |
  f,4 <a, c f>2 |
  <bes, c e>4 <a, c f>2 |
  <a, c f>4 <a, c e>4 <a, c f>4 |
  <a, d f>4 <a, c e>4 <bes, d f>4 |
  <a, c f>4 <bes, d f>2 |
  <bes, d g>4 <bes, c e>2 |
  <a, c f>4 <a, c e>4 <a, c f>4 |
  <a, d f>4 <a, c e>4 <bes, d f>4 |
  <a, c f>4 <bes, d f>2 |
  <bes, d g>4 <bes, c e>2 |
  f,4 <a, c f>2 |
  \bar "|."
}
verseOne = \lyricmode {
  Sik -- ken vold -- som træng -- sel og a -- larm, det er koldt, og man må gå sig varm.
  Lyg -- ten tæn -- des klok -- ken fi -- re alt, det skal væ -- re af -- ten med ge -- valt.
  Midt på ga -- den sæl -- ges træ'r og frugt, se bu -- tik -- ken, hvor den strå -- ler smukt!
  Va -- rer kan man få i tu -- sind -- vis, tænk dem ba -- re: un -- der ind -- købs -- pris.
  Pris, pris, pris, pris, pris, pris, tænk dem ba -- re: un -- der ind -- købs -- pris.
  Pris, pris, pris, pris, pris, pris, tænk dem ba -- re: un -- der ind -- købs -- pris.
}
\include "song-template-piano.ily"
