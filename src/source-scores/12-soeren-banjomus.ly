\version "2.26.0"
% Forlæg: Folkets Hus Spillefolk, xx-szzrenbanjomus, revision 18.12.2021.
music = \fixed c' {
  \key a \major \time 2/4
  \set Score.tempoHideNote = ##t \tempo 4 = 120
  \repeat volta 2 {
    \tuplet 3/2 { e8[e e] } e8.[cis16] | fis8.[gis16] fis4 |
    \tuplet 3/2 { e8[e e] } e8.[cis16] | fis4. r8 |
    e8.[e16] e8.[e16] | fis8.[fis16] fis8.[fis16] |
    gis8.[a16] gis8.[fis16] | e4. r8 | \break
    \tuplet 3/2 { fis8[fis fis] } fis8.[d16] | gis8.[a16] gis4 |
    \tuplet 3/2 { fis8[fis fis] } fis8.[d16] | gis4. r8 |
    fis8.[fis16] fis8.[fis16] | gis8.[a16] gis8.[fis16] |
    e8.[fis16] e8.[fis16] | e4 r8 e8 | \break
    a8.[a16] a8.[a16] | a8.[e16] fis8.[g!16] |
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
  \override LyricText.font-size = #-2
  % An undertie groups two fast syllables on one written note.
  På lof -- tet sid -- der nis -- sen, ham, I ved, der er så sød
  Han er så mæt, for‿han har spist et stort fad ju -- le -- grød
  Nu sid -- der han i sto -- len, og han snor -- ker som en bjørn
  Og drøm -- mer om‿de ga -- ver han skal gi' til by -- ens børn
  Og Lu -- ri -- fax, hans kat, der el -- lers al -- tid er så fræk
  Den drøm -- mer sødt om rø -- get sild med flø -- de -- o -- ver -- træk
  Så pus -- ler det og plud -- se -- lig fra mu -- se -- hul -- let klang
  En‿mun -- ter lil -- le ban -- jo -- sang
}
\include "score.ily"
