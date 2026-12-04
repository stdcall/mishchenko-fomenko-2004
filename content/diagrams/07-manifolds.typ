// The figures of § 7: free drawings of surfaces glued from rings and bands,
// tori with curves, the «topological man». Vector images of the drawings
// with the labels of the book set over them.
#import "common.typ": book-picture, drawing

// Рис. 47. Two rings glued crosswise: a torus with a hole.
#let two-rings-torus() = drawing(book-picture(
  "/assets/figures/two-rings-torus.svg",
  91.01,
  labels: (
    ((51.27, 23.38), $=$),
    ((58.08, 2.67), $T^2 without D^2$),
  ),
))

// Рис. 48. Two Möbius bands glued crosswise.
#let two-moebius-bands() = drawing(book-picture(
  "/assets/figures/two-moebius-bands.svg",
  95.38,
  labels: (
    ((55.43, 30.08), $=$),
    (
      (77.45, 2.29),
      $RR P^2 without (D^2 union D^2)
      = mu without D^2$,
    ),
  ),
))

// Рис. 49–53. Two rings glued crosswise, with twists.
#let rings-torus-hole() = drawing(book-picture(
  "/assets/figures/rings-torus-hole.svg",
  54.77,
))

#let rings-klein-hole() = drawing(book-picture(
  "/assets/figures/rings-klein-hole.svg",
  52.06,
))

#let rings-klein-twisted() = drawing(book-picture(
  "/assets/figures/rings-klein-twisted.svg",
  55.71,
))

#let rings-twists-pq() = drawing(book-picture(
  "/assets/figures/rings-twists-pq.svg",
  57.32,
  labels: (
    ((17.06, 14.68), $p$),
    ((52.69, 8.46), $q$),
  ),
))

#let rings-two-twists() = drawing(book-picture(
  "/assets/figures/rings-two-twists.svg",
  48.15,
))

// Рис. 54, 55. Bands along a graph with two vertices.
#let torus-band-two-holes() = drawing(book-picture(
  "/assets/figures/torus-band-two-holes.svg",
  52.99,
  labels: (
    (
      (33.35, 21.96),
      $= T^2 without (D^2 union D^2)$,
      "west",
    ),
  ),
))

#let klein-band-two-holes() = drawing(book-picture(
  "/assets/figures/klein-band-two-holes.svg",
  66.48,
  labels: (
    (
      (46.08, 20.98),
      $= bb(K) L without (D^2 union D^2)$,
      "west",
    ),
  ),
))

// Рис. 56. A plane with a handle and two rings.
#let plane-handle-rings() = drawing(book-picture(
  "/assets/figures/plane-handle-rings.svg",
  99.36,
  labels: (((59.55, 18.24), $approx$),),
))

// Рис. 57. Three band surfaces.
#let three-band-surfaces() = drawing(book-picture(
  "/assets/figures/three-band-surfaces.svg",
  87.19,
  labels: (
    (
      (15.27, 10.08),
      $RR P^2
      without (D^2 union D^2 union D^2)$,
    ),
    (
      (53.39, 34.43),
      $RR P^2
      without (D^2 union D^2 union D^2)$,
    ),
    ((60.10, 1.78), $bb(K) L without (D^2 union D^2)$),
  ),
))

// Рис. 58. Bands along plane curves.
#let band-curves() = drawing(book-picture(
  "/assets/figures/band-curves.svg",
  99.36,
  labels: (
    ((15.87, 1.21), emph[а]),
    ((50.45, 1.57), emph[б]),
    ((85.72, 1.32), emph[в]),
  ),
))

// Рис. 59, 60. Surfaces of genus three with curves on them.
#let genus-three-curve() = drawing(book-picture(
  "/assets/figures/genus-three-curve.svg",
  75.31,
  labels: (
    ((72.85, 23.00), $a$),
    ((72.40, 8.42), $a dot.c b$),
  ),
))

#let genus-three-curve-pairs() = drawing(book-picture(
  "/assets/figures/genus-three-curve-pairs.svg",
  77.85,
  labels: (
    ((72.97, 22.10), $a, b$),
    ((73.33, 7.30), $a, a dot.c b$),
  ),
))

// Рис. 61, 62. The topological man.
#let topological-man() = drawing(book-picture(
  "/assets/figures/topological-man.svg",
  94.61,
))

#let topological-man-watch() = drawing(book-picture(
  "/assets/figures/topological-man-watch.svg",
  85.28,
  labels: (((27.64, 29.61), [Часы]),),
))
