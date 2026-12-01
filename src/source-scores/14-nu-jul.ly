\version "2.26.0"
% Forlæg: assets/scores/14-nu-jul.png
music = \fixed c' {
  \time 3/4 \key f \major \bar ".|:"
  \repeat volta 2 {
    f8[f] f[c] a,[c] | f[f] f[c] a,[c] |
    f[f] f[g] a[bes] | c'4 c'2 |
  }
  \break
  \repeat volta 2 {
    bes8[bes] d'[bes] bes4 |
    a8[a] c'[a] a[a] | g[a] bes[g] f[e] | g4 f r |
  }
}
songChords = \chordmode {
  \repeat volta 2 { f2. | f | f | f | }
  \repeat volta 2 { bes2. | f | c:7 | f | }
}
verseOne = \lyricmode {
  Nu' det jul i -- gen og nu' det jul i -- gen
  og ju -- len va -- rer li' til på -- ske.
  Nej det' ik -- ke sandt, nej det ik -- ke sandt,
  for ind i -- mel -- lem kom -- mer fa -- sten.
}
\include "score.ily"
