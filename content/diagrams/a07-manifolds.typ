// The figures of the answers to § 7. The gluing schemes (a square with its
// sides glued, cut into pieces) and the sections of a torus are built from
// their data; the surfaces glued from rings and bands, the eversion of the
// torus, the isotopies and the topological man are vector images of the
// drawings, with the labels of the book set over them.
#import "common.typ": book-picture, cetz, drawing, spot, stipple, thin-line

// The lines of the schemes: the pen of all figures.
#let scheme-line = thin-line
// Their arrowheads: long and narrow, the tip at the end of the side.
#let scheme-mark = (end: "stealth", length: 2.6mm, width: 1.1mm, inset: 0.6mm)
// The dotted diagonals of the squares: round dots 1 mm apart.
#let dotted = (
  stroke: (thickness: 0.9pt, dash: (array: (0pt, 1mm)), cap: "round"),
)

// A side of a scheme from `from` to `to`, the arrowhead at `to`.
#let side(from, to) = cetz.draw.line(from, to, mark: scheme-mark)

// Dots sprinkled over the rectangle (x0, y0)–(x1, y1): one in each cell of
// `step`, at a place drawn from a fixed hash of the cell, kept where
// `keep(p)` holds. The sparse stipple of the gluing schemes.
#let sprinkle(x0, y0, x1, y1, keep, step: 2.6, seed: 0) = {
  let nx = calc.ceil((x1 - x0) / step)
  let ny = calc.ceil((y1 - y0) / step)
  for i in range(nx) {
    for j in range(ny) {
      let hash(k) = calc.fract(
        calc.abs(calc.sin(i * 12.9898 + j * 78.233 + k * 37.719 + seed))
          * 43758.5453,
      )
      let p = (
        x0 + (i + 0.1 + 0.8 * hash(1)) * step,
        y0 + (j + 0.1 + 0.8 * hash(2)) * step,
      )
      if p.at(0) < x1 and p.at(1) < y1 and keep(p) {
        cetz.draw.circle(p, radius: 0.2, fill: black, stroke: none)
      }
    }
  }
}

// Whether p lies in the rectangle (x0, y0)–(x1, y1) at least `margin`
// from its sides.
#let inside(p, x0, y0, x1, y1, margin: 0.45) = (
  p.at(0) > x0 + margin
    and p.at(0) < x1 - margin
    and p.at(1) > y0 + margin
    and p.at(1) < y1 - margin
)

// ---------------------------------------------------------------------
// Рис. 119–121. The square with its sides glued (torus, projective plane,
// Klein bottle), its cross and four corner squares; the pieces cut apart,
// their sides named; the cross glued into two rings, the corners into a
// disc.

// The square: side, corner squares.
#let cross-side = 23.4
#let cross-corner = 9.2
// The pieces cut apart, `cut-left` mm to the right: side, corner squares,
// the gap between the pieces.
#let cut-left = 39.7
#let cut-side = 22.8
#let cut-corner = 7.6
#let cut-gap = 1.2

