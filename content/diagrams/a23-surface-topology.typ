// The figures of the answers to § 23. The squares glued into surfaces, the
// triangulations, the lattices of the torus, the map on the projective
// plane and the utility graph on the Möbius band are built from their data;
// the surfaces cut and glued, the polygons cut from handled spheres and the
// graph on the torus are vector images of the drawings, with the labels of
// the book set over them.
#import "common.typ": book-picture, cetz, drawing, part-number, spot, thick-line
#import "a07-manifolds.typ": scheme-line, side
#import "a14-topology.typ": scatter
#import "../main-defs.typ": bf

// The vertices of the triangulations and the graphs: discs of 0.53 mm.
#let vertex(at) = spot(at, radius: 0.53mm)
// The names of the vertices of the graphs, italic letters.
#let vertex-name(body) = text(style: "italic", body)
// The double arrowheads of the second pair of glued sides.
#let double-mark = (
  end: ("stealth", "stealth"),
  length: 2.6mm,
  width: 1.1mm,
  inset: 0.6mm,
  sep: 0.4mm,
)
// The bold lines of the figures that stress a part of them.
#let bold-line = thick-line

// ---------------------------------------------------------------------
// Рис. 154. The torus, the sphere, the Klein bottle and the projective
// plane, each a square with its sides glued, cut along its diagonals:
// sides of 16.4 mm, 25 mm apart. The corners are 0–3 counterclockwise from
// the lower left; a side `(letter, from, to)` runs from corner to corner,
// its arrowhead at `to`.
#let glued-square(x, sides, name, name-at) = {
  import cetz.draw: *
  let s = 16.4
  let corners = ((x, 0), (x + s, 0), (x + s, s), (x, s))
  line(corners.at(0), corners.at(2))
  line(corners.at(1), corners.at(3))
  // The letter of a side, by the side it names.
  let places = (
    "01": (s / 2, -2.4),
    "12": (s + 1.3, s / 2 - 0.4),
    "23": (s / 2, s + 2),
    "03": (-1.5, s / 2 - 0.4),
  )
  for (letter, from, to) in sides {
    side(corners.at(from), corners.at(to))
    let (dx, dy) = places.at(str(calc.min(from, to)) + str(calc.max(from, to)))
    content((x + dx, dy), letter)
  }
  for corner in corners + ((x + s / 2, s / 2),) { vertex(corner) }
  content((x + name-at.at(0), name-at.at(1)), name)
}

#let square-triangulations() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  glued-square(
    0,
    (($a$, 0, 3), ($a$, 1, 2), ($b$, 3, 2), ($b$, 0, 1)),
    $T^2$,
    (12.9, -4.2),
  )
  glued-square(
    25,
    (($a$, 0, 3), ($b$, 1, 2), ($b$, 3, 2), ($a$, 0, 1)),
    $S^2$,
    (12.4, -4.4),
  )
  glued-square(
    50,
    (($a$, 0, 3), ($a$, 1, 2), ($b$, 3, 2), ($b$, 1, 0)),
    $bb(K) L^2$,
    (13.1, -4.5),
  )
  glued-square(
    75,
    (($a$, 0, 3), ($a$, 2, 1), ($b$, 3, 2), ($b$, 1, 0)),
    $RR P^2$,
    (13.3, -4.6),
  )
})

// ---------------------------------------------------------------------
// The vertices of a triangulation: each `(n, at, by)`, the vertex n at `at`
// with its number moved by `by` from it.
#let numbered-vertices(vertices) = {
  import cetz.draw: *
  for (n, at, by) in vertices {
    vertex(at)
    content((at.at(0) + by.at(0), at.at(1) + by.at(1)), part-number(n))
  }
}

