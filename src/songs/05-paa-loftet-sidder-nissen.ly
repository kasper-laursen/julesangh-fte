\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "På loftet sidder nissen med sin julegrød"
tempoMark = { \tempo "Muntert" 4 = 156 }
melody = \fixed c {
\key d \major \time 4/4
\partial 4
  a4 |
  d'8 cis'8 d'8 e'8 fis'8 e'8 fis'8 g'8 |
  b'4 a'4 a'4. fis'8 |
  a'4 g'4 g'4 r8 e'8 |
  g'4 fis'4 fis'4. a8 |
  d'8 cis'8 d'8 e'8 fis'8 e'8 fis'8 g'8 |
  b'4 a'4 a'4. fis'8 |
  a'4 g'4 g'8 cis'8 cis'8 cis'8 |
  d'4 fis'4 d'4. d'8 |
\key g \major
  b'8 a'8 g'8 fis'8 a'8 g'8 fis'8 e'8 |
  d'2 b4 d'8 d'8 |
  c'2 a4 e'8 e'8 |
  d'2 b4 d'4 |
  b'8 a'8 g'8 fis'8 a'8 g'8 fis'8 e'8 |
  d'2 b4 d'8 d'8 |
  e'4 a'4 g'8 fis'8 e'8 fis'8 |
  g'2.
  \bar "|."
}
songChords = \chordmode {
\time 4/4
\partial 4
  a4:7 |
  d1 |
  d2 b2:m7 |
  e2:m7 a2:7 |
  d1 |
  d1 |
  d2 b2:m7 |
  e2:m7 a2:7 |
  d2. d4:7 |
  g2 c2 |
  g1 |
  d1:7 |
  g1 |
  g2 c2 |
  g1 |
  c2 d2:7 |
  g2.
}
leftHand = \fixed c {
\clef bass
\key d \major \time 4/4
\partial 4
  <g, a, cis>4 |
  d,2 <fis, a, d>2 |
  <fis, a, d>2 <a, b, d>2 |
  <g, d e>2 <g, a, cis>2 |
  d,2 <fis, a, d>2 |
  d,2 <fis, a, d>2 |
  <fis, a, d>2 <a, b, d>2 |
  <g, d e>2 <g, a, cis>2 |
  <fis, a, d>2. <fis, c d>4 |
\key g \major
  <g, b, d>2 <g, c e>2 |
  g,2 <g, b, d>2 |
  d,2 <fis, c d>2 |
  g,2 <g, b, d>2 |
  <g, b, d>2 <g, c e>2 |
  g,2 <g, b, d>2 |
  <g, c e>2 <fis, c d>2 |
  g,4. <g, b, d>4.
  \bar "|."
}
verseOne = \lyricmode {
  På lof -- tet sid -- der nis -- sen med sin ju -- le -- grød,
  sin ju -- le -- grød, så god og sød. Han nik -- ker, og han spi -- ser,
  og han er så glad, for ju -- le -- grød det er hans bed -- ste mad.
  Men rundt om -- kring står al -- le de små rot -- ter,
  og de skot -- ter, og de skot -- ter:
  Vi vil så ger -- ne ha' lidt ju -- le -- got -- ter,
  og de dan -- ser, dan -- ser rundt i ring.
}
\include "song-template-piano.ily"