// The square and its pieces. The bottom side runs backwards
// (`bottom-back`) on the projective plane, the right side
// (`right-back`) on the projective plane and the Klein bottle.
#let cross-scheme(bottom-back: false, right-back: false) = {
  import cetz.draw: *
  let (s, c) = (cross-side, cross-corner)
  set-style(stroke: scheme-line)
  // The square, stippled all over; the corner squares marked off.
  sprinkle(0, 0, s, s, p => (
    inside(p, 0, 0, s, s)
      and calc.abs(p.at(0) - c) > 0.45
      and calc.abs(p.at(0) - s + c) > 0.45
      and calc.abs(p.at(1) - c) > 0.45
      and calc.abs(p.at(1) - s + c) > 0.45
  ))
  rect((0, 0), (s, s))
  line((0, c), (c, c), (c, 0))
  line((s - c, 0), (s - c, c), (s, c))
  line((0, s - c), (c, s - c), (c, s))
  line((s - c, s), (s - c, s - c), (s, s - c))
  side((0, s), (s, s))
  if bottom-back { side((s, 0), (0, 0)) } else { side((0, 0), (s, 0)) }
  side((0, 0), (0, s))
  if right-back { side((s, s), (s, 0)) } else { side((s, 0), (s, s)) }
  content((s / 2, s + 2.4), $b$)
  content((s / 2, -2.4), $b$)
  content((-2.4, s / 2), $a$)
  content((s + 2.4, s / 2), $a$)
  // The pieces: four corner squares and the cross.
  let (x, t, k, g) = (cut-left, cut-side, cut-corner, cut-gap)
  let w = t - 2 * k - 2 * g
  let corners = (
    ((x, t - k), (x + k, t)),
    ((x + t - k, t - k), (x + t, t)),
    ((x, 0), (x + k, k)),
    ((x + t - k, 0), (x + t, k)),
  )
  for (n, (a, b)) in corners.enumerate() {
    let middle = ((a.at(0) + b.at(0)) / 2, (a.at(1) + b.at(1)) / 2)
    // No dot on the number of the piece.
    sprinkle(
      ..a,
      ..b,
      p => (
        inside(p, ..a, ..b)
          and not inside(
            p,
            ..middle.map(z => z - 1.3),
            ..middle.map(z => z + 1.3),
            margin: 0,
          )
      ),
      seed: n + 1,
    )
    rect(a, b)
    content(middle, text(style: "italic", str(n + 1)))
  }
  let (u, v) = (x + k + g, x + k + g + w)
  let (p, q) = (k + g, k + g + w)
  sprinkle(
    x,
    0,
    x + t,
    t,
    r => (
      inside(r, u, 0, v, t) or inside(r, x, p, x + t, q)
    ),
    seed: 7,
  )
  line(
    (u, 0),
    (v, 0),
    (v, p),
    (x + t, p),
    (x + t, q),
    (v, q),
    (v, t),
    (u, t),
    (u, q),
    (x, q),
    (x, p),
    (u, p),
    close: true,
  )
  // The sides of the pieces, named.
  let across = ((x, x + k), (u, v), (x + t - k, x + t))
  let up = ((t - k, t), (p, q), (0, k))
  for ((a, b), name) in across.zip(($m$, $beta$, $n$)) {
    side((a, t), (b, t))
    content(((a + b) / 2, t + 2.6), name)
  }
  let bottom-names = ($m$, $beta$, $n$)
  if bottom-back { bottom-names = bottom-names.rev() }
  for ((a, b), name) in across.zip(bottom-names) {
    if bottom-back { side((b, 0), (a, 0)) } else { side((a, 0), (b, 0)) }
    content(((a + b) / 2, -2.6), name)
  }
  for ((a, b), name) in up.zip(($d$, $alpha$, $c$)) {
    side((x, a), (x, b))
    content((x - 2.4, (a + b) / 2), name)
  }
  let right-names = ($d$, $alpha$, $c$)
  if right-back { right-names = right-names.rev() }
  for ((a, b), name) in up.zip(right-names) {
    if right-back { side((x + t, b), (x + t, a)) } else {
      side((x + t, a), (x + t, b))
    }
    content((x + t + 2.4, (a + b) / 2), name)
  }
  // From the square to the pieces, from the pieces to the surface.
  side((29.5, s / 2), (33.8, s / 2))
  side((68.1, s / 2), (72.2, s / 2))
}

// A square of side `side` at `corner`, cut into four cells numbered
// `numbers` (top left, top right, bottom left, bottom right): the corner
// squares glued into a disc.
#let numbered-cells(corner, side, numbers) = {
  import cetz.draw: *
  let (x, y) = corner
  let h = side / 2
  rect((x, y), (x + side, y + side), stroke: scheme-line)
  line((x + h, y), (x + h, y + side), stroke: scheme-line)
  line((x, y + h), (x + side, y + h), stroke: scheme-line)
  let places = ((0, 1), (1, 1), (0, 0), (1, 0))
  for ((i, j), n) in places.zip(numbers) {
    content(
      (x + (i + 0.5) * h, y + (j + 0.5) * h),
      text(style: "italic", str(n)),
    )
  }
}

// Рис. 119. The torus.
#let torus-square-rings() = drawing({
  import cetz.draw: *
  cross-scheme()
  content((2.1, -6.3), [Тор])
  book-picture(
    "/assets/figures/torus-square-rings.svg",
    22.02,
    corner: (78.15, 7.9),
  )
  content((85.4, 6.2), $+$)
  numbered-cells((80.7, -6.6), 11.4, (4, 3, 2, 1))
})

// A square standing on its corner, with centre `centre` and half
// diagonal `half`, cut along its vertical diagonal; the centre marked,
// the halves numbered `left` and `right`.
#let cut-diamond(centre, half, left, right) = {
  import cetz.draw: *
  let (x, y) = centre
  line(
    (x - half, y),
    (x, y + half),
    (x + half, y),
    (x, y - half),
    close: true,
    stroke: scheme-line,
  )
  line((x, y - half), (x, y + half), stroke: scheme-line)
  spot(centre)
  content((x - 2.1, y), text(style: "italic", str(left)))
  content((x + 2.1, y), text(style: "italic", str(right)))
}

