// The figures of § 32: free drawings of the Möbius band being cut and of
// two linked circles with the loops a and b. Vector images of the drawings
// with the labels of the book set over them.
#import "common.typ": book-picture, lettered-drawing

// Рис. 107. The Möbius band cut along its middle line: the cut, the band
// that comes out of it and the annulus it is isotopic to.
#let moebius-cutting() = lettered-drawing(book-picture(
  "/assets/figures/moebius-cutting.svg",
  112.01,
  labels: (
    ((13.79, 1.91), strong[Лист Мебиуса]),
    ((47.09, 1.80), strong[Разрез]),
    ((104.05, 1.80), strong[Кольцо]),
  ),
))

// Рис. 108. Two linked circles in space and the loops a and b from x0
// around them.
#let linked-circles() = lettered-drawing(book-picture(
  "/assets/figures/linked-circles.svg",
  100.34,
  labels: (
    ((2.16, 47.20), $S_1^1$),
    ((98.54, 47.20), $S_2^1$),
    ((25.67, 4.60), $a$),
    ((69.37, 4.62), $b$),
    ((47.52, 1.57), $x_0$),
  ),
))
