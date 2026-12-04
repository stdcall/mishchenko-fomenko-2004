// The figures of the answers to § 34. The squares glued into the torus,
// the Klein bottle and the projective plane carry the levels of functions
// given by their formulas; the neighbourhoods of the critical levels in
// them, the molecules and the labels are built from the same data. The
// atoms drawn as surfaces and the tori of the height function are vector
// images of the drawings, with the labels of the book set over them.
#import "common.typ": (
  book-picture, cetz, lettered-drawing, spot, thick-line, thin-line,
)
#import "a07-manifolds.typ": sprinkle

// The sides of the squares, the critical levels and the boundaries of the
// neighbourhoods are bold; the other levels of the squares thinner.
#let side-line = thick-line
#let level-line = thin-line
// The arrowheads of the glued sides: long and narrow, the tip at the end.
#let side-mark = (end: "stealth", length: 3mm, width: 1.3mm, inset: 0.6mm)

// The levels f = c of
//   f(u, v) = a cos 2πv − b cos 2πu + k cos 2πu cos 2πv
// on the unit square (a > |k|, b > k c), as polylines: for each u where the
// level is met, the two points v and 1 − v, from cos 2πv = g(u) =
// (c + b cos 2πu) / (a + k cos 2πu); a branch that reaches v = 1/2 inside
// the square goes on into its mirror image. The points crowd towards the
// ends of a branch, where it meets the sides or turns.
#let cosine-levels(a, b, c, k: 0, n: 48) = {
  let tau = 2 * calc.pi
  let g(u) = {
    let x = calc.cos(tau * u)
    (c + b * x) / (a + k * x)
  }
  let arc(y) = calc.acos(calc.max(-1, calc.min(1, y))).rad() / tau
  // On [0, 1/2] g decreases: |g| <= 1 between lo and hi.
  let lo = if g(0) <= 1 { 0 } else { arc((a - c) / (b - k)) }
  let hi = if g(0.5) >= -1 { 0.5 } else { arc((-a - c) / (b + k)) }
  if lo >= hi { return () }
  let us = range(n + 1).map(i => (
    lo + (hi - lo) * (1 - calc.cos(calc.pi * i / n)) / 2
  ))
  let low = us.map(u => (u, arc(g(u))))
  let high = low.map(((u, v)) => (u, 1 - v))
  let mirror(points) = points.rev().map(((u, v)) => (1 - u, v))
  if hi < 0.5 {
    // The level turns at u = hi, v = 1/2: an arch by the side u = 0, and
    // its mirror by u = 1.
    let left = low + high.rev()
    (left, left.map(((u, v)) => (1 - u, v)))
  } else {
    // Across u = 1/2: an arch by the side v = 0 and one by v = 1.
    (low + mirror(low), high + mirror(high))
  }
}

// The unit square drawn at `corner`, `size` mm: a side or (width, height).
#let unit-map(corner, size) = {
  let (width, height) = if type(size) == array { size } else { (size, size) }
  ((u, v)) => (corner.at(0) + u * width, corner.at(1) + v * height)
}

// The glued sides: each `(from, to)` a corner (u, v) of the unit square to
// another, the arrowhead at `to`.
#let glued-sides(at, sides) = {
  for (from, to) in sides {
    cetz.draw.line(at(from), at(to), mark: side-mark)
  }
}

// The labels `(point, body)`, the point in mm.
#let labels(items) = {
  for (p, body) in items { cetz.draw.content(p, body) }
}

// The critical points of the squares: the corners, the middles of the
// sides and the centre.
#let square-points = (
  (0, 0),
  (1, 0),
  (0, 1),
  (1, 1),
  (0.5, 0),
  (0.5, 1),
  (0, 0.5),
  (1, 0.5),
  (0.5, 0.5),
)

// The level function of the torus, the Klein bottle and the projective
// plane in the squares: f = cos 2πv − cos 2πu, the maxima m₊ at the middles
// of the sides v = 0, 1, the minima m₋ at the middles of u = 0, 1, the
// saddle S at the centre and the saddles at the corners; their level 0 is
// the two diagonals.
#let square-levels = (1.87, 1.56, 0.87, -0.87, -1.56, -1.87)

