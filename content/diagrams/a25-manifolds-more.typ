// The figures of the answers of § 25: the free drawings (the immersed
// curves of Рис. 168, the fibred surfaces of Рис. 170, 171) are vector
// images of the drawings with their labels set over them; the arrows of
// Рис. 169 are drawn as printed (their points in millimetres).
#import "common.typ": book-picture, cetz, drawing, lettered-drawing, thick-line

// Рис. 168. Three injective immersions of the line that are not
// embeddings: a segment with arrows at both ends, a loop, a figure eight.
#let injective-immersions() = lettered-drawing(book-picture(
  "/assets/figures/injective-immersions.svg",
  107.98,
))

// Рис. 169. A row of vertical double arrows (the lines of the source,
// continued both ways) mapped onto a stack of horizontal double arrows
// whose lengths grow towards the last, longest one: each row is
// (height, left end, right end); the three rows next to the last are
// drawn without heads, as printed, where the heads run together.
#let embedding-rows = (
  (22.15, -6.24, 7.04),
  (18.92, -8.02, 8.74),
  (16.21, -9.67, 10.44),
  (14.0, -11.2, 11.88),
  (12.18, -12.56, 13.32),
  (10.18, -14.51, 15.1),
  (8.61, -15.66, 16.25),
  (7.21, -17.06, 17.73),
  (6.02, -18.41, 18.88),
  (4.96, -19.35, 19.77),
  (4.2, -19.73, 20.2),
  (3.35, -20.87, 21.43, false),
  (2.8, -21.89, 22.4, false),
  (2.29, -22.87, 23.38, false),
  (0, -25.88, 25.88),
)
#let embedding-not-submanifold() = drawing({
  import cetz.draw: circle, line
  let both = (start: "stealth", end: "stealth")
  for x in (-14.3, -10.27, -6.15, -2.08, 2.04, 6.07, 10.18, 14.13) {
    line((x, 32.75), (x, 44.29), stroke: thick-line, mark: both)
  }
  for x in (-19.6, -18.29, -16.97, 16.8, 18.16, 19.43) {
    circle((x, 38.35), radius: 0.25, fill: black, stroke: none)
  }
  line((-0.21, 30.29), (-0.21, 25.63), stroke: thick-line, mark: (
    end: "stealth",
  ))
  for (y, left, right, ..heads) in embedding-rows {
    line(
      (left, y),
      (right, y),
      stroke: thick-line,
      mark: if heads.at(0, default: true) { both } else { none },
    )
  }
})

// Рис. 170. The annulus, the torus, the Möbius band and the Klein bottle
// fibred over the circle: the base bold, the fibres thin.
#let fibrations-annulus-torus-klein() = lettered-drawing(book-picture(
  "/assets/figures/fibrations-annulus-torus-klein.svg",
  92.07,
  labels: (
    ((44.46, 81.71), [Слой]),
    ((44.44, 75.31), [База]),
    ((44.21, 67.67), [Кольцо]),
    ((44.15, 39.78), [Тор]),
    ((20.49, 2.86), [Лист Мёбиуса]),
    ((60.52, 2.55), [Бутылка Клейна]),
  ),
))

// Рис. 171. The Klein bottle fibred over the circle: the base and a fibre.
#let klein-bottle-fibration() = lettered-drawing(book-picture(
  "/assets/figures/klein-bottle-fibration.svg",
  67.67,
  labels: (
    ((32.33, 54.31), [База]),
    ((35.26, 17.82), [База]),
    ((12.05, 1.91), [Слой-окружность]),
  ),
))
