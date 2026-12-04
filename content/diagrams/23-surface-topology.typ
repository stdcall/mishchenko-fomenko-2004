// The figures of § 23: the five regular polyhedra, built from their
// vertices and faces in the views of the book; the surfaces with boundary,
// a free drawing set as a vector image with the labels of the book.
#import "common.typ": (
  book-picture, cetz, drawing, lettered-drawing, vec-add, vec-cross, vec-scale,
)

// ---------------------------------------------------------------------
// Рис. 97. The regular polyhedra: their vertices, centred at the origin,
// the length of their edges and their faces, each counterclockwise seen
// from outside.
#let golden = (1 + calc.sqrt(5)) / 2
#let tetrahedron = (
  vertices: ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)),
  edge: 2 * calc.sqrt(2),
  faces: ((2, 0, 1), (3, 0, 2), (2, 1, 3), (1, 0, 3)),
)
#let octahedron = (
  vertices: (
    (1, 0, 0),
    (-1, 0, 0),
    (0, 1, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 0, -1),
  ),
  edge: calc.sqrt(2),
  faces: (
    (3, 1, 5),
    (5, 0, 3),
    (4, 1, 3),
    (3, 0, 4),
    (2, 0, 5),
    (5, 1, 2),
    (4, 0, 2),
    (2, 1, 4),
  ),
)
// The cube: the vertices (±1, ±1, ±1), the first coordinate changing
// slowest.
#let cube-corners = (
  (-1, 1).map(x => (-1, 1).map(y => (-1, 1).map(z => (x, y, z))).join()).join()
)
#let cube = (
  vertices: cube-corners,
  edge: 2,
  faces: (
    (4, 0, 2, 6),
    (1, 0, 4, 5),
    (5, 4, 6, 7),
    (2, 0, 1, 3),
    (6, 2, 3, 7),
    (3, 1, 5, 7),
  ),
)
// The icosahedron: the vertices (0, a, b), (a, b, 0), (b, 0, a) for
// a = ±1, b = ±φ.
#let icosahedron = (
  vertices: (-1, 1)
    .map(a => (-golden, golden).map(b => ((0, a, b), (a, b, 0), (b, 0, a))))
    .join()
    .join(),
  edge: 2,
  faces: (
    (2, 0, 1),
    (6, 2, 4),
    (5, 0, 6),
    (6, 0, 2),
    (3, 1, 7),
    (7, 0, 5),
    (1, 0, 7),
    (2, 8, 4),
    (1, 8, 2),
    (3, 8, 1),
    (9, 8, 3),
    (4, 8, 9),
    (4, 9, 10),
    (4, 10, 6),
    (6, 10, 5),
    (5, 11, 7),
    (9, 3, 11),
    (11, 3, 7),
    (10, 9, 11),
    (5, 10, 11),
  ),
)
// The dodecahedron: the vertices of the cube and (0, a/φ, bφ),
// (a/φ, bφ, 0), (bφ, 0, a/φ) for a, b = ±1.
#let dodecahedron = (
  vertices: cube-corners
    + (-1, 1)
      .map(a => (-1, 1).map(b => (
        (0, a / golden, b * golden),
        (a / golden, b * golden, 0),
        (b * golden, 0, a / golden),
      )))
      .join()
      .join(),
  edge: 2 / golden,
  faces: (
    (5, 11, 1, 9, 15),
    (14, 8, 0, 10, 2),
    (16, 10, 0, 9, 1),
    (3, 12, 2, 10, 16),
    (15, 9, 0, 8, 4),
    (6, 13, 4, 8, 14),
    (5, 15, 4, 13, 19),
    (3, 16, 1, 11, 17),
    (17, 11, 5, 19, 7),
    (6, 14, 2, 12, 18),
    (19, 13, 6, 18, 7),
    (18, 12, 3, 17, 7),
  ),
)

// The point p of space turned by the angles (a, b, c): by a about the axis
// z, then by b about the axis x, then by c about the axis z.
#let turn-z(t, (x, y, z)) = (
  x * calc.cos(t) - y * calc.sin(t),
  x * calc.sin(t) + y * calc.cos(t),
  z,
)
#let turn-x(t, (x, y, z)) = (
  x,
  y * calc.cos(t) - z * calc.sin(t),
  y * calc.sin(t) + z * calc.cos(t),
)
#let turned(p, (a, b, c)) = turn-z(c, turn-x(b, turn-z(a, p)))

// The polyhedron `solid` with edges `edge` mm long, turned by `angles` and
// seen from above (the axis z towards the viewer), its centre at `centre`:
// the edges of the faces turned to the viewer.
#let polyhedron(solid, angles, edge, centre) = {
  let k = edge / solid.edge
  let points = solid.vertices.map(p => vec-scale(k, turned(p, angles)))
  let edges = ()
  for face in solid.faces {
    let (a, b, c) = face.slice(0, 3).map(i => points.at(i))
    let normal = vec-cross(
      vec-add(b, vec-scale(-1, a)),
      vec-add(c, vec-scale(-1, a)),
    )
    if normal.at(2) > 0 {
      for (i, j) in face.zip(face.slice(1) + (face.first(),)) {
        let key = (calc.min(i, j), calc.max(i, j))
        if key not in edges { edges.push(key) }
      }
    }
  }
  let at(p) = (centre.at(0) + p.at(0), centre.at(1) + p.at(1))
  for (i, j) in edges { cetz.draw.line(at(points.at(i)), at(points.at(j))) }
}

// The views of the book: the turns of the solids, their edges and centres
// (mm), fitted to the drawings. The icosahedron is seen along the planes of
// its faces (11, 3, 7) and (1, 0, 7), edge-on, as drawn: its outline has
// eight corners.
#let regular-polyhedra() = drawing({
  polyhedron(tetrahedron, (-118.8deg, 51.9deg, 168deg), 24.21, (13.9, 33.75))
  polyhedron(octahedron, (-14.2deg, 78.5deg, -178.4deg), 18.77, (39.24, 38.37))
  polyhedron(cube, (148.4deg, 58.9deg, -178.9deg), 16.42, (66.65, 38.48))
  polyhedron(
    dodecahedron,
    (-165.2deg, 124.5deg, 39.5deg),
    7.92,
    (29.23, 8.61),
  )
  polyhedron(
    icosahedron,
    (74.55deg, 124.89deg, -122.24deg),
    12.14,
    (53.87, 8.76),
  )
})

// ---------------------------------------------------------------------
// Рис. 98. Spheres with handles and with Möbius films, with holes: a
// vector image of the drawing.
#let surfaces-with-boundary() = lettered-drawing(book-picture(
  "/assets/figures/surfaces-with-boundary.svg",
  86.9,
  labels: (
    ((66.49, 97.77), [Ориентируемые]),
    ((13.48, 8.18), [Неориентируемые]),
    ((22.81, 73.82), $tilde.eq$),
    ((55.45, 73.82), $tilde.eq$),
    ((30.18, 25.79), $tilde.eq$),
    ((51.67, 25.79), $tilde.eq$),
  ),
))