// A square with the levels of f, `size` mm at `corner`: the glued sides,
// the levels, the diagonals, the points.
#let level-square(corner, size, sides) = {
  import cetz.draw: line
  let at = unit-map(corner, size)
  for c in square-levels {
    for curve in cosine-levels(1, 1, c) {
      line(..curve.map(at), stroke: level-line)
    }
  }
  line(at((0, 0)), at((1, 1)))
  line(at((0, 1)), at((1, 0)))
  glued-sides(at, sides)
  for p in square-points { spot(at(p)) }
}

// The neighbourhood |f| <= ε of the critical level 0 in the square `side`
// mm at `corner`: bounded by the levels ±ε and by the pieces of the sides
// at the corners, each piece an arrow along its side; sprinkled with dots.
// `sides` as for `glued-sides`.
#let level-band = 1.3
#let band-square(corner, side, sides) = {
  import cetz.draw: line
  let at = unit-map(corner, side)
  let f((u, v)) = (
    calc.cos(2 * calc.pi * v) - calc.cos(2 * calc.pi * u)
  )
  sprinkle(
    corner.at(0),
    corner.at(1),
    corner.at(0) + side,
    corner.at(1) + side,
    ((x, y)) => {
      let p = ((x - corner.at(0)) / side, (y - corner.at(1)) / side)
      calc.abs(f(p)) < level-band - 0.3
    },
    step: 2.4,
    seed: 3,
  )
  for c in (level-band, -level-band) {
    for curve in cosine-levels(1, 1, c) { line(..curve.map(at)) }
  }
  line(at((0, 0)), at((1, 1)))
  line(at((0, 1)), at((1, 0)))
  // The pieces of a side by its corners.
  let t = calc.acos(1 - level-band).rad() / (2 * calc.pi)
  for (from, to) in sides {
    let along(s) = from.zip(to).map(((p, q)) => p + (q - p) * s)
    line(at(from), at(along(t)), mark: side-mark)
    line(at(along(1 - t)), at(to), mark: side-mark)
  }
  for p in ((0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)) { spot(at(p)) }
}

// A molecule from top to bottom: the letters `(name, y)` on the vertical
// x, and the segments `(top, bottom)` joining them.
#let molecule-column(x, atoms, segments) = {
  import cetz.draw: content, line
  for (top, bottom) in segments {
    line((x, top), (x, bottom), stroke: side-line)
  }
  for (name, y) in atoms { content((x, y), name) }
}

// The sides of the torus: a up on both, b to the right on both.
#let torus-sides = (
  ((0, 0), (0, 1)),
  ((0, 1), (1, 1)),
  ((1, 0), (1, 1)),
  ((0, 0), (1, 0)),
)

// The sides of the Klein bottle: a up on the left, down on the right; b to
// the right on both.
#let klein-sides = (
  ((0, 0), (0, 1)),
  ((0, 1), (1, 1)),
  ((1, 1), (1, 0)),
  ((0, 0), (1, 0)),
)

// The sides of the projective plane: a up on the left, down on the right;
// b to the right on top, to the left at the bottom.
#let projective-sides = (
  ((0, 0), (0, 1)),
  ((0, 1), (1, 1)),
  ((1, 1), (1, 0)),
  ((1, 0), (0, 0)),
)

// ---------------------------------------------------------------------
// Рис. 173. The torus: the levels of f, the neighbourhood C₁ of its level
// 0 through the saddles S and P, the atom C₁, the molecule A – C₁ – A.
#let torus-saddles-levels() = lettered-drawing({
  import cetz.draw: set-style
  set-style(stroke: (thickness: side-line))
  level-square((5.84, 4.83), 27.9, torus-sides)
  labels((
    ((4.2, 34.9), $P$),
    ((19.9, 34.8), $m_+$),
    ((30.55, 34.9), $b$),
    ((35.95, 35), $P$),
    ((3.67, 29.46), $a$),
    ((35.67, 30.09), $a$),
    ((3.1, 19), $m_-$),
    ((22.4, 18.85), $S$),
    ((36.6, 18.6), $m_-$),
    ((3.9, 2.7), $P$),
    ((19.9, 2.85), $m_+$),
    ((30.21, 1.98), $b$),
    ((35.38, 2.11), $P$),
  ))
  band-square((45.45, 7.92), 22.45, torus-sides)
  labels((
    ((49.31, 33.26), $beta$),
    ((64.57, 32.96), $gamma$),
    ((43.53, 27.04), $alpha$),
    ((69.82, 27.04), $alpha$),
    ((43.3, 18.6), $C_1$),
    ((59.36, 19.1), $S$),
    ((43.41, 11.02), $delta$),
    ((69.63, 10.28), $delta$),
    ((48.42, 5.53), $beta$),
    ((64.07, 5.27), $gamma$),
  ))
  book-picture(
    "/assets/figures/atom-c1-torus.svg",
    31.12,
    corner: (76.63, 0.43),
    labels: (
      ((-0.08, 18.16), $C_1$),
      ((14.82, 22.66), $S$),
      ((16.12, 14.76), $P$),
    ),
  )
  molecule-column(
    112.5,
    (($A$, 29.67), ($C_1$, 18.72), ($A$, 6.91)),
    ((28.5, 20), (17, 8.5)),
  )
})

