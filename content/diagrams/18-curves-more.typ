// The figures of § 18: a pair of Bertrand curves, closed curves with their
// tangent images, a great circle with its positive normal. The last two are
// free drawings, vector images with the labels of the book set over them.
#import "common.typ": (
  book-picture, bridge, cetz, sample, spline-through, spot, thick-line,
)
#import "04-curves.typ": curve-drawing

// Рис. 78. Two Bertrand curves γ and γ* twisted about each other, their
// corresponding points joined by the common principal normals. A sketch
// that no curve defines: the curves pass through the points of the printed
// drawing (mm), γ in front where they cross.
#let bertrand-curves() = curve-drawing({
  import cetz.draw: *
  let first = spline-through((
    (3.56, 51.31),
    (3.77, 48.47),
    (4.2, 46.48),
    (4.71, 44.23),
    (5.56, 42.11),
    (6.87, 39.78),
    (8.35, 37.87),
    (10.47, 35.75),
    (12.38, 34.05),
    (14.67, 32.57),
    (18.02, 30.45),
    (21.33, 28.33),
    (23.41, 26.84),
    (25.53, 24.64),
    (27.35, 22.31),
    (28.37, 20.91),
    (29.18, 19.42),
    (29.9, 17.73),
    (30.28, 16.33),
    (30.62, 14.55),
    (30.75, 12.43),
    (30.75, 10.86),
  ))
  let mate = spline-through((
    (27.01, 50.89),
    (27.4, 49.53),
    (27.69, 48.47),
    (28.03, 46.35),
    (28.2, 44.87),
    (28.16, 43.17),
    (27.78, 41.05),
    (27.18, 39.36),
    (26.63, 38.38),
    (24.85, 36.09),
    (23.54, 34.69),
    (21.67, 32.99),
    (19.72, 31.51),
    (16.75, 29.39),
    (15.14, 28.33),
    (14.16, 27.61),
    (12.09, 26.21),
    (10.64, 25.15),
    (8.78, 23.58),
    (7.38, 21.97),
    (6.57, 20.91),
    (5.81, 19.85),
    (4.79, 18.28),
    (4.03, 16.67),
    (3.18, 14.55),
    (2.59, 12.64),
    (1.87, 10.31),
    (1.4, 8.18),
    (1.02, 6.15),
    (0.64, 3.94),
    (0.3, 1.82),
    (0.0, 0.0),
  ))
  // The corresponding points, from the top down.
  let pairs = (
    ((4.2, 46.48), (26.63, 38.38)),
    ((6.87, 39.78), (24.85, 36.09)),
    ((12.38, 34.05), (21.67, 32.99)),
    ((23.41, 26.84), (14.16, 27.61)),
    ((25.53, 24.64), (8.78, 23.58)),
    ((27.35, 22.31), (4.79, 18.28)),
    ((29.18, 19.42), (2.59, 12.64)),
    ((30.28, 16.33), (1.02, 6.15)),
  )
  let curve = (thickness: 1.2pt, cap: "round", join: "round")
  for (a, b) in pairs { line(a, b) }
  line(..mate, stroke: curve)
  // γ passes over γ* where they cross.
  set-style(stroke: curve)
  bridge(first.slice(16 * 9 + 8, 16 * 11 + 1), gap: 1mm)
  line(..first, stroke: curve)
  for (a, b) in pairs {
    spot(a, radius: 0.47mm)
    spot(b, radius: 0.47mm)
  }
  content((1.91, 49.45), $gamma$)
  content((29.69, 49.45), $gamma^*$)
})

// Рис. 79. Three closed curves and the images p of their tangent vectors
// on the circle: a curve of index 1, a figure eight of index 0, a curve
// winding twice.
#let rotation-index() = curve-drawing(book-picture(
  "/assets/figures/rotation-index.svg",
  97.07,
  labels: (
    ((36.83, 64.23), $p$),
    ((22.54, 55.41), $A$),
    ((47.52, 57.02), $p(A)$),
    ((40.78, 43.45), $O$),
    ((92.39, 62.98), $A$),
    ((80.09, 53.37), $p$),
    ((86.01, 43.04), $p(A)$),
    ((76.53, 30.3), $O$),
    ((29.9, 21.99), $A$),
    ((35.54, 19.76), $p$),
    ((54.62, 25.83), $p(A)$),
    ((54.86, 11.56), $O$),
  ),
))

// Рис. 80. The unit sphere S² seen from a direction raised by ε above the
// plane of the great circle w (sin ε = 1/6), the end x of its positive
// normal on the axis through the centre O, and the corkscrew that turns
// along w, a free drawing set over them; the back of w passes behind its
// handle. The arcs beside the outline are those of the book.
#let great-circle-normal() = curve-drawing({
  import cetz.draw: *
  let (cx, cy) = (18.16, 18.4)
  let r = 17.85
  let point(t, radius: r, squeeze: 1) = (
    cx + radius * calc.cos(t * 1deg),
    cy + radius * squeeze * calc.sin(t * 1deg),
  )
  let great(t) = point(t, squeeze: 1 / 6)
  let bold = (thickness: thick-line, cap: "round", join: "round")
  let head = (end: "stealth", length: 2.7mm, width: 1.6mm, inset: 0.4mm)
  circle((cx, cy), radius: r, stroke: bold)
  // The back of w, hidden where the handle is, and the front with the
  // arrow of the orientation.
  line(..sample(great, 0, 68.1, n: 40), stroke: bold)
  line(..sample(great, 104.9, 180, n: 40), stroke: bold)
  line(..sample(great, 180, 306.7, n: 80), stroke: bold, mark: head)
  line(..sample(great, 306.7, 360, n: 40), stroke: bold)
  // The arcs along the outline.
  for (radius, from, to) in (
    (16.8, 102.4, 161.5),
    (16.8, -82.9, -15.4),
    (13.99, -70.1, -32.4),
  ) {
    line(..sample(t => point(t, radius: radius), from, to, n: 40))
  }
  // The axis above the corkscrew, to the end x of the normal, as heavy
  // as the traced lines of the corkscrew.
  line((cx, 32.5), (cx, 40.25), stroke: 1pt, mark: (
    end: "stealth",
    length: 2mm,
    width: 1.3mm,
    inset: 0.3mm,
  ))
  book-picture(
    "/assets/figures/great-circle-normal.svg",
    15.27,
    corner: (11.24, 17.81),
    labels: (
      ((5.34, 20.76), $x$),
      ((8.73, 0.55), $O$),
      ((7.63, -4.73), $w = x^perp$),
      ((20.52, -13.59), $S^2$),
    ),
  )
})
