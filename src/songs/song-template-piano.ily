% Printed score and a separate MIDI score containing exactly the two hands.
#(set-global-staff-size 18)
\paper {
  paper-width = 178\mm
  paper-height = 245\mm
  top-margin = 2\mm
  bottom-margin = 2\mm
  left-margin = 1\mm
  right-margin = 1\mm
  indent = 0\mm
  ragged-last = ##f
  ragged-bottom = ##t
  print-page-number = ##f
  page-breaking = #ly:one-page-breaking
}
\header { tagline = ##f }
\book {
  \score {
    <<
      \new ChordNames { \set chordChanges = ##t \songChords }
      \new PianoStaff <<
        \new Staff = "right" \new Voice = "songMelody" { \tempoMark \melody }
        \new Lyrics \lyricsto "songMelody" { \verseOne }
        \new Staff = "left" { \leftHand }
      >>
    >>
    \layout {
      \context { \Lyrics \override LyricText.font-size = #-0.2 }
    }
  }
  \score {
    \new PianoStaff <<
      \new Staff = "right" \with { midiInstrument = "acoustic grand" } {
        \set Staff.midiMinimumVolume = #0.65
        \set Staff.midiMaximumVolume = #0.85
        \tempoMark \melody
      }
      \new Staff = "left" \with { midiInstrument = "acoustic grand" } {
        \set Staff.midiMinimumVolume = #0.35
        \set Staff.midiMaximumVolume = #0.55
        \leftHand
      }
    >>
    \midi { }
  }
}