// ---------------------------------------------------------------------
// Рис. 174. The torus standing upright, tilted, and the neighbourhood of
// the critical level of the tilted torus.
#let torus-tilting() = lettered-drawing({
  book-picture("/assets/figures/torus-height-upright.svg", 22.95, corner: (
    2.2,
    7.96,
  ))
  book-picture("/assets/figures/torus-height-tilted.svg", 34.89, corner: (
    31.54,
    3.85,
  ))
  book-picture("/assets/figures/torus-height-atom.svg", 33.11, corner: (
    72.48,
    5.63,
  ))
  labels((
    ((5.45, 4.18), emph[а]),
    ((36.51, 4.35), emph[б]),
    ((76.65, 3.98), emph[в]),
  ))
})

// The levels f = c of f(u, v) = −sin(2πv − πu)(1 + ε cos 2πu) on the unit
// square, a continuous function on the Klein bottle glued from it as in
// Рис. 175; as in the book's drawing, the levels turn at the side a, where
// the u-derivative jumps except at m₊, m₋ (checks/sage/section-34.py), so
// the picture is topological. For each u the angles 2πv − πu where
// sin = −c/(1 + ε cos 2πu), two branches that join where the level turns;
// the curves cut at the sides v = 0, 1 and taken again one turn lower or
// higher.
#let klein-levels(epsilon, c, n: 64) = {
  let tau = 2 * calc.pi
  let s(u) = -c / (1 + epsilon * calc.cos(tau * u))
  let branch(u, k) = {
    let a = calc.asin(calc.max(-1, calc.min(1, s(u)))).rad()
    let theta = if k == 0 { a } else { calc.pi - a }
    (u, (theta + calc.pi * u) / tau)
  }
  let spread(a, b) = range(n + 1).map(i => (
    a + (b - a) * (1 - calc.cos(calc.pi * i / n)) / 2
  ))
  let curves = if calc.abs(c) <= 1 - epsilon {
    let us = spread(0, 1)
    (us.map(u => branch(u, 0)), us.map(u => branch(u, 1)))
  } else if calc.abs(c) < 1 + epsilon {
    let turn = calc.acos((calc.abs(c) - 1) / epsilon).rad() / tau
    let left = spread(0, turn)
    let right = spread(1 - turn, 1)
    (
      left.rev().map(u => branch(u, 0)) + left.map(u => branch(u, 1)),
      right.map(u => branch(u, 0)) + right.rev().map(u => branch(u, 1)),
    )
  } else { () }
  // Each curve shifted by whole turns and cut to 0 <= v <= 1.
  let pieces = ()
  for curve in curves {
    for k in range(-2, 3) {
      let run = ()
      let shifted = curve.map(((u, v)) => (u, v + k))
      for (i, p) in shifted.enumerate() {
        let inside = 0 <= p.at(1) and p.at(1) <= 1
        if i > 0 {
          let q = shifted.at(i - 1)
          let was = 0 <= q.at(1) and q.at(1) <= 1
          if inside != was {
            // The crossing of the side between q and p.
            let edge = if calc.max(p.at(1), q.at(1)) > 1 { 1 } else { 0 }
            let t = (edge - q.at(1)) / (p.at(1) - q.at(1))
            let cut = (q.at(0) + (p.at(0) - q.at(0)) * t, edge)
            if inside { run = (cut,) } else {
              run.push(cut)
              pieces.push(run)
              run = ()
            }
          }
        }
        if inside { run.push(p) }
      }
      if run.len() > 1 { pieces.push(run) }
    }
  }
  pieces.filter(run => run.len() > 1)
}

