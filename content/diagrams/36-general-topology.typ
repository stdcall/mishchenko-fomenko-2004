// § 36 has no figures. Problems set side by side, as on p. 240: «36.34.
// exp₂ I ≈ I². 36.35. exp₂ H¹ ≈ H².». Each cell holds a `#problem` with its
// label; `split` is the width of the first column, so that the number of the
// second problem stands at `split` plus the paragraph indent from the margin.
#let problem-row(split: 43.5mm, ..cells) = grid(
  columns: (split, 1fr),
  ..cells.pos(),
)