// Рис. 155. The torus triangulated by 14 triangles with 7 vertices 0–6: a
// square of side 39.6 mm, its sides divided in thirds, two vertices inside
// at half its height. The book numbers the middle vertex of the lower side
// 3; it is the vertex 5 of the upper side, glued to it.
#let torus-triangulation() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  let s = 39.6
  let (t, m) = (s / 3, s / 2)
  let p = (
    corner: ((0, 0), (s, 0), (s, s), (0, s)),
    top1: (t, s),
    top5: (2 * t, s),
    bottom1: (t, 0),
    bottom5: (2 * t, 0),
    left3: (0, 2 * t),
    left2: (0, t),
    right3: (s, 2 * t),
    right2: (s, t),
    six: (t, m),
    zero: (2 * t, m),
  )
  side((0, 0), (0, s))
  side((s, 0), (s, s))
  side((0, s), (s, s))
  side((0, 0), (s, 0))
  for (a, b) in (
    ("left3", "top1"),
    ("left3", "top5"),
    ("left3", "six"),
    ("left2", "six"),
    ("six", "bottom1"),
    ("six", "zero"),
    ("six", "top5"),
    ("zero", "top5"),
    ("zero", "right3"),
    ("zero", "right2"),
    ("zero", "bottom1"),
    ("bottom1", "right2"),
    ("bottom5", "right2"),
  ) { line(p.at(a), p.at(b)) }
  // The diagonals from the corners through 6 and 0.
  line((0, 0), p.six)
  line((s, s), p.zero)
  numbered-vertices((
    (4, (0, 0), (-0.25, -2.1)),
    (4, (s, 0), (-0.15, -2.2)),
    (4, (s, s), (0.1, 2.15)),
    (4, (0, s), (0.05, 2.25)),
    (1, p.top1, (0.15, 2.2)),
    (5, p.top5, (0, 2.1)),
    (1, p.bottom1, (-0.15, -2.2)),
    (5, p.bottom5, (0, -2.2)),
    (2, p.left2, (-1.5, 0)),
    (3, p.right3, (1.5, 0.2)),
    (2, p.right2, (1.35, -0.1)),
    (6, p.six, (1.2, -2.2)),
    (0, p.zero, (0.05, -2.2)),
  ))
  // The vertex 3 of the left side is not numbered.
  vertex(p.left3)
  content((-4.6, m), $a$)
  content((s + 3.6, m), $a$)
  content((m - 0.2, s + 4.2), $b$)
  content((m - 0.65, -3.9), $b$)
})

// ---------------------------------------------------------------------
// Рис. 156. The torus triangulated by 14 triangles: a piece of the lattice
// of equilateral triangles of side 12.12 mm, each vertex `(a, r)` in the
// row r at a steps from the vertex 0.
#let torus-triangulation-other() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  let d = 12.12
  let at((a, r)) = (a * d, r * d * calc.sqrt(3) / 2)
  for (from, to) in (
    ((-1.5, 1), (1.5, 1)),
    ((-2, 0), (2, 0)),
    ((-1.5, -1), (1.5, -1)),
    ((0, 2), (-1.5, -1)),
    ((0, 2), (1.5, -1)),
    ((-1.5, 1), (0, -2)),
    ((1.5, 1), (0, -2)),
    ((-0.5, 1), (0.5, -1)),
    ((0.5, 1), (-0.5, -1)),
    ((1.5, 1), (2, 0)),
    ((-2, 0), (-1.5, -1)),
  ) { line(at(from), at(to)) }
  numbered-vertices((
    (2, (0, 2), (0.1, 1.65)),
    (3, (-1.5, 1), (-0.4, -2.05)),
    (5, (-0.5, 1), (-0.3, -2.25)),
    (4, (0.5, 1), (-0.35, -2.1)),
    (1, (1.5, 1), (-0.2, -2.15)),
    (2, (-2, 0), (-0.9, -2.1)),
    (6, (-1, 0), (-0.3, -2.55)),
    (0, (0, 0), (-0.45, -2.45)),
    (3, (1, 0), (2.9, -2.3)),
    (5, (2, 0), (-0.4, -2.35)),
    (4, (-1.5, -1), (-1.95, -2.2)),
    (1, (-0.5, -1), (-0.85, -2.3)),
    (2, (0.5, -1), (0.15, -2.35)),
    (6, (1.5, -1), (1, -2.45)),
    (5, (0, -2), (-0.5, -1.95)),
  ).map(((n, v, by)) => (n, at(v), by)))
})