// ---------------------------------------------------------------------
// Рис. 175. The Klein bottle, the square 38.1 × 36 mm glued by a up on the
// left, down on the right, b to the right on both: the levels of f with
// ε = 1/4, the maxima m₊ at (0, 3/4) ~ (1, 1/4) on the level 1 + ε, the
// minima m₋ at (0, 1/4) ~ (1, 3/4) on −1 − ε, the saddles S at
// (1/2, 0) ~ (1/2, 1) on 1 − ε and R at the centre on ε − 1, their levels
// bold; the molecule A – B̃ – B̃ – A.
#let klein-four-levels() = lettered-drawing({
  import cetz.draw: line, set-style
  set-style(stroke: (thickness: side-line))
  let epsilon = 0.25
  let at = unit-map((6.69, 9.09), (38.1, 36))
  for c in (1.12, 0.95, 0.5, 0.3, 0.1) {
    for level in (c, -c) {
      for curve in klein-levels(epsilon, level) {
        line(..curve.map(at), stroke: level-line)
      }
    }
  }
  for level in (1 - epsilon, epsilon - 1) {
    for curve in klein-levels(epsilon, level) { line(..curve.map(at)) }
  }
  glued-sides(at, klein-sides)
  for p in (
    (0, 0.75),
    (0, 0.5),
    (0, 0.25),
    (1, 0.75),
    (1, 0.5),
    (1, 0.25),
    (0.5, 0),
    (0.5, 1),
    (0.5, 0.5),
  ) {
    spot(at(p))
  }
  // The labels 0,4 mm clear of the lines and the dots at least: the
  // nearest such places to the printed ones.
  labels((
    ((25.26, 47.60), $1 slash 2$),
    ((26.42, 42.72), $S$),
    ((42.49, 47.37), $b$),
    ((4.68, 42.88), $a$),
    ((3.72, 37.44), $m_+$),
    ((47.71, 37.51), $m_-$),
    ((3.52, 27.64), $1 slash 2$),
    ((47.87, 27.64), $1 slash 2$),
    ((21.05, 25.61), $R$),
    ((4.16, 19.63), $m_-$),
    ((47.97, 19.34), $m_+$),
    ((46.94, 11.13), $a$),
    ((23.88, 10.96), $S$),
    ((25.16, 6.55), $1 slash 2$),
    ((42.27, 6.68), $b$),
  ))
  molecule-column(
    57.15,
    (
      ($A$, 42.02),
      ($tilde(B)$, 32.53),
      ($tilde(B)$, 22.61),
      ($A$, 12.21),
    ),
    ((40.94, 34.12), (31.09, 24.28), (20.77, 13.91)),
  )
})

// ---------------------------------------------------------------------
// Рис. 176. The Klein bottle glued from the square with the levels of f:
// the saddles S and P (all four corners) on one level; the molecule
// A – M – A, the neighbourhood M of the level 0 in the square and the
// atom M.
#let klein-three-levels() = lettered-drawing({
  import cetz.draw: content, line, set-style
  set-style(stroke: (thickness: side-line))
  content((30.55, 83.17), $A$)
  line((31.55, 83.2), (38.85, 83.2))
  content((40.12, 83.21), $M$)
  line((41.3, 83.2), (48.7, 83.2))
  content((49.78, 83), $A$)
  level-square((6, 47.35), 27.65, klein-sides)
  labels((
    ((4.49, 77.39), $P$),
    ((20.1, 77.25), $m_+$),
    ((30.63, 77.26), $b$),
    ((35.94, 77.32), $P$),
    ((3.95, 71.86), $a$),
    ((3.35, 61.5), $m_-$),
    ((22.48, 61.31), $S$),
    ((36.55, 61), $m_-$),
    ((35.51, 49.44), $a$),
    ((4.07, 45.25), $P$),
    ((20, 45.4), $m_+$),
    ((30.21, 44.45), $b$),
    ((35.25, 44.55), $P$),
  ))
  band-square((45.3, 48.15), 22.25, klein-sides)
  labels((
    ((49.1, 73.35), $beta$),
    ((64.28, 73.01), $gamma$),
    ((43.36, 67.26), $alpha$),
    ((69.29, 67.61), $delta$),
    ((43.89, 59.51), $M$),
    ((43.21, 51.39), $delta$),
    ((69.19, 51.68), $alpha$),
    ((48.16, 45.79), $beta$),
    ((63.73, 45.4), $gamma$),
  ))
  book-picture(
    "/assets/figures/atom-m.svg",
    50.68,
    corner: (19.01, 2.79),
    labels: (((7.3, 10.72), $M =$),),
  )
})

