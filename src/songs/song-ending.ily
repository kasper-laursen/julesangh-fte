% Replace the final bar on the last refrain with this separately printed ending.
\book {
  \bookOutputSuffix "ending"
  \score {
    <<
      \new ChordNames { \endingChords }
      \new PianoStaff <<
        \new Staff = "endingRight" \new Voice = "endingVoice" { \endingMelody }
        \new Lyrics \lyricsto "endingVoice" { \endingLyrics }
        \new Staff = "endingLeft" { \endingLeft }
      >>
    >>
    \layout { }
  }
  \score {
    \new PianoStaff <<
      \new Staff \with { midiInstrument = "acoustic grand" } {
        \set Staff.midiMinimumVolume = #0.65
        \set Staff.midiMaximumVolume = #0.85
        \tempoMark \endingMelody
      }
      \new Staff \with { midiInstrument = "acoustic grand" } {
        \set Staff.midiMinimumVolume = #0.35
        \set Staff.midiMaximumVolume = #0.55
        \endingLeft
      }
    >>
    \midi { }
  }
}
