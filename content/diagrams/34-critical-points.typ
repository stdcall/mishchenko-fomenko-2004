// The figures of § 34. The Reeb graphs, the axes, the molecules and the
// tables of atoms are built from their data; the torus and the pretzel with
// their levels and the atoms (except the disc A) are vector images of the
// drawings.
#import "common.typ": (
  book-picture, cetz, lettered-drawing, spot, stipple, thick-line,
)

// The lines of the graphs and the molecules are bold, as printed.
#let graph-line = thick-line
// The arrowheads of the axes: long and narrow, filled.
#let axis-mark = (end: "stealth", length: 3.5mm, width: 1.8mm, inset: 0.4mm)
// The critical points: discs of 0.9 mm.
#let critical(at) = spot(at, radius: 0.9mm)

// A lens of a graph or a molecule: two arcs from `top` to `bottom`, the
// points `offset` mm to each side of them, bulging `bulge` mm to each side
// of the line between them.
#let lens(top, bottom, bulge, offset: 0) = {
  let (x0, y0) = top
  let (x1, y1) = bottom
  for side in (-1, 1) {
    cetz.draw.arc-through(
      (x0 + side * offset, y0),
      ((x0 + x1) / 2 + side * bulge, (y0 + y1) / 2),
      (x1 + side * offset, y1),
    )
  }
}

// A graph through `points` from top to bottom: the pieces with the indices
// in `lenses` are lenses bulging `bulge` mm, the others segments.
#let reeb-graph(points, lenses, bulge) = {
  for i in range(points.len() - 1) {
    if i in lenses {
      lens(points.at(i), points.at(i + 1), bulge)
    } else { cetz.draw.line(points.at(i), points.at(i + 1)) }
  }
  for p in points { critical(p) }
}

// A molecule on the vertical x: the letters `(name, y)` from top to bottom,
// joined by segments from `gap` mm below a letter to `gap` mm above the
// next, or, for the indices in `lenses`, by lenses: arcs from `gap` mm below
// a letter, `offset` mm aside, to the sides of the next letter, bulging
// `bulge` mm.
#let molecule(x, atoms, lenses, bulge, gap: 1.5, offset: 1.4) = {
  import cetz.draw: content, line
  for i in range(atoms.len() - 1) {
    let (_, y0) = atoms.at(i)
    let (_, y1) = atoms.at(i + 1)
    if i in lenses {
      lens((x, y0 - gap), (x, y1 + 0.3), bulge, offset: offset)
    } else { line((x, y0 - gap), (x, y1 + gap)) }
  }
  for (name, y) in atoms { content((x, y), name) }
}

// ---------------------------------------------------------------------
// Рис. 109. The Reeb graphs of the height on the torus and on the pretzel:
// the graph, the surface with its levels, the arrow, the axis of the
// height and the molecule, in mm from the lower left corner of the figure.
#let reeb-graphs() = lettered-drawing({
  import cetz.draw: content, line, set-style
  set-style(stroke: (thickness: graph-line))
  // The torus.
  reeb-graph(((10, 113.3), (10, 102), (10, 88.7), (9.8, 77.1)), (1,), 3.5)
  book-picture(
    "/assets/figures/height-torus-levels.svg",
    19.26,
    corner: (19.26, 75.87),
  )
  line((41.4, 96), (47.5, 96), mark: axis-mark)
  line((53.1, 77), (53.1, 114.7), mark: axis-mark)
  content((51.3, 112.6), $f$)
  molecule(
    69.6,
    (($A$, 113.8), ($B$, 102.3), ($B$, 89.4), ($A$, 77.5)),
    (1,),
    3.5,
  )
  // The pretzel.
  reeb-graph(
    (
      (9.8, 60.2),
      (9.7, 53.3),
      (9.7, 44.2),
      (9.5, 28.6),
      (9.5, 19.4),
      (
        9.5,
        12.6,
      ),
    ),
    (1, 3),
    2.3,
  )
  book-picture(
    "/assets/figures/height-pretzel-levels.svg",
    18.2,
    corner: (19.9, 13),
  )
  line((41, 35.7), (47.2, 35.7), mark: axis-mark)
  line((52.6, 12.3), (52.6, 61.6), mark: axis-mark)
  content((50.6, 59.3), $f$)
  molecule(
    69.1,
    (
      ($A$, 60.2),
      ($B$, 53.4),
      ($B$, 44.6),
      ($B$, 28.6),
      ($B$, 19.6),
      ($A$, 11.8),
    ),
    (1, 3),
    2.3,
    offset: 1.2,
  )
})

// ---------------------------------------------------------------------
// Рис. 110–112. The tables of atoms: the number, the atom, the atom with
// its edges, the molecule, the surface. The columns are as printed. The
// heights and the places in a cell (in mm from its top left corner, y down)
// are as measured, at a vertical scale 7 % larger than the horizontal one;
// `table-scale` brings them to the heights of the book, where a table with
// its caption fills the type area. It corrects these measurements, not the
// layout: unscaled, Рис. 112 is 171.6 mm high, taller than the type area,
// and a float that tall runs over the foot margin unnoticed.
#let table-scale = 0.935
#let table-rule = 1pt
#let table-columns = (8.8, 42.9, 21.2, 21, 15.3)

