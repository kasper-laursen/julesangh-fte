\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-szzrenbanjomus, revision 18.12.2021.
scoreStaffSize = #18
scorePaperWidth = #190
scoreSystemSpacing = #'((basic-distance . 12.5) (minimum-distance . 11) (padding . 2.5))
music = \fixed c' {
  \key a \major \time 2/4
  \set Score.tempoHideNote = ##t \tempo 4 = 120
  \repeat volta 2 {
    \tuplet 3/2 { e8[e e] } e8.[cis16] | fis8.[gis16] fis4 |
    \tuplet 3/2 { e8[e e] } e8.[cis16] | fis4. r8 |
    e8.[e16] e8.[e16] | fis8.[fis16] fis8.[fis16] | \break
    gis8.[a16] gis8.[fis16] | e4. r8 |
    \tuplet 3/2 { fis8[fis fis] } fis8.[d16] | gis8.[a16] gis4 |
    \tuplet 3/2 { fis8[fis fis] } fis8.[d16] | gis4. r8 | \break
    fis8.[fis16] fis8.[fis16] | gis8.[a16] gis8.[fis16] |
    e8.[fis16] e8.[fis16] | e4 r8 e8 |
    a8.[a16] a8.[a16] | a8.[e16] fis8.[g!16] | \break
    g!8.[fis16] fis8.[f!16] | fis4 r8 fis8 |
    b8.[b16] b8.[b16] | b8.[fis16] gis8.[a16] |
    gis8.[gis16] a8.[ais16] | b4. r8 | \break
    \tuplet 3/2 { e8[e e] } e8.[cis16] | fis8.[gis16] fis4 |
    \tuplet 3/2 { e8[e e] } e8.[cis16] | gis4. r8 |
    fis8.[f!16] fis!8.[g!16] | gis4 e |
    \alternative {
      \volta 1 { a2 | R2 | \break }
      \volta 2 {
        a8.^\markup \italic "Sidste gang" [a16] gis8.[a16] | gis8 fis4. |
        fis8.[f!16] fis!8.[g!16] | gis4 e | a2 | R2 | \bar "|."
      }
    }
  }
}
songChords = \chordmode {
  \semiGermanChords
  \repeat volta 2 {
    a2 fis:m a fis:m a a:dim e:7 s |
    b:m e:7 b:m e:7 b:m e:7 a e:7 |
    a s d s b:7 s e:7 s |
    a fis:m a fis:7 b:7 e:7 |
    \alternative {
      \volta 1 { a2 s }
      \volta 2 { a2 fis:7 b:7 e:7 a s }
    }
  }
}
verseOne = \lyricmode {
  Skil -- le -- ma -- din -- ke din -- ke -- du,
  ski -- le -- ma -- din -- ke -- du
  Hør på Sø -- ren Ban -- jo -- mus han spil -- ler nem -- lig nu
  Skil -- le -- ma -- din -- ke din -- ke -- du,
  ski -- le -- ma -- din -- ke -- du
  Kom og syng og dans med os det syn's vi at I sku' Vi
  Glæ -- der os til ju -- le -- af -- ten, så bli'r træ -- et tændt
  og vi får fi -- ne ju -- le -- ga -- ver, ih hvor er vi spændt
  Skil -- le -- ma -- din -- ke din -- ke -- du,
  ski -- le -- ma -- din -- ke du
  bar' det alt -- så snart var Jul
}
\include "score.ily"