// Рис. 157. The projective plane triangulated by 10 triangles with 6
// vertices: a square of side 34.6 mm, its opposite sides glued crosswise,
// and a square on its diagonals inside, 6.22 mm from its centre to its
// corners. The edge 4 6 crosses the glued left and right sides at their
// midpoints, which are glued to each other; these sides are not an edge.
// The book has no edge 4 6: there the left and right sides are a second
// edge 1 2 besides the upper and lower sides, with the triangles 1 2 4,
// 1 2 6 in place of 1 4 6, 2 4 6, and the triangulation is not правильная.
#let projective-triangulation() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  let s = 34.6
  let (c, r) = (s / 2, 6.22)
  let p = (
    one: (0, s),
    two: (s, s),
    one-back: (s, 0),
    two-back: (0, 0),
    three: (c, c + r),
    four: (c + r, c),
    five: (c, c - r),
    six: (c - r, c),
    left-middle: (0, c),
    right-middle: (s, c),
  )
  side(p.one, p.two)
  line(p.two, p.one-back, mark: double-mark)
  side(p.one-back, p.two-back)
  line(p.two-back, p.one, mark: double-mark)
  for (a, b) in (
    ("one", "three"),
    ("one", "six"),
    ("two", "three"),
    ("two", "four"),
    ("one-back", "four"),
    ("one-back", "five"),
    ("two-back", "six"),
    ("two-back", "five"),
    ("three", "four"),
    ("four", "five"),
    ("five", "six"),
    ("six", "three"),
    ("three", "five"),
    ("four", "right-middle"),
    ("six", "left-middle"),
  ) { line(p.at(a), p.at(b)) }
  numbered-vertices((
    (1, p.one, (-1.15, 2.55)),
    (2, p.two, (0.8, 2.45)),
    (1, p.one-back, (0.75, -1.95)),
    (2, p.two-back, (-1.3, -1.95)),
    (3, p.three, (0.1, 2.1)),
    (4, p.four, (2.35, 1.55)),
    (5, p.five, (-0.25, -1.85)),
    (6, p.six, (-2.85, 1.55)),
  ))
})

// ---------------------------------------------------------------------
// Рис. 158. The lattice of triangles of the plane in a strip: two rows of
// 12 vertices 8.49 mm apart, the upper row 7.5 mm above the lower and
// shifted by half a step. The vectors e₁ = 7 steps along the row and e₂ =
// 4,5 steps and a row up span the lattice of the torus; their
// parallelogram is stippled. Each vertex is numbered by its class, the
// vertex k of the lower row k mod 7.
#let torus-lattices() = drawing({
  import cetz.draw: *
  let (d, h) = (8.49, 7.5)
  let low(k) = (k * d, 0)
  let high(j) = ((j + 0.5) * d, h)
  line(
    low(0),
    low(7),
    high(11),
    high(4),
    close: true,
    fill: scatter(),
    stroke: none,
  )
  set-style(stroke: scheme-line)
  line(low(0), low(11))
  line(high(0), high(11))
  for k in range(12) {
    line(low(k), high(k))
    if k < 11 { line(high(k), low(k + 1)) }
  }
  line(low(7), high(11))
  let vector = (
    stroke: bold-line,
    mark: (end: "stealth", length: 3.2mm, width: 1.3mm, inset: 0.7mm),
  )
  line(low(0), low(7), ..vector)
  line(low(0), high(4), ..vector)
  for k in range(8) { vertex(low(k)) }
  for j in range(4, 12) { vertex(high(j)) }
  for k in range(7) {
    content((k * d - 0.2, -2.15), part-number(k))
  }
  for j in range(4, 12) {
    content((high(j).at(0) + 0.15, h + 1.8), part-number(calc.rem(j - 4, 7)))
  }
  content((35.45, 8.95), $bf(e)_2$)
  content((58.4, -2.8), $bf(e)_1$)
  content((48.3, -7.75), [7 вершин, 14 треугольников])
})