// Рис. 120. The projective plane.
#let projective-square-rings() = drawing({
  import cetz.draw: *
  cross-scheme(bottom-back: true, right-back: true)
  content((2.0, -5.7), $RR P^2$)
  book-picture(
    "/assets/figures/projective-square-rings.svg",
    22.02,
    corner: (77.95, 7.9),
  )
  content((89.6, 4.5), $+$)
  cut-diamond((82.0, -1.8), 5.45, 2, 3)
  cut-diamond((97.0, -1.8), 5.45, 1, 4)
})

// Рис. 121. The Klein bottle.
#let klein-square-rings() = drawing({
  import cetz.draw: *
  cross-scheme(right-back: true)
  content((2.5, -6.4), $bb(K) L$)
  book-picture(
    "/assets/figures/klein-square-rings.svg",
    22.02,
    corner: (77.8, 7.8),
  )
  content((85.2, 6.4), $+$)
  numbered-cells((80.5, -6.6), 11.4, (4, 1, 2, 3))
})

// Рис. 122. Turning the torus with a hole inside out.
#let torus-eversion() = drawing(book-picture(
  "/assets/figures/torus-eversion.svg",
  107.13,
  labels: (
    ((33.24, 97.31), [?]),
    ((77.39, 1.78), [Вывернули]),
  ),
))

// ---------------------------------------------------------------------
// Рис. 123–125. The X-shaped band in a square: the square minus four
// triangles on the middles of its sides.

// The corners of the triangles cut from the square of side `s` at
// `corner`: bases `half` · s each way from the middles of the sides, apexes
// `depth` · s inside. In the order bottom, left, top, right.
#let x-band-holes(corner, s, half, depth) = {
  let (x, y) = corner
  let (m, b, d) = (s / 2, half * s, depth * s)
  (
    ((x + m - b, y), (x + m, y + d), (x + m + b, y)),
    ((x, y + m - b), (x + d, y + m), (x, y + m + b)),
    ((x + m - b, y + s), (x + m, y + s - d), (x + m + b, y + s)),
    ((x + s, y + m - b), (x + s - d, y + m), (x + s, y + m + b)),
  )
}

// The band itself: the outline of the square minus the triangles.
#let x-band-outline(corner, s, half, depth) = {
  let (x, y) = corner
  let (bottom, left, top, right) = x-band-holes(corner, s, half, depth)
  (
    (x, y),
    ..bottom,
    (x + s, y),
    ..right,
    (x + s, y + s),
    ..top.rev(),
    (x, y + s),
    ..left.rev(),
  )
}

