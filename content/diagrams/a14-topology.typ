// The figures of the answers to § 14. Рис. 133 is built from its data: the
// rectangle X and the ring Y, the ring cut open and closed up again by f, the
// hole of the ring squeezed shut by g.
#import "common.typ": cetz, lettered-drawing, sample, spot, thin-line

// The boundary that belongs to a space is bold, the boundary that does not
// is thin, as printed: the left half of the boundary of X, the lower halves
// of the circles of Y.
#let open-edge = thin-line
#let closed-edge = 1.4pt
// The marked points of the boundaries.
#let seam-radius = 0.42
// The double arrows of the gluing.
#let glue-mark = (
  start: "stealth",
  end: "stealth",
  length: 1.1mm,
  width: 0.6mm,
  inset: 0.3mm,
)

// A stipple of scattered dots, as the book stipples plane figures: a square
// tile `size` mm wide, one dot of `radius` mm in each cell of `step` mm, at
// a place drawn from a fixed hash of the cell, clear of the edges of the
// tile, so that the tiles join without a seam.
#let scatter(size: 6, step: 0.6, radius: 0.12) = {
  let n = int(calc.round(size / step))
  let cell = size / n
  tiling(size: (size * 1mm, size * 1mm), {
    for i in range(n) {
      for j in range(n) {
        let hash(k) = calc.fract(
          calc.abs(calc.sin(i * 12.9898 + j * 78.233 + k * 37.719))
            * 43758.5453,
        )
        let (x, y) = (
          (i + 0.2 + 0.6 * hash(1)) * cell,
          (j + 0.2 + 0.6 * hash(2)) * cell,
        )
        place(
          dx: (x - radius) * 1mm,
          dy: (y - radius) * 1mm,
          circle(radius: radius * 1mm, fill: black),
        )
      }
    }
  })
}

// Points of the circle about c of radius r from the angle a to b.
#let arc-points(c, r, a, b) = sample(
  t => (c.at(0) + r * calc.cos(t), c.at(1) + r * calc.sin(t)),
  a,
  b,
  n: 90,
)

// Рис. 133. The rectangle X and the ring Y (above); f wraps X round the
// ring, its two ends glued; g squeezes the hole of Y to a lens and glues its
// two arcs, which gives X (below). All in mm; the rows 28.1 mm apart, the
// columns 31.25 mm.
#let x-width = 29.6
#let x-height = 8.07
#let ring-outer = 12.45
#let ring-inner = 5.4
// The gap of the ring cut open: its half-angle.
#let gap = 21.5deg
// The lens of the squeezed hole: its half-length and half-height.
#let lens-half = 7.43
#let lens-rise = 1.95

#let mutual-bijections() = lettered-drawing({
  import cetz.draw: *
  let stipple = scatter()
  let (R, r) = (ring-outer, ring-inner)
  // X: the rectangle, its left half bold.
  let (w, h) = (x-width / 2, x-height / 2)
  rect((-w, -h), (w, h), fill: stipple, stroke: none)
  line((0, h), (w, h), (w, -h), (0, -h), stroke: open-edge)
  line((0, h), (-w, h), (-w, -h), (0, -h), stroke: closed-edge)
  spot((0, h), radius: seam-radius)
  spot((0, -h), radius: seam-radius)
  content((-7.75, 6.5), $X$)
  // Y: the ring, the lower halves of its circles bold.
  let c = (31.25, 0)
  circle(c, radius: R, fill: stipple, stroke: none)
  circle(c, radius: r, fill: white, stroke: none)
  for rho in (R, r) {
    line(..arc-points(c, rho, 0deg, 180deg), stroke: open-edge)
    line(..arc-points(c, rho, 180deg, 360deg), stroke: closed-edge)
    spot((c.at(0) - rho, 0), radius: seam-radius)
    spot((c.at(0) + rho, 0), radius: seam-radius)
  }
  content((c.at(0) - 10.2, 9.6), $Y$)
  // f: the ring cut open at the right; the arrows glue the two cuts.
  let c = (0, -28.1)
  line(
    ..arc-points(c, R, gap, 360deg - gap),
    ..arc-points(c, r, 360deg - gap, gap),
    close: true,
    fill: stipple,
    stroke: none,
  )
  for rho in (R, r) {
    line(..arc-points(c, rho, gap, 180deg), stroke: open-edge)
    line(..arc-points(c, rho, 180deg, 360deg - gap), stroke: closed-edge)
    spot((c.at(0) - rho, c.at(1)), radius: seam-radius)
  }
  let cut(a) = (
    (c.at(0) + r * calc.cos(a), c.at(1) + r * calc.sin(a)),
    (c.at(0) + R * calc.cos(a), c.at(1) + R * calc.sin(a)),
  )
  line(..cut(gap), stroke: open-edge)
  line(..cut(-gap), stroke: closed-edge)
  for (rho, span) in ((5.86, 17deg), (8.83, 18deg), (10.96, 19deg)) {
    line(..arc-points(c, rho, -span, span), mark: glue-mark)
  }
  content((-0.9, -43.6), $f: X -> Y$)
  // g: the hole of the ring squeezed to a lens; the arrows glue its arcs.
  let c = (31.25, -28.1)
  // The arcs of the lens: circles through its ends, `lens-rise` above and
  // below its middle.
  let bend = (calc.pow(lens-half, 2) + calc.pow(lens-rise, 2)) / (2 * lens-rise)
  let lens(x, side) = (
    c.at(0) + x,
    c.at(1) + side * (calc.sqrt(calc.pow(bend, 2) - x * x) - bend + lens-rise),
  )
  let upper = sample(x => lens(x, 1), -lens-half, lens-half, n: 60)
  let lower = sample(x => lens(x, -1), lens-half, -lens-half, n: 60)
  circle(c, radius: R, fill: stipple, stroke: none)
  line(..upper, ..lower, close: true, fill: white, stroke: none)
  line(..arc-points(c, R, 0deg, 180deg), stroke: open-edge)
  line(..arc-points(c, R, 180deg, 360deg), stroke: closed-edge)
  line(..upper, stroke: open-edge)
  line(..lower, stroke: closed-edge)
  for x in (-2.5, 0, 2.5) {
    line(lens(x, 1), lens(x, -1), mark: glue-mark)
  }
  for side in (-1, 1) {
    spot((c.at(0) + side * R, c.at(1)), radius: seam-radius)
    spot((c.at(0) + side * lens-half, c.at(1)), radius: seam-radius)
  }
  content((c.at(0) - 0.9, -43.6), $g: Y -> X$)
})