// ---------------------------------------------------------------------
// Рис. 159. A map of six countries on the projective plane, each country
// bordering on the five others: a rectangle of 45.2 × 33.4 mm, its
// opposite sides glued crosswise. The borders are free curves through the
// points read from the drawing; where a border crosses a side, it goes on
// from the point glued to it.
#let map-borders = (
  (
    (16.1, 33.4),
    (16.4, 32.1),
    (17.1, 30.9),
    (18.6, 30.0),
    (20.8, 29.5),
    (21.8, 28.9),
    (21.9, 27.4),
    (22.5, 26.3),
    (24.5, 25.8),
  ),
  ((24.5, 25.8), (28.0, 25.7), (32.0, 25.5), (36.1, 25.3)),
  ((24.5, 25.8), (24.4, 23.9), (23.8, 22.4), (22.6, 21.0)),
  (
    (36.1, 25.3),
    (38.0, 26.2),
    (40.0, 27.6),
    (41.7, 28.6),
    (43.7, 29.1),
    (45.0, 29.9),
    (45.2, 30.4),
  ),
  (
    (36.1, 25.3),
    (38.3, 24.4),
    (39.4, 21.9),
    (39.6, 18.9),
    (39.3, 15.9),
    (38.6, 13.9),
    (37.1, 12.6),
  ),
  (
    (0, 27.9),
    (0.9, 26.4),
    (2.4, 25.3),
    (4.6, 25.1),
    (7.4, 25.0),
    (9.9, 24.1),
    (11.9, 22.4),
    (13.1, 20.9),
    (14.0, 19.6),
  ),
  ((14.0, 19.6), (14.3, 17.4), (14.2, 15.7), (14.1, 14.2)),
  ((14.0, 19.6), (16.3, 20.8), (19.1, 21.5), (22.6, 21.0)),
  (
    (22.6, 21.0),
    (25.1, 20.2),
    (28.0, 19.8),
    (30.8, 19.7),
    (31.8, 18.7),
    (32.2, 16.9),
  ),
  (
    (32.2, 16.9),
    (32.3, 15.2),
    (32.0, 13.0),
    (31.0, 11.3),
    (29.0, 11.2),
    (26.3, 11.7),
    (24.1, 12.6),
    (23.1, 13.0),
  ),
  ((14.1, 14.2), (15.1, 13.0), (16.8, 12.6), (20.1, 12.9), (23.1, 13.0)),
  (
    (14.1, 14.2),
    (12.9, 12.6),
    (10.9, 11.2),
    (8.6, 9.7),
    (7.1, 7.7),
    (5.9, 6.0),
    (4.4, 4.7),
    (2.4, 4.1),
    (0.6, 3.6),
    (0, 3.0),
  ),
  ((23.1, 13.0), (24.1, 11.2), (24.8, 8.7), (25.3, 6.3)),
  ((25.3, 6.3), (26.1, 4.2), (27.5, 1.7), (29.1, 0)),
  (
    (25.3, 6.3),
    (26.3, 6.0),
    (27.1, 5.0),
    (28.0, 4.3),
    (30.0, 4.2),
    (31.5, 5.0),
    (32.8, 6.2),
    (34.3, 8.0),
  ),
  (
    (32.2, 16.9),
    (33.3, 17.4),
    (35.3, 16.9),
    (36.6, 15.4),
    (37.0, 13.7),
    (37.1, 12.6),
  ),
  ((37.1, 12.6), (36.8, 11.2), (35.8, 10.0), (34.8, 9.0), (34.3, 8.0)),
  (
    (34.3, 8.0),
    (34.9, 6.8),
    (36.5, 6.4),
    (40.0, 6.5),
    (43.5, 6.4),
    (44.9, 5.8),
    (45.2, 5.5),
  ),
)
// The numbers of the countries and their places; the countries 2, 3 and 4
// meet the sides and are cut in two.
#let map-countries = (
  (4, (10.4, 28.7)),
  (2, (28.8, 30.0)),
  (5, (32.3, 22.3)),
  (3, (5.4, 16.4)),
  (1, (20.5, 17.6)),
  (3, (42.0, 17.2)),
  (6, (29.5, 8.5)),
  (2, (14.1, 5.5)),
  (4, (35.8, 3.0)),
)

#let projective-map() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  let (w, h) = (45.23, 33.38)
  side((0, 0), (0, h))
  side((w, h), (w, 0))
  line((0, h), (w, h), mark: double-mark)
  line((w, 0), (0, 0), mark: double-mark)
  for border in map-borders { hobby(..border) }
  for (n, at) in map-countries { content(at, part-number(n)) }
})

// ---------------------------------------------------------------------
// Рис. 160–163. Surfaces glued, cut and deformed: vector images of the
// drawings with the labels of the book. Some numbers of Рис. 162 and 163
// touch the lines of the drawing and stay in the image.
#let torus-projective-homeomorphisms() = drawing(book-picture(
  "/assets/figures/torus-projective-homeomorphisms.svg",
  97.72,
  labels: (
    ((35.32, 17.45), $tilde.eq$),
    ((67.34, 17.49), $tilde.eq$),
  ),
))

#let klein-two-moebius() = drawing(book-picture(
  "/assets/figures/klein-two-moebius.svg",
  60.14,
))

