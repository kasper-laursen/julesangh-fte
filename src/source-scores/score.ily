#(define songbook-staff-size (if (defined? 'scoreStaffSize) scoreStaffSize 20))
#(set-global-staff-size songbook-staff-size)
% Keep the lyric size and clearance in print points when the staff gets smaller.
#(define songbook-lyric-size
   (+ 0.386 (* 6 (/ (log (/ 20.0 songbook-staff-size)) (log 2)))))
#(define songbook-lyric-spacing
   `((basic-distance . ,(+ 2 (* 2.8 (/ 20.0 songbook-staff-size))))
     (padding . ,(* 0.65 (/ 20.0 songbook-staff-size)))
     (stretchability . 0)))
#(define songbook-lyric-font (getenv "SONGBOOK_LYRIC_FONT_FILE"))
#(when songbook-lyric-font (ly:font-config-add-font songbook-lyric-font))
#(define songbook-lyric-family (or (getenv "SONGBOOK_LYRIC_FAMILY") "Georgia"))
\paper {
  paper-width = #(* (if (defined? 'scorePaperWidth) scorePaperWidth 182) mm)
  paper-height = 250\mm
  left-margin = 5\mm
  right-margin = 1\mm
  indent = 0
  ragged-last = ##f
  print-page-number = ##f
  system-system-spacing =
    #(if (defined? 'scoreSystemSpacing) scoreSystemSpacing
         '((basic-distance . 14) (minimum-distance . 13) (padding . 3.5)))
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
      % The songbook places all engraved scores at a uniform 96% scale.
      \override LyricText.font-size = #songbook-lyric-size
      \override VerticalAxisGroup.nonstaff-relatedstaff-spacing = #songbook-lyric-spacing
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
