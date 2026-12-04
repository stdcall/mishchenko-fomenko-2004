// The figures of § 29, free drawings: vector images of the drawings with
// their labels set over them.
#import "common.typ": book-picture, lettered-drawing, part-number

// Рис. 102. A function with three critical points on a closed surface: the
// polygon of the surface, its sides a_1, …, a_N glued by the word W, the
// level lines about two extrema and through the one vertex; below, the
// saddle at the vertex taking shape.
#let three-critical-points() = lettered-drawing(book-picture(
  "/assets/figures/three-critical-points.svg",
  89.87,
  labels: (
    ((40.89, 66.11), $A$),
    ((54.26, 66.79), $a_1$),
    ((60.58, 60.09), $a_2$),
    ((62.67, 51.91), $a_3$),
    ((64.05, 48.30), $= W$),
    ((44.36, 35.10), $B$),
    ((55.60, 33.32), $a_(N - 1)$),
    ((48.62, 31.22), $a_N^(plus.minus 1)$),
  ),
))

// Рис. 103. A function with four critical points on the surface of genus
// g = 4, the sphere with the level lines through two degenerate saddles, and
// the neighbourhoods of the saddles with their five tubes 1–5.
#let four-critical-points() = {
  // The numbers of the tubes, small, as printed, inside the tubes where
  // they are widest, by the outlines.
  let tube(n) = part-number(n, size: 6.5pt)
  lettered-drawing(book-picture(
    "/assets/figures/four-critical-points.svg",
    101.14,
    labels: (
      ((38.47, 31.39), $g = 4$),
      ((86.51, 32.89), tube(1)),
      ((95.94, 32.61), tube(2)),
      ((96.29, 25.93), tube(3)),
      ((89.38, 23.15), tube(4)),
      ((85.88, 25.85), tube(5)),
      ((86.46, 13.82), tube(1)),
      ((95.99, 13.73), tube(2)),
      ((96.25, 6.85), tube(3)),
      ((89.34, 4.07), tube(4)),
      ((86.13, 6.88), tube(5)),
    ),
  ))
}