#let pretzel-octagon() = drawing(book-picture(
  "/assets/figures/pretzel-octagon.svg",
  95.2,
  labels: (
    ((43.35, 81.70), part-number(1)),
    ((55.21, 81.56), part-number(3)),
    ((35.76, 73.63), part-number(8)),
    ((62.43, 73.99), part-number(2)),
    ((35.57, 62.75), part-number(6)),
    ((62.22, 62.98), part-number(4)),
    ((42.75, 54.70), part-number(7)),
    ((54.55, 54.57), part-number(5)),
    ((34.59, 46.39), part-number(1)),
    ((40.46, 42.58), part-number(2)),
    ((25.12, 40.48), part-number(8)),
    ((12.37, 37.04), part-number(6)),
    ((4.02, 33.62), part-number(7)),
    ((29.15, 34.21), part-number(4)),
    ((15.79, 31.41), part-number(5)),
    ((65.36, 41.44), part-number(3)),
    ((58.48, 39.10), part-number(2)),
    ((51.42, 33.49), part-number(4)),
    ((29.01, 28.18), part-number(7)),
    ((91.25, 40.20), part-number(3)),
    ((83.98, 38.04), part-number(2)),
    ((64.56, 31.05), part-number(6)),
    ((70.29, 30.68), part-number(4)),
    ((65.45, 28.47), part-number(5)),
    ((52.51, 24.86), part-number(7)),
    ((12.90, 15.26), part-number(7)),
    ((22.86, 6.63), part-number(4)),
    ((34.59, 2.76), part-number(3)),
    ((71.93, 11.58), part-number(8)),
    ((64.77, 5.76), part-number(6)),
    ((70.70, 6.01), part-number(4)),
  ),
))

#let genus-three-twelve-gon() = drawing(book-picture(
  "/assets/figures/genus-three-twelve-gon.svg",
  80.32,
  labels: (
    ((16.57, 68.78), part-number(12)),
    ((23.25, 68.78), part-number(1)),
    ((9.84, 65.00), part-number(10)),
    ((29.79, 65.32), part-number(3)),
    ((6.33, 58.37), part-number(11)),
    ((33.62, 59.24), part-number(2)),
    ((6.65, 50.98), part-number(9)),
    ((33.68, 51.44), part-number(4)),
    ((9.92, 44.90), part-number(8)),
    ((30.45, 45.22), part-number(5)),
    ((16.15, 40.99), part-number(6)),
    ((23.95, 40.93), part-number(7)),
    ((58.78, 63.85), part-number(1)),
    ((57.03, 59.09), part-number(12)),
    ((67.19, 49.55), part-number(4)),
    ((51.32, 45.20), part-number(9)),
    ((68.17, 45.20), part-number(6)),
    ((19.17, 29.01), part-number(1)),
    ((17.36, 14.66), part-number(8)),
    ((24.90, 15.28), part-number(6)),
    ((17.96, 6.03), part-number(7)),
    ((52.00, 23.14), part-number(8)),
    ((51.83, 20.57), part-number(7)),
    ((68.51, 21.23), part-number(1)),
    ((58.16, 12.01), part-number(4)),
    ((60.26, 12.37), part-number(3)),
    ((56.76, 8.97), part-number(5)),
  ),
))

// ---------------------------------------------------------------------
// The houses of the graphs are black squares, the wells white ones, 1.57 mm
// wide.
#let house(at) = cetz.draw.rect(
  (rel: (-0.785, -0.785), to: at),
  (rel: (0.785, 0.785), to: at),
  fill: black,
  stroke: none,
)
#let well(at) = cetz.draw.rect(
  (rel: (-0.65, -0.65), to: at),
  (rel: (0.65, 0.65), to: at),
  fill: white,
)