// Рис. 123. The torus and its height function: the torus upright and
// tilted, the section through the axis with the plane Π, the planes at
// heights c ± ε, the band between them on the square of the torus.
#let torus-height-sections() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  book-picture(
    "/assets/figures/torus-upright.svg",
    23.08,
    corner: (1.36, 37.42),
    labels: (
      ((1.55, 36.21), $Z$),
      ((16.10, 38.63), [max]),
      ((16.12, 1.38), [min]),
    ),
  )
  book-picture(
    "/assets/figures/torus-tilted.svg",
    30.0,
    corner: (30.38, 42.55),
    labels: (
      ((25.88, 28.17), [max]),
      ((3.82, 1.46), [min]),
    ),
  )
  // The section of the tilted torus through its axis: two circles of
  // radius r, the second 2r higher, so that the plane Π touches the first
  // from above at P and the second from below at Q.
  let r = 4.5
  let shift = 22.15
  let section(c1, axis-from, axis-to, line-to) = {
    let c2 = (c1.at(0) + shift, c1.at(1) + 2 * r)
    let level = c1.at(1) + r
    line(axis-from, axis-to, mark: scheme-mark)
    line((axis-from.at(0), level), (line-to, level))
    circle(c1, radius: r)
    circle(c2, radius: r)
    let (top1, bottom1) = ((c1.at(0), level), (c1.at(0), c1.at(1) - r))
    let (top2, bottom2) = ((c2.at(0), c2.at(1) + r), (c2.at(0), level))
    line(top1, top2)
    line(bottom1, bottom2)
    for p in (top1, bottom1, top2, bottom2) { spot(p) }
  }
  section((73.9, 52.6), (64.66, 42.7), (64.66, 77.1), 109.25)
  content((73.1, 60.4), [Седло])
  content((73.7, 55.0), $P$)
  content((96.1, 59.2), $Q$)
  content((97.5, 53.8), [Седло])
  content((96.0, 67.9), [max])
  content((73.7, 45.9), [min])
  content((107.85, 58.9), $Pi$)
  section((17.99, 12.01), (9.04, 1.65), (9.04, 34.2), 53.6)
  let eps = 2.5
  for level in (16.51 - eps, 16.51 + eps) {
    line((9.04, level), (50.4, level), stroke: (
      dash: (
        array: (
          1.6mm,
          0.9mm,
        ),
      ),
    ))
  }
  content((4.2, 19.0), $c + epsilon$)
  content((4.2, 16.5), $c$)
  content((4.2, 14.0), $c - epsilon$)
  content((53.0, 18.9), $Pi$)
  // The band between the planes c ± ε on the square of the torus: strips
  // of constant width along the diagonals, the level line c through the
  // saddles P and Q.
  let (x, y, s) = (64.66, 5.9, 28.4)
  line(
    ..x-band-outline((x, y), s, 0.28, 0.28),
    close: true,
    fill: stipple,
    stroke: none,
  )
  for hole in x-band-holes((x, y), s, 0.28, 0.28) { line(..hole) }
  line((x, y), (x + s, y + s))
  line((x, y + s), (x + s, y))
  rect((x, y), (x + s, y + s))
  // The arrowheads in the middles of the sides, as printed.
  let head = (symbol: "stealth", length: 2.6mm, width: 1.1mm, inset: 0.6mm)
  for level in (y, y + s) {
    mark((x + 0.57 * s, level), (x + s, level), ..head)
  }
  for column in (x, x + s) {
    mark((column, y + 0.53 * s), (column, y + s), ..head)
  }
  for p in ((x, y), (x + s, y), (x, y + s), (x + s, y + s)) { spot(p) }
  spot((x + s / 2, y + s / 2))
  content((x - 2.4, y + s), $Q$)
  content((x + s + 2.4, y + s), $Q$)
  content((x - 2.4, y), $Q$)
  content((x + s + 2.4, y), $Q$)
  content((x + s / 2, y + s / 2 - 3.3), $P$)
  content((x + s / 2 - 0.8, y + s + 2.5), $a$)
  content((x + s / 2 - 0.8, y - 2.4), $a$)
  content((x - 2.1, y + 13.4), $b$)
  content((x + s + 2.1, y + 13.4), $b$)
  content((x + 2.4, y - 4.7), [Тор])
})

// The square of side s with the band, its holes cut out and numbered, the
// pieces named; the band, as printed for the torus (рис. 124) and the
// Klein bottle (рис. 125, `right-back`).
#let band-side = 23.2
#let band-half = 0.26
#let band-depth = 0.27
#let band-cut-left = 39.6
// The holes cut out shrink towards the middles of their bases.
#let band-shrink = 0.9