// ---------------------------------------------------------------------
// Рис. 177. The projective plane: the atom B̃ (the neighbourhood of the
// critical level of the saddle), the square with the levels of f, P and Q
// at opposite corners, and the same plane drawn as a rectangle 38.23 ×
// 27.93 mm with the levels of
//   f = cos 2πv − 0.435 cos 2πu + 0.287 cos 2πu cos 2πv,
// whose corners P, Q are on one level above the saddle S; the small levels
// by the maxima are half circles. The molecule A – B̃ – A.
#let projective-levels() = lettered-drawing({
  import cetz.draw: arc, content, line, set-style
  set-style(stroke: (thickness: side-line))
  book-picture(
    "/assets/figures/atom-b-twisted-plane.svg",
    32.68,
    corner: (1.19, 47.84),
    labels: (
      ((2.72, 21.24), $-$),
      ((6.83, 16.95), $+$),
      ((19.47, 15.16), $tilde(B)$),
    ),
  )
  line((1.74, 75.7), (8.13, 75.7))
  content((9.63, 75.93), $tilde(B)$)
  line((11.26, 75.65), (17.65, 75.65))
  level-square((48.16, 48.9), (27.43, 27.92), projective-sides)
  labels((
    ((46.7, 79.05), $P$),
    ((62.15, 78.9), $m_+$),
    ((72.71, 78.91), $b$),
    ((78.06, 78.56), $Q$),
    ((46.09, 73.57), $a$),
    ((45.55, 63.15), $m_-$),
    ((64.44, 62.96), $S$),
    ((78.7, 62.65), $m_-$),
    ((77.76, 51.85), $a$),
    ((46.01, 46.47), $Q$),
    ((51.04, 46.22), $b$),
    ((62, 47), $m_+$),
    ((77.35, 46.24), $P$),
    ((82.57, 69.93), $approx$),
  ))
  let (b, k) = (0.435, 0.287)
  let size = (38.23, 27.93)
  let at = unit-map((19.81, 11.13), size)
  for c in (1 - b + k, 0.353, -1 + b + k, -0.892, -1.282, -1.594) {
    for curve in cosine-levels(1, b, c, k: k) { line(..curve.map(at)) }
  }
  let radius = 2.45
  let (top, bottom) = (at((0.5, 1)), at((0.5, 0)))
  arc(
    (top.at(0) - radius, top.at(1)),
    start: 180deg,
    stop: 360deg,
    radius: radius,
  )
  arc(
    (bottom.at(0) + radius, bottom.at(1)),
    start: 0deg,
    stop: 180deg,
    radius: radius,
  )
  glued-sides(at, projective-sides)
  for p in square-points { spot(at(p)) }
  labels((
    ((18.31, 41.34), $P$),
    ((39.3, 41.05), $m_+$),
    ((55.1, 41.14), $b$),
    ((60.28, 40.8), $Q$),
    ((17.72, 35.85), $a$),
    ((13.98, 32.45), $approx$),
    ((17.15, 25.1), $m_-$),
    ((41.62, 25.15), $S$),
    ((60.95, 24.9), $m_-$),
    ((60.1, 14.05), $a$),
    ((39.2, 9.2), $m_+$),
    ((17.77, 8.62), $Q$),
    ((22.8, 8.46), $b$),
    ((59.74, 8.39), $P$),
  ))
  molecule-column(
    67.3,
    (($A$, 35.92), ($tilde(B)$, 24.83), ($A$, 13.27)),
    ((34.76, 26.63), (22.9, 14.82)),
  )
})