// Рис. 164. The utility graph on the Möbius band: a rectangle of 50.6 ×
// 33.6 mm, its upright sides glued crosswise (the point at the height y of
// the left side to the point at the height 33.6 − y of the right one). The
// houses and the wells 8.1 mm apart; the edges free curves through the
// points read from the drawing, the edges 1–4 crossing the glued sides.
#let utility-graph-moebius() = drawing({
  import cetz.draw: *
  set-style(stroke: scheme-line)
  let (w, h) = (50.57, 33.65)
  let houses = ((15.1, 21.2), (23.2, 21.2), (31.3, 21.2))
  let wells = ((15.1, 12.9), (23.2, 12.9), (31.3, 12.9))
  line((0, h), (w, h))
  line((0, 0), (w, 0))
  side((0, 0), (0, h))
  side((w, h), (w, 0))
  for edge in (
    ((15.1, 21.2), (14.6, 17.5), (14.7, 15.5), (15.1, 12.9)),
    ((23.2, 21.2), (23.8, 18.1), (23.6, 15.5), (23.2, 12.9)),
    ((31.3, 21.2), (30.7, 18.1), (30.6, 15.5), (31.3, 12.9)),
    (
      (15.1, 12.9),
      (17.3, 13.6),
      (18.9, 16.1),
      (20.3, 19.2),
      (21.8, 20.9),
      (23.2, 21.2),
    ),
    (
      (23.2, 21.2),
      (25.2, 20.4),
      (26.7, 17.9),
      (28.1, 15.2),
      (29.5, 13.5),
      (31.3, 12.9),
    ),
    // 1.
    (
      (31.3, 21.2),
      (31.2, 25.0),
      (30.3, 28.3),
      (27.5, 29.8),
      (23.3, 30.2),
      (17.2, 29.6),
      (8.1, 28.3),
      (2.7, 27.4),
      (0, 27.0),
    ),
    (
      (w, 6.6),
      (48.6, 6.7),
      (45.7, 5.9),
      (39.7, 3.9),
      (34.2, 3.4),
      (27.5, 3.9),
      (21.5, 5.2),
      (16.9, 8.2),
      (15.5, 10.7),
      (15.1, 12.9),
    ),
    // 2.
    (
      (31.3, 21.2),
      (30.7, 24.4),
      (29.0, 26.4),
      (24.5, 27.0),
      (20.3, 26.8),
      (14.2, 25.6),
      (8.1, 24.1),
      (3.3, 22.9),
      (0, 22.6),
    ),
    (
      (w, 11.0),
      (48.6, 10.9),
      (44.5, 9.5),
      (38.4, 7.0),
      (33.6, 6.2),
      (28.1, 7.0),
      (24.5, 9.0),
      (23.4, 10.8),
      (23.2, 12.9),
    ),
    // 3.
    (
      (15.1, 21.2),
      (12.4, 21.0),
      (9.9, 20.1),
      (7.5, 17.9),
      (6.0, 14.9),
      (4.5, 12.0),
      (2.1, 9.9),
      (0, 9.0),
    ),
    (
      (w, 24.7),
      (48.1, 24.5),
      (45.7, 22.9),
      (43.3, 19.9),
      (41.5, 16.3),
      (39.7, 12.6),
      (37.8, 9.7),
      (34.8, 8.5),
      (30.0, 8.7),
      (25.7, 9.9),
      (23.8, 11.7),
      (23.2, 12.9),
    ),
    // 4.
    (
      (15.1, 21.2),
      (14.2, 20.1),
      (12.4, 17.9),
      (10.6, 14.3),
      (8.7, 10.7),
      (6.9, 7.2),
      (4.5, 4.7),
      (2.1, 3.5),
      (0, 3.1),
    ),
    (
      (w, 30.6),
      (48.6, 30.5),
      (46.3, 29.5),
      (43.9, 26.4),
      (41.5, 22.2),
      (39.1, 17.9),
      (37.2, 15.5),
      (34.8, 13.8),
      (32.4, 13.0),
      (31.3, 12.9),
    ),
  ) { hobby(..edge) }
  for at in houses { house(at) }
  for at in wells { well(at) }
  for (n, y) in ((1, 26.9), (2, 22.6), (3, 9.0), (4, 3.1)) {
    content((-1.3, y), part-number(n))
    content((w + 1.2, h - y), part-number(n))
  }
  content((34.3, 21.0), vertex-name[Д])
  content((12.2, 12.9), vertex-name[К])
})

