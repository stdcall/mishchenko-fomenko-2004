// The figures of § 25, free drawings: vector images of the drawings with
// their labels set over them.
#import "common.typ": book-picture, label-lines, lettered-drawing

// Рис. 99. The projection of a manifold M^n ⊂ ℝ^N along the line l onto
// ℝ^(N − 1): on the left the folds and cusps of a projection, on the
// right a double point of the image.
#let projection-singularities() = lettered-drawing(book-picture(
  "/assets/figures/projection-singularities.svg",
  104.79,
  labels: (
    ((40.90, 60.16), $M^n$),
    ((10.16, 46.67), $RR^N$),
    ((54.37, 42.13), $l$),
    ((42.24, 3.01), $RR^(N - 1)$),
    ((94.27, 56.68), $M^n$),
    ((67.27, 44.74), $RR^N$),
    ((93.59, 3.03), $RR^(N - 1)$),
  ),
))

// Рис. 100. The deformation of the plane curve of problem 25.23 into a
// small circle.
#let boy-curve-deformation() = lettered-drawing(book-picture(
  "/assets/figures/boy-curve-deformation.svg",
  105.22,
))

// Рис. 101. A line crossing a plane and two crossing planes (transversal);
// a curve and a surface touching a plane (not transversal).
#let transversal-intersections() = lettered-drawing(book-picture(
  "/assets/figures/transversal-intersections.svg",
  91.43,
  labels: (
    ((23.87, 3.03), label-lines[Трансверсальные][пересечения]),
    ((70.32, 3.03), label-lines[Нетрансверсальные][пересечения]),
  ),
))
