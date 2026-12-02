\version "2.26.0"
% Forlæg: assets/scores/04-sikken.png
scoreStaffSize = #17
scorePaperWidth = #190
scoreSystemSpacing = #'((basic-distance . 11.5) (minimum-distance . 10) (padding . 2))
music = \fixed c' {
  \time 3/4 \key d \major
  d8[e] fis[a] g[e] | a4 fis d' | d8[e] fis[a] g[e] | fis4 e d | \break
  d8[e] fis[a] g[e] | a4 fis d' | cis'8[b] a[e] gis[e] | a4 e a, | \break
  g8[fis] e[b] a[g] | fis4 d' a | g8[fis] e[b] a[g] | fis4 d' a | \break
  fis8[a] g[fis] e[d] | g4 a b |
  a8[d'] fis[a] d[fis] | a4 e8.[fis16] d4 | \break
  \repeat volta 2 {
    d4 fis a | d'4 cis' b | a8[a] b[b] g[g] | fis4 g e |
  }
  d2. | \bar "|."
}
songChords = \chordmode {
  \semiGermanChords
  d2 a4:7 | d2. | d2 a4:7 | d2. | d2 a4:7 |
  d2. | a2 e4:7 | a2. | a:7 | d |
  a:7 | d | d:7 | g | d | a2:7 d4 |
  \repeat volta 2 { d2 a4 | b2:m g4 | d2 g4 | d2 a4 | }
  d2. |
}
verseOne = \lyricmode {
  Sik -- ken vold -- som træng -- sel og a -- larm, det er koldt, og man må gå sig varm.
  Lyg -- ten tæn -- des klok -- ken fi -- re alt, det skal væ -- re af -- ten med ge -- valt.
  Midt på ga -- den sæl -- ges træ'r og frugt, se bu -- tik -- ken, hvor den strå -- ler smukt!
  Va -- rer kan man få i tu -- sind -- vis, tænk dem ba -- re: un -- der ind -- købs -- \skip 1 pris.
  Pris, pris, pris, pris, pris, pris, tænk dem ba -- re: un -- der ind -- købs -- pris __ \skip 1
}
\include "score.ily"
