% AUDIT ONLY. Manually read from 08-furefolk.pdf, page 1, all four systems.
% The publisher uses treble-8vb. This comparison writes the displayed notes
% one octave above sounding source pitch to compare the intended RH register.
% It then transposes C to G (+7); no original songbook file is changed.
sourceMelody = \fixed c' {
  \time 4/4
  g4 e g f8 e | g4 g g c' |
  g4 e8 d c4 e | e2 d4 r |
  g4 e g f8 e | g4 g g c' |
  b4 a8 a g4 fis | a2 g4 r |
  a4 f a c'8 a | g4 e g c' |
  f4 e8 e d4 c | e2 d4 r |
  g4 e g f8 e | g4 g g c' |
  g4 e8 d c4 e | d2 c4 r |
}
melody = \transpose c g \sourceMelody