// A cell `width` × `height` mm (the height as in the book) drawn in CeTZ,
// with `body` in its coordinates: (x, y) is (x mm, y mm × table-scale down).
#let cell-drawing(width, height, body) = lettered-drawing({
  import cetz.draw: rect, set-style
  set-style(stroke: (thickness: graph-line))
  rect((0, 0), (width, -height * table-scale), stroke: none)
  body
})
#let place-at(x, y) = (x, -y * table-scale)

// The atom of a row: a picture `file` cut `width` × `height` mm at
// (left, top) of the cell, shrunk about its centre to the table's scale,
// with the lines of text `(baseline, words)`.
#let atom-cell(height, file: none, at: none, size: none, words: ()) = {
  cell-drawing(table-columns.at(1), height, {
    import cetz.draw: content
    if file != none {
      let (left, top) = at
      let (w, h) = size
      book-picture(
        "/assets/figures/" + file + ".svg",
        w * table-scale,
        corner: place-at(left + w * (1 - table-scale) / 2, top),
        anchor: "north-west",
      )
    }
    for (baseline, line) in words {
      content(
        place-at(table-columns.at(1) / 2, baseline),
        text(size: 9pt, bottom-edge: "baseline", line),
        anchor: "south",
        padding: 0,
      )
    }
  })
}

// The atom A: a stippled disc with its minimum, centre (x, y), radius r.
#let atom-disc(height, x, y, r, words: ()) = {
  cell-drawing(table-columns.at(1), height, {
    import cetz.draw: circle, content
    let centre = place-at(x, y)
    circle(centre, radius: r * table-scale, fill: stipple)
    circle(centre, radius: 1.6 * table-scale, fill: black, stroke: none)
    for (baseline, line) in words {
      content(
        place-at(table-columns.at(1) / 2, baseline),
        text(size: 9pt, bottom-edge: "baseline", line),
        anchor: "south",
        padding: 0,
      )
    }
  })
}

// An atom with its edges in the column `column` (2: alone, 3: with the
// atoms A at the free ends): the letter `name` at (x, y), `up` and `down`
// edges (1–3, fanning out), 13.7 mm long; the edges start `gap` mm from
// the letter. Where the letter A at the end would come nearer to the rule
// of the row than the common gap of the lettering, the edges on that side
// are shorter, in both columns alike.
#let atom-edges(
  column,
  height,
  x,
  y,
  name,
  up: 1,
  down: 1,
  gap: (3.4, 3.1),
  ends: false,
) = {
  cell-drawing(table-columns.at(column), height, {
    import cetz.draw: content, line
    let spreads = ((0,), (-1, 1), (-1, 0, 1))
    // The least distance of the centre of an end letter from the rule, in
    // the measures of the book: the gap, half the rule, half a capital.
    let margin = (1 + table-rule / 2 / 1mm + 1.11) / table-scale
    for (count, sign, start, room) in (
      (up, -1, gap.at(0), y),
      (down, 1, gap.at(1), height - y),
    ) {
      let length = calc.min(13.7, room - start - 2.1 - margin)
      if count > 0 {
        for t in spreads.at(count - 1) {
          let near = (x + 0.86 * t, y + sign * start)
          let far = (
            x + (if count == 3 { 4.6 } else { 3.93 }) * t,
            y + sign * (start + length),
          )
          if count == 1 { far.at(0) = x }
          if count == 1 { near.at(0) = x }
          line(place-at(..near), place-at(..far))
          if ends {
            let end = (
              x + (if count == 1 { 0 } else { 4.1 * t }),
              far.at(1) + sign * 2.1,
            )
            content(place-at(..end), $A$)
          }
        }
      }
    }
    content(place-at(x, y), name)
  })
}

// The name of the surface, turned to read upwards; regular, as the words in
// the atoms' cells.
#let surface-name(body) = std.rotate(-90deg, reflow: true, text(
  size: 9pt,
  body,
))

// A table: the rows `(height, number, atom, edges, molecule, surface)`,
// heights in mm as printed; the box «№» above the first column.
#let atoms-table(head, rows) = {
  set text(size: 9pt)
  table(
    columns: table-columns.map(w => w * 1mm),
    rows: (head * table-scale * 1mm,)
      + rows.map(r => r.at(0) * table-scale * 1mm),
    inset: 0pt,
    stroke: table-rule,
    align: center + horizon,
    [№],
    table.cell(colspan: 4, stroke: (
      top: none,
      right: none,
      left: table-rule,
      bottom: table-rule,
    ))[],
    ..rows.map(r => r.slice(1)).flatten(),
  )
}

