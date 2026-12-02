#(set-global-staff-size (if (defined? 'scoreStaffSize) scoreStaffSize 20))
#(define songbook-lyric-font (getenv "SONGBOOK_LYRIC_FONT_FILE"))
#(when songbook-lyric-font (ly:font-config-add-font songbook-lyric-font))
#(define songbook-lyric-family (or (getenv "SONGBOOK_LYRIC_FAMILY") "Georgia"))
\paper {
  paper-width = 182\mm
  paper-height = 250\mm
  left-margin = 5\mm
  right-margin = 1\mm
  indent = 0
  ragged-last = ##f
  print-page-number = ##f
  system-system-spacing.basic-distance = #14
  system-system-spacing.minimum-distance = #13
  system-system-spacing.padding = #3.5
  page-breaking = #ly:one-page-breaking
}
\header { tagline = ##f }
\score {
  <<
    \new ChordNames { \songChords }
    \new Staff \new Voice = "melody" { \music }
    \new Lyrics \lyricsto "melody" { \verseOne }
  >>
  \layout {
    \context {
      \Lyrics
      \override LyricText.fonts.serif = #songbook-lyric-family
    }
  }
}
\score {
  <<
    \new Staff \with { midiInstrument = "acoustic grand" } {
      \unfoldRepeats \music
    }
    #(if (defined? 'sourceHarmony)
        #{ \new Staff \with { midiInstrument = "acoustic grand" } {
             \unfoldRepeats \sourceHarmony
           } #}
        #{ #})
  >>
  \midi { }
}