#let band-scheme(right-back: false) = {
  import cetz.draw: *
  let (s, h, d) = (band-side, band-half, band-depth)
  set-style(stroke: scheme-line)
  // The square with the band.
  rect((0, 0), (s, s))
  for hole in x-band-holes((0, 0), s, h, d) { line(..hole) }
  line((0, 0), (s, s), ..dotted)
  line((0, s), (s, 0), ..dotted)
  side((0, s), (s, s))
  side((0, 0), (s, 0))
  side((0, 0), (0, s))
  if right-back { side((s, s), (s, 0)) } else { side((s, 0), (s, s)) }
  content((s / 2, s + 2.4), $b$)
  content((s / 2, -2.4), $b$)
  content((-2.4, s / 2), $a$)
  content((s + 2.4, s / 2), $a$)
  // The band cut out of the square, the holes apart from it.
  let x = band-cut-left
  line(..x-band-outline((x, 0), s, h, d), close: true)
  line((x, 0), (x + s, s), ..dotted)
  line((x, s), (x + s, 0), ..dotted)
  let holes = x-band-holes((x, 0), s, h, d)
  let shrunk = holes.map(((a, apex, b)) => {
    let m = ((a.at(0) + b.at(0)) / 2, (a.at(1) + b.at(1)) / 2)
    (a, apex, b).map(p => (
      m.at(0) + band-shrink * (p.at(0) - m.at(0)),
      m.at(1) + band-shrink * (p.at(1) - m.at(1)),
    ))
  })
  for (n, t) in (1, 3, 2, 4).zip((
    shrunk.at(1),
    shrunk.at(3),
    shrunk.at(2),
    shrunk.at(0),
  )) {
    line(..t, close: true)
    let (a, apex, b) = t
    content(
      (
        (a.at(0) + apex.at(0) + b.at(0)) / 3,
        (a.at(1) + apex.at(1) + b.at(1)) / 3,
      ),
      text(style: "italic", str(n)),
    )
  }
  // The named sides: the band from the corners to the holes, the bases of
  // the holes between.
  let (lo, hi) = ((0.5 - h) * s, (0.5 + h) * s)
  let (blo, bhi) = (
    (0.5 - band-shrink * h) * s,
    (0.5 + band-shrink * h) * s,
  )
  let across = ((0, lo), (blo, bhi), (hi, s))
  for ((a, b), name) in across.zip(($m$, $beta$, $n$)) {
    side((x + a, s), (x + b, s))
    content((x + (a + b) / 2, s + 2.6), name)
    side((x + a, 0), (x + b, 0))
    content((x + (a + b) / 2, -2.6), name)
  }
  let up = ((hi, s), (blo, bhi), (0, lo))
  for ((a, b), name) in up.zip(($d$, $alpha$, $c$)) {
    side((x, a), (x, b))
    content((x - 2.4, (a + b) / 2), name)
  }
  let right-names = ($d$, $alpha$, $c$)
  if right-back { right-names = right-names.rev() }
  for ((a, b), name) in up.zip(right-names) {
    if right-back { side((x + s, b), (x + s, a)) } else {
      side((x + s, a), (x + s, b))
    }
    content((x + s + 2.4, (a + b) / 2), name)
  }
  side((29.3, s / 2), (33.7, s / 2))
  side((68.2, s / 2), (72.1, s / 2))
  // The holes glued into two discs.
  content((91.1, 7.0), $+$)
  let q = 11.6
  rect((78.6, -6.8), (78.6 + q, -6.8 + q))
  line((78.6, -6.8), (78.6 + q, -6.8 + q))
  content((78.6 + q / 3, -6.8 + 2 * q / 3), text(style: "italic")[1])
  content((78.6 + 2 * q / 3, -6.8 + q / 3), text(style: "italic")[3])
  rect((92.4, -6.8), (92.4 + q, -6.8 + q))
  line((92.4, -6.8 + q), (92.4 + q, -6.8))
  content((92.4 + 2 * q / 3, -6.8 + 2 * q / 3), text(style: "italic")[2])
  content((92.4 + q / 3, -6.8 + q / 3), text(style: "italic")[4])
}

// Рис. 124. The torus.
#let torus-square-band() = drawing({
  import cetz.draw: *
  band-scheme()
  content((2.2, -6.5), [Тор])
  book-picture(
    "/assets/figures/torus-square-band.svg",
    23.63,
    corner: (80.1, 8.06),
  )
})

// Рис. 125. The Klein bottle.
#let klein-square-band() = drawing({
  import cetz.draw: *
  band-scheme(right-back: true)
  content((2.1, -5.3), $bb(K) L$)
  book-picture(
    "/assets/figures/klein-square-band.svg",
    35.21,
    corner: (74.7, 8.5),
  )
})

// ---------------------------------------------------------------------
// Рис. 126–129. Isotopies of the surface of genus three carrying one curve
// into the other.
#let curve-isotopy-first() = drawing(book-picture(
  "/assets/figures/curve-isotopy-first.svg",
  77.85,
))

#let curve-isotopy-second() = drawing(book-picture(
  "/assets/figures/curve-isotopy-second.svg",
  85.79,
))

#let curve-pairs-first() = drawing(book-picture(
  "/assets/figures/curve-pairs-first.svg",
  100.76,
))

#let curve-pairs-second() = drawing(book-picture(
  "/assets/figures/curve-pairs-second.svg",
  104.67,
))

// Рис. 130, 131. The topological man unlinks his hands; with a watch on
// one hand he cannot.
#let man-unlinks-hands() = drawing(book-picture(
  "/assets/figures/man-unlinks-hands.svg",
  110.82,
  labels: (
    (108.61, 127.22),
    (71.15, 127.03),
    (33.94, 126.92),
    (107.30, 73.70),
    (70.90, 73.48),
    (35.98, 73.29),
    (1.27, 72.66),
    (55.41, 21.55),
    (16.06, 21.34),
  ).map(at => (at, $approx$)),
))

#let man-with-watch() = drawing(book-picture(
  "/assets/figures/man-with-watch.svg",
  108.19,
  labels: (
    (
      (105.22, 122.04),
      (65.17, 121.81),
      (27.13, 121.60),
      (106.92, 66.86),
      (72.19, 66.61),
      (36.74, 66.36),
      (1.27, 66.10),
      (55.96, 21.93),
      (15.27, 21.55),
    ).map(at => (at, $approx$))
      + (((28.07, 140.16), [Часы]),)
  ),
))