#let atoms-table-start() = atoms-table(6.54, (
  (
    27.35,
    [1],
    atom-disc(27.35, 21.9, 17.68, 8.27, words: (
      (3.81, [Сложность 1]),
      (7.58, [Ориентируемые]),
    )),
    atom-edges(2, 27.35, 12.2, 22.93, $A$, down: 0, gap: (2.4, 0)),
    atom-edges(3, 27.35, 11.15, 24.36, $A$, down: 0, gap: (2.4, 0), ends: true),
    surface-name[Сфера],
  ),
  (
    40.9,
    [2],
    atom-cell(40.9, file: "atom-b", at: (2.33, 9.61), size: (38.44, 19.94)),
    atom-edges(2, 40.9, 12, 20.97, $B$, up: 2),
    atom-edges(3, 40.9, 10.95, 21.05, $B$, up: 2, ends: true),
    surface-name[Сфера],
  ),
  (
    44.71,
    $tilde(1)$,
    atom-cell(
      44.71,
      file: "atom-b-twisted",
      at: (2.2, 1.31),
      size: (39.42, 38.7),
      words: ((43.5, [Неориентируемая]),),
    ),
    atom-edges(2, 44.71, 11.6, 24.1, $tilde(B)_2$, gap: (3.5, 3)),
    atom-edges(3, 44.71, 10.6, 24.14, $tilde(B)_2$, gap: (3.5, 3), ends: true),
    surface-name[Проективная \ плоскость],
  ),
  (
    54.78,
    [1],
    atom-cell(
      54.78,
      file: "atom-c1",
      at: (2.24, 9.7),
      size: (38.27, 43.69),
      words: ((4.26, [Сложность 2]), (8, [Ориентируемые])),
    ),
    atom-edges(2, 54.78, 11.35, 30.02, $C_1$),
    atom-edges(3, 54.78, 10.3, 29.98, $C_1$, ends: true),
    surface-name[Тор],
  ),
))

#let atoms-table-middle() = atoms-table(6.31, (
  (
    42.25,
    [2],
    atom-cell(42.25, file: "atom-c2", at: (1.99, 6.52), size: (38.44, 29.89)),
    atom-edges(2, 42.25, 11.95, 20.95, $C_2$, up: 2, down: 2, gap: (3.4, 3.3)),
    atom-edges(
      3,
      42.25,
      10.9,
      20.95,
      $C_2$,
      up: 2,
      down: 2,
      gap: (3.4, 3.3),
      ends: true,
    ),
    surface-name[Сфера],
  ),
  (
    41.87,
    [3],
    atom-cell(41.87, file: "atom-d1", at: (1.23, 8.93), size: (40.73, 22.78)),
    atom-edges(2, 41.87, 11.8, 21.52, $D_1$, up: 3, gap: (3.45, 3)),
    atom-edges(
      3,
      41.87,
      10.75,
      21.52,
      $D_1$,
      up: 3,
      gap: (3.45, 3),
      ends: true,
    ),
    surface-name[Сфера],
  ),
  (
    41.45,
    [4],
    atom-cell(41.45, file: "atom-d2", at: (1.35, 2.84), size: (39.75, 36.54)),
    atom-edges(2, 41.45, 11.5, 20.76, $D_2$, up: 2, down: 2, gap: (3.45, 3.2)),
    atom-edges(
      3,
      41.45,
      10.45,
      20.71,
      $D_2$,
      up: 2,
      down: 2,
      gap: (3.45, 3.2),
      ends: true,
    ),
    surface-name[Сфера],
  ),
  (
    42.25,
    $tilde(1)$,
    atom-cell(
      42.25,
      file: "atom-c2-twisted",
      at: (1.82, 6.14),
      size: (37.38, 35.39),
      words: ((3.3, [Неориентируемые]),),
    ),
    atom-edges(2, 42.25, 11.5, 21.16, $tilde(C)_2$, gap: (3.4, 3)),
    atom-edges(3, 42.25, 10.5, 21.08, $tilde(C)_2$, gap: (3.4, 3), ends: true),
    surface-name[Бутылка \ Клейна],
  ),
))

#let atoms-table-end() = atoms-table(7.05, (
  (
    53.68,
    $tilde(2)$,
    atom-cell(
      53.68,
      file: "atom-c1-twisted",
      at: (3.13, 1.19),
      size: (38.1, 50.8),
    ),
    atom-edges(2, 53.68, 12.05, 27.48, $tilde(C)_1$, up: 2),
    atom-edges(3, 53.68, 11.1, 27.56, $tilde(C)_1$, up: 2, ends: true),
    surface-name[Проективная \ плоскость],
  ),
  (
    54.66,
    $tilde(3)$,
    atom-cell(
      54.66,
      file: "atom-d1-twisted",
      at: (8.93, 0.97),
      size: (22.65, 52.24),
    ),
    atom-edges(2, 54.66, 11.6, 28.52, $tilde(D)_1$, up: 2),
    atom-edges(3, 54.66, 10.6, 28.6, $tilde(D)_1$, up: 2, ends: true),
    surface-name[Проективная \ плоскость],
  ),
  (
    56.18,
    $tilde(4)$,
    atom-cell(
      56.18,
      file: "atom-d2-twisted",
      at: (4.49, 0.85),
      size: (31.63, 54.15),
    ),
    atom-edges(2, 56.18, 11.3, 29.7, $tilde(D)_2$),
    atom-edges(3, 56.18, 10.3, 29.75, $tilde(D)_2$, ends: true),
    surface-name[Бутылка \ Клейна],
  ),
))