// Рис. 165. The utility graph on the Möbius band, more symmetric: a hexagon
// of the lattice of equilateral triangles of side 6.906 mm, with the sides
// 3, 4, 3, 4, 3, 4 steps long, its three short sides glued; the houses and
// the wells on them. A point `(a, r)` is a steps along the bottom and r
// steps up the side at 60° from the lower left corner. The edges are thin;
// the bold lines are the triangle (0, 0), (4, 0), (0, 4) and the long sides
// of the hexagon. Outside the triangle the lines across it are dashed.
#let utility-graph-moebius-symmetric() = drawing({
  import cetz.draw: *
  let u = 6.906
  // The rows are 6.096 mm apart, a little more than in an exact lattice.
  let at((a, r)) = ((a + r / 2) * u, r * 6.096)
  let bold = (stroke: bold-line)
  let dashed = (stroke: (dash: (array: (1.2mm, 0.65mm))))
  set-style(stroke: scheme-line)
  for (from, to) in (
    ((-3, 7), (0, 7)),
    ((-3, 3), (0, 0)),
    ((4, 0), (4, 3)),
    ((-2, 2), (-2, 7)),
    ((-1, 1), (-1, 7)),
    ((0, 5), (4, 1)),
    ((0, 6), (4, 2)),
    ((0, 2), (2, 2)),
    ((0, 1), (3, 1)),
  ) { line(at(from), at(to)) }
  for (from, to) in (
    ((-3, 7), (0, 4)),
    ((-2, 7), (0, 5)),
    ((-1, 7), (0, 6)),
    ((-3, 3), (0, 3)),
    ((1, 3), (4, 3)),
    ((-2, 2), (0, 2)),
    ((2, 2), (4, 2)),
    ((-1, 1), (0, 1)),
    ((3, 1), (4, 1)),
  ) { line(at(from), at(to), ..dashed) }
  for (from, to) in (
    ((-3, 7), (-3, 3)),
    ((0, 7), (4, 3)),
    ((0, 0), (4, 0)),
    ((0, 0), (0, 7)),
    ((0, 4), (4, 0)),
    ((0, 3), (1, 3)),
  ) { line(at(from), at(to), ..bold) }
  for (name, v, by) in (
    ([Д], (-2, 7), (0, 2.1)),
    ([К], (-1, 7), (0, 2.2)),
    ([К], (-2, 2), (-1.5, -0.4)),
    ([Д], (-1, 1), (-1.85, -0.8)),
    ([Д], (4, 2), (1.5, -0.7)),
    ([К], (4, 1), (1.6, -0.55)),
  ) {
    let p = at(v)
    vertex(p)
    content((p.at(0) + by.at(0), p.at(1) + by.at(1)), vertex-name(name))
  }
})

// Рис. 166. A sphere with three Möbius films and a hole, in space without
// self-intersections: a vector image of the drawing.
#let punctured-nonorientable() = drawing(book-picture(
  "/assets/figures/punctured-nonorientable.svg",
  68.21,
))

// Рис. 167. The graph «4 houses and 4 wells» on the torus: a vector image
// of the drawing, the numbers of the glued points of the sides and the
// names of the vertices set over it.
#let four-four-graph-torus() = drawing(book-picture(
  "/assets/figures/four-four-graph-torus.svg",
  76.63,
  labels: (
    ((9.95, 51.23), part-number(1)),
    ((14.69, 51.21), part-number(2)),
    ((20.91, 51.21), part-number(3)),
    ((25.17, 51.14), part-number(5)),
    ((31.50, 51.10), part-number(6)),
    ((37.62, 51.19), part-number(7)),
    ((46.55, 51.08), part-number(8)),
    ((53.43, 51.10), part-number(9)),
    ((60.63, 51.04), part-number(10)),
    ((64.56, 51.06), part-number(11)),
    ((2.79, 44.45), part-number(1)),
    ((2.62, 41.38), part-number(2)),
    ((2.58, 32.96), part-number(3)),
    ((2.58, 30.36), part-number(4)),
    ((73.12, 44.12), part-number(1)),
    ((72.99, 41.05), part-number(2)),
    ((72.90, 32.58), part-number(3)),
    ((72.90, 29.97), part-number(4)),
    ((18.84, 34.34), vertex-name[Д]),
    ((18.71, 24.89), vertex-name[К]),
    ((9.44, 2.96), part-number(1)),
    ((14.23, 2.98), part-number(2)),
    ((20.45, 2.94), part-number(3)),
    ((24.70, 2.88), part-number(5)),
    ((30.99, 2.88), part-number(6)),
    ((37.11, 2.92), part-number(7)),
    ((46.04, 2.86), part-number(8)),
    ((52.92, 2.84), part-number(9)),
    ((60.10, 2.75), part-number(10)),
    ((64.03, 2.79), part-number(11)),
  ),
))
