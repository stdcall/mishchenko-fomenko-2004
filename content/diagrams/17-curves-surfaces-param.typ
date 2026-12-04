// The figures of § 17: the segments of the tangent and the normal of a plane
// curve, the tractrix, the witch of Agnesi, the rod moving in a plane, the
// astroid with a tangent, a conoid and a cylindroid.
#import "common.typ": (
  arrowed, cetz, hidden, label-lines, lettered-drawing, plane-perspective,
  sample, spot, thick-line, vec-add, vec-dot, vec-scale, vec-unit,
)
#import "../main-defs.typ": bf

// The words `body` set letter by letter along the polyline `points` (mm):
// the baseline is the line moved `rise` mm to its left in the direction of
// its points (to the right if negative), the words start `start` mm from
// its first point; the letters in the text font of the size `size`. It
// measures the letters: the figure that calls it stands in a context.
#let text-along(points, body, start: 0, rise: 1, size: 9pt) = {
  let m = points.len()
  let minus(a, b) = vec-add(a, vec-scale(-1, b))
  // The baseline and the direction of the line at its points; where the
  // moved line runs back (on the concave side of a bend sharper than the
  // rise), its points are dropped.
  let (base, directions) = ((), ())
  for i in range(m) {
    let (dx, dy) = vec-unit(minus(
      points.at(calc.min(i + 1, m - 1)),
      points.at(calc.max(i - 1, 0)),
    ))
    let p = vec-add(points.at(i), vec-scale(rise, (-dy, dx)))
    if base.len() == 0 or vec-dot(minus(p, base.last()), (dx, dy)) > 0 {
      base.push(p)
      directions.push((dx, dy))
    }
  }
  let lengths = (0,)
  for i in range(1, base.len()) {
    let step = minus(base.at(i), base.at(i - 1))
    lengths.push(lengths.last() + calc.sqrt(vec-dot(step, step)))
  }
  // The point of the baseline at the length s from its start, and the
  // direction of the line there.
  let place-at(s) = {
    let k = 1
    while k < base.len() - 1 and lengths.at(k) < s { k += 1 }
    let t = (s - lengths.at(k - 1)) / (lengths.at(k) - lengths.at(k - 1))
    let between(u, v) = vec-add(u, vec-scale(t, minus(v, u)))
    (
      between(base.at(k - 1), base.at(k)),
      between(directions.at(k - 1), directions.at(k)),
    )
  }
  let glyph(c) = text(
    size: size,
    top-edge: "ascender",
    bottom-edge: "baseline",
    c,
  )
  let s = start
  for c in body.clusters() {
    let width = measure(glyph(c)).width / 1mm
    let (foot, (dx, dy)) = place-at(s + width / 2)
    cetz.draw.content(
      foot,
      glyph(c),
      anchor: "south",
      angle: calc.atan2(dx, dy),
      padding: 0,
    )
    s += width
  }
}

// Plane axes through the origin: thin lines with the arrowheads of the book
// at (x-end, 0) and (0, y-end), from x-start and y-start.
#let axes(x-start, x-end, y-start, y-end) = {
  arrowed((x-start, 0), (x-end, 0))
  arrowed((0, y-start), (0, y-end))
}

// The arrowheads of these figures: short and narrow.
#let figure-drawing(body) = lettered-drawing({
  cetz.draw.set-style(mark: (length: 2.4mm, width: 1.1mm, inset: 0.6mm))
  body
})

// Рис. 71. A plane curve y = f(x), the cubic Hermite spline through
// (−3,2; 31,2), (13,3; 10,6), (26,3; 5,9), (32,8; 6,6) (mm) with the slopes
// 0, −0,828, 0, 0,2 there; at its point M = (13,3; f) the tangent meets the
// axis x at T and the normal at N; P is the foot of M on the axis.
#let tangent-normal-segments() = figure-drawing({
  import cetz.draw: *
  let knots = (
    (-3.2, 31.2, 0),
    (13.3, 10.6, -0.828),
    (26.3, 5.9, 0),
    (32.8, 6.6, 0.2),
  )
  // The value and the slope of the spline at x.
  let f(x) = {
    let k = 0
    while k < knots.len() - 2 and x > knots.at(k + 1).at(0) { k += 1 }
    let ((x0, y0, m0), (x1, y1, m1)) = (knots.at(k), knots.at(k + 1))
    let h = x1 - x0
    let t = (x - x0) / h
    (
      (2 * t * t * t - 3 * t * t + 1) * y0
        + (t * t * t - 2 * t * t + t) * h * m0
        + (-2 * t * t * t + 3 * t * t) * y1
        + (t * t * t - t * t) * h * m1,
      ((6 * t * t - 6 * t) * y0 + (-6 * t * t + 6 * t) * y1) / h
        + (3 * t * t - 4 * t + 1) * m0
        + (3 * t * t - 2 * t) * m1,
    )
  }
  axes(-2.5, 39.3, -3.9, 37.4)
  line(..sample(x => (x, f(x).at(0)), -3.2, 32.8), stroke: thick-line)
  let xm = 13.3
  let (ym, slope) = f(xm)
  let m = (xm, ym)
  let t = (xm - ym / slope, 0)
  let n = (xm + ym * slope, 0)
  // The tangent and the normal run a little below the axis.
  let beyond(from, to, by) = vec-add(to, vec-scale(by, vec-unit((
    to.at(0) - from.at(0),
    to.at(1) - from.at(1),
  ))))
  line(m, beyond(m, t, 5))
  line(m, beyond(m, n, 4))
  line(m, (xm, 0))
  for p in (m, t, n, (xm, 0)) { spot(p) }
  content(m, $M$, anchor: "south-west", padding: 0.6)
  content(vec-add(n, (0.7, 0)), $N$, anchor: "north", padding: 1.3)
  content((xm, 0), $P$, anchor: "north", padding: 1.3)
  content(vec-add(t, (-0.6, 0)), $T$, anchor: "north", padding: 1.3)
  content((39.3, 0), $x$, anchor: "north-east", padding: (top: 1.6, right: 1.4))
  content((0, 37.4), $y$, anchor: "north-east", padding: (right: 1))
})

// Рис. 72. The tractrix x = a(t − th t), y = a / ch t, a = 15 mm, both
// branches; at t = 0,95; 1,45; 1,95 its tangents meet the axis x at
// T = (at, 0), each of the length a.
#let tractrix() = figure-drawing({
  import cetz.draw: *
  let a = 15
  let point(t) = (a * (t - calc.tanh(t)), a / calc.cosh(t))
  axes(-28.3, 32.9, -3.3, 19.8)
  let right = sample(point, 0, 3)
  line(..right, stroke: thick-line)
  line(..right.map(((x, y)) => (-x, y)), stroke: thick-line)
  for (t, side) in ((0.95, "east"), (1.45, "north-east"), (1.95, "south")) {
    let m = point(t)
    let foot = (a * t, 0)
    line(m, foot)
    spot(m)
    spot(foot)
    content(m, $M$, anchor: "south-west", padding: 0.6)
    content(foot, $T$, anchor: "north", padding: 1.3)
    let middle = vec-scale(0.5, vec-add(m, foot))
    content(middle, $a$, anchor: side, padding: 0.8)
  }
  content((32.9, 0), $x$, anchor: "north-east", padding: (top: 1.6, right: 0.4))
  content((0, 19.8), $y$, anchor: "north-east", padding: (right: 1))
})

// Рис. 73. The circle x² + (y − a/2)² = a²/4, a = 29,7 mm, its tangent
// y = a, the ray OE through E = (21,8; a), its point D on the circle, the
// point M = (x_E, y_D) of the witch y = a³/(x² + a²) and an arc of the
// witch about M.
#let witch-agnesi() = figure-drawing({
  import cetz.draw: *
  let a = 29.7
  let e = (21.8, a)
  // D: the second point of the ray t·E on the circle x² + y² = a y.
  let t = a * e.at(1) / (e.at(0) * e.at(0) + e.at(1) * e.at(1))
  let d = vec-scale(t, e)
  let m = (e.at(0), d.at(1))
  axes(-20, 28.9, -4.2, 36.9)
  circle((0, a / 2), radius: a / 2)
  line((-17.2, a), (28.5, a))
  line((0, 0), vec-scale(34.2 / a, e))
  line((e.at(0), 35.4), (e.at(0), 11.9))
  line((9.9, d.at(1)), (26.9, d.at(1)))
  line(..sample(x => (x, a * a * a / (x * x + a * a)), 17.5, 26))
  for p in ((0, a), (0, a / 2), (0, 0), d, e) { spot(p) }
  circle(m, radius: 0.75, fill: white)
  content(e, $E$, anchor: "south-east", padding: 0.8)
  // D under the line DM, clear of the circle that bulges out below D: 1 mm
  // right of the circle at the depth of its foot (a capital is 2,1 mm high);
  // M over the line, right of the line EM, where the witch is not.
  let foot = d.at(1) - 1.1 - 2.1
  let rim = calc.sqrt(calc.pow(a / 2, 2) - calc.pow(foot - a / 2, 2))
  content((rim, d.at(1)), $D$, anchor: "north-west", padding: (
    left: 1,
    top: 1.1,
  ))
  content(m, $M$, anchor: "south-west", padding: 1)
  content((0, a / 2), $a\/2$, anchor: "east", padding: 0.9)
  content((0, 0), $O$, anchor: "north-east", padding: 1)
  content((28.9, 0), $x$, anchor: "north-east", padding: (top: 2, right: 1))
  content((0, 36.9), $y$, anchor: "north-east", padding: (right: 1.2))
})

// Рис. 74. A rod moving in the plane: the point M = (23,7; 27,0) mm with its
// radius vector R from O and its vector r from the centre of the instant
// rotation C = (15,55; 11,5); its velocity v = ω[r], ω = 0,78, r turned by
// π/2; the rod from (22,7; 7,5) to (33,9; 28,6).
#let rigid-rod() = figure-drawing({
  import cetz.draw: *
  let m = (23.7, 27.0)
  let c = (15.55, 11.5)
  let r = (m.at(0) - c.at(0), m.at(1) - c.at(1))
  let v = vec-scale(0.78, (-r.at(1), r.at(0)))
  axes(-3.2, 37.7, -4.0, 35.8)
  arrowed((0, 0), m)
  arrowed(c, m)
  arrowed(m, vec-add(m, v))
  let (a, b) = ((22.7, 7.5), (33.9, 28.6))
  line(a, b, stroke: 1.6pt)
  spot(m)
  spot(c)
  content(m, $M$, anchor: "south-west", padding: (bottom: 1.6, left: 0.2))
  content(
    vec-add(m, v),
    $bf(v) = omega [bf(r)]$,
    anchor: "south-west",
    padding: (
      left: 0.6,
      bottom: 0.4,
    ),
  )
  content((20.6, 17.6), $bf(r)$)
  content(vec-scale(0.45, m), $R$, anchor: "south-east", padding: 0.6)
  content((15.7, 5.9), text(size: 9pt, label-lines[Центр][мгновенного][
    вращения
  ]))
  content(
    (31.6, 15.6),
    text(size: 9pt, label-lines[Движущийся][стержень]),
    angle: calc.atan2(b.at(0) - a.at(0), b.at(1) - a.at(1)),
  )
  content((0, 0), $O$, anchor: "north-east", padding: 1)
  content((37.7, 0), $x$, anchor: "north-east", padding: (top: 1.6, right: 1))
  content((0, 35.8), $y$, anchor: "north-east", padding: (right: 1.2))
})

// Рис. 75. The astroid x = a cos³ t, y = a sin³ t, a = 14,3 mm; its tangent
// at t = π/4 between the axes, at (a cos t, 0) and (0, a sin t), of the
// length a.
#let astroid-tangent() = figure-drawing({
  import cetz.draw: *
  let a = 14.3
  axes(-17.2, 17.7, -16.9, 17.7)
  line(
    ..sample(
      t => (a * calc.pow(calc.cos(t), 3), a * calc.pow(calc.sin(t), 3)),
      0,
      2 * calc.pi,
      n: 400,
    ),
    stroke: thick-line,
  )
  let t = calc.pi / 4
  let touch = (a * calc.pow(calc.cos(t), 3), a * calc.pow(calc.sin(t), 3))
  let (p, q) = ((a * calc.cos(t), 0), (0, a * calc.sin(t)))
  line(p, q)
  for s in (p, q, touch) { spot(s) }
  content(touch, $a$, anchor: "south-west", padding: (left: 1, bottom: 0.6))
  content((0, 0), [0], anchor: "north-east", padding: (top: 1.6, right: 1.4))
  content((17.7, 0), $x$, anchor: "north-east", padding: (top: 1.6, right: 1))
  content((0, 17.7), $y$, anchor: "north-east", padding: (right: 1.2))
})

// Рис. 76. A conoid in the parallel projection (x, y, z) ↦ (x + 0,828 y,
// y + z) (mm). The directrix plane z = 0, drawn over 7,42 ≤ x ≤ 56,7,
// 0 ≤ y ≤ 13,56. The directrix line through its point D = (25,11; 4,74; 0)
// on the plane in the direction (−0,4512; 0; 1), drawn between the heights
// −11 and 29. The directrix curve: the ellipse O + U cos t + V sin t with
// the centre O = (27,98; −6,83; 8,07) and the conjugate semi-diameters
// U = (29,81; −4,74; −13,85) and V = (2,87; 17,64; 0), V parallel to the
// directrix plane, so that its point at the height z has
// cos t = (z − 8,07)/(−13,85), 0 < t < π; its arc from the directrix plane
// up to the height 21,4. The generators: at the heights 21,4 k/18,
// k = 0, …, 18, the segments from the line to the curve, parallel to the
// directrix plane; the one at the height 0 lies in it. The plane hides the
// line below it down to its near edge; the surface hides the far edge of
// the plane between the line and the curve.
#let conoid() = lettered-drawing({
  import cetz.draw: *
  let project((x, y, z)) = (x + 0.828 * y, y + z)
  let (x0, x1, depth) = (7.42, 56.7, 13.56)
  // The point of the line at the height z.
  let foot = (25.11, 4.74, 0)
  let on-line(z) = project(vec-add(foot, vec-scale(z, (-0.4512, 0, 1))))
  // The point of the curve at the height z.
  let o = (27.98, -6.83, 8.07)
  let (u, v) = ((29.81, -4.74, -13.85), (2.87, 17.64, 0))
  let on-curve(z) = {
    let t = calc.acos((z - o.at(2)) / u.at(2))
    project(vec-add(o, vec-scale(calc.cos(t), u), vec-scale(calc.sin(t), v)))
  }
  // Its arc up to the height top; the generators `steps` equal steps of
  // height apart.
  let (top, steps) = (21.4, 18)
  let curve = sample(on-curve, 0, top)
  // The plane; its far edge, at the height depth of the page, parted
  // between the line and the curve, `gap` mm short of each.
  let far(x) = project((x, depth, 0))
  line(far(x1), project((x1, 0, 0)), project((x0, 0, 0)), far(x0))
  let (p, q) = curve
    .windows(2)
    .find(((p, q)) => (p.at(1) - depth) * (q.at(1) - depth) <= 0)
  let curve-x = (
    p.at(0) + (depth - p.at(1)) / (q.at(1) - p.at(1)) * (q.at(0) - p.at(0))
  )
  let gap = 0.45
  line(far(x0), (on-line(depth - foot.at(1)).at(0) - gap, depth))
  line((curve-x + gap, depth), far(x1))
  // The line, hidden from the dot down to the near edge of the plane at
  // the height 0 of the page.
  line(on-line(29), on-line(0))
  line(on-line(-foot.at(1)), on-line(0), ..hidden)
  line(on-line(-foot.at(1)), on-line(-11))
  for k in range(1, steps + 1) {
    let z = top * k / steps
    line(on-line(z), on-curve(z))
  }
  line(on-line(0), on-curve(0), stroke: thick-line)
  line(..curve, stroke: thick-line)
  spot(on-line(0))
  let label(at, ..lines) = content(at, label-lines(..lines))
  label((47.03, 29.45), [Направляющая], [кривая])
  label((58.69, 23.09), [Коноид])
  label((18.86, -4.45), [Направляющая], [прямая])
  label((44.49, -3.18), [Направляющая], [плоскость])
})

// Рис. 77. A cylindroid seen in perspective, `plane-perspective` with the
// vanishing point (0; 61,55) mm and the eye 60 mm before the near edge of the
// directrix plane w = 0: a point (x, v, w) stands x across, v behind the near
// edge and w high (mm). The plane drawn over −50,74 ≤ x ≤ 48,8,
// 0 ≤ v ≤ 41,13. The directrix curves are helices O + U cos t + V sin t +
// (0, 0, c t), t ≥ 0, U and V horizontal, so that the point at the height w
// has t = (w − O_w)/c. The left one: O = (−31,04; 20,4; 4,9),
// U = (2,3; 2,02; 0), V = (6,49; −5,14; 0), c = 9,96, up to the height 48.
// The right one stands on the plane: O = (3,99; 5,63; 0),
// U = (−21,71; 2,63; 0), V = (0,71; −4,97; 0), c = 13,71, up to the height
// 44,42. Both stand over the plane, 0 ≤ v ≤ 24,4. The generators: at the
// heights 4,9 + 4,73 k, k = 0, …, 8, the segments between the points of the
// two curves at the same height, parallel to the directrix plane; the left
// curve begins at the lowest. The surface hides the far edge of the plane
// between the curves; beside them the edge stops short of their labels.
#let cylindroid() = context lettered-drawing({
  import cetz.draw: *
  let at = plane-perspective((0, 61.55), 0, 60)
  let (x0, x1, far) = (-50.74, 48.8, 41.13)
  // The point at the height w of the helix O + U cos t + V sin t + (0, 0, c t).
  let helix(o, u, v, c) = w => {
    let t = (w - o.at(2)) / c
    vec-add(
      o,
      vec-scale(calc.cos(t), u),
      vec-scale(calc.sin(t), v),
      (0, 0, w - o.at(2)),
    )
  }
  let (low, step, steps) = (4.9, 4.73, 8)
  let left = helix((-31.04, 20.4, low), (2.3, 2.02, 0), (6.49, -5.14, 0), 9.96)
  let right = helix((3.99, 5.63, 0), (-21.71, 2.63, 0), (0.71, -4.97, 0), 13.71)
  let (left-top, right-top) = (48, 44.42)
  assert(low + steps * step <= calc.min(left-top, right-top))
  // The curves on the page, from their lower ends.
  let left-line = sample(w => at(left(w)), low, left-top)
  let right-line = sample(w => at(right(w)), 0, right-top)
  let edge = (stroke: thick-line)
  line(
    at((x0, far, 0)),
    at((x0, 0, 0)),
    at((x1, 0, 0)),
    at((x1, far, 0)),
    ..edge,
  )
  // The far edge. Where it meets the line `by` mm to the left of the curve
  // `points` (to the right if negative), the curve taken straight there.
  let level = at((0, far, 0)).at(1)
  let beside(points, by) = {
    let (p, q) = points
      .windows(2)
      .find(((p, q)) => (p.at(1) - level) * (q.at(1) - level) <= 0)
    let (dx, dy) = vec-unit(vec-add(q, vec-scale(-1, p)))
    let (ox, oy) = vec-add(p, (-by * dy, by * dx))
    ox + (level - oy) / dy * dx
  }
  // The labels along the curves: the baseline `rise` mm to the left of the
  // curve (to the right if negative), the letters `height` mm high towards
  // the left of it. The far edge stops `gap` short of them: of the left side
  // of the left label, of the right side (the baseline) of the right one.
  let (name, size, gap) = ("направляющая кривая", 10pt, 0.6)
  let (left-rise, right-rise) = (1.2, -3.1)
  let letters = text.with(
    size: size,
    top-edge: "ascender",
    bottom-edge: "baseline",
  )
  let height = measure(letters(name)).height / 1mm
  line(
    at((x0, far, 0)),
    (beside(left-line, left-rise + height + gap), level),
    ..edge,
  )
  line((beside(right-line, right-rise - gap), level), at((x1, far, 0)), ..edge)
  for k in range(steps + 1) {
    let w = low + k * step
    line(at(left(w)), at(right(w)))
  }
  line(..left-line, ..edge)
  line(..right-line, ..edge)
  text-along(left-line, name, start: 0.3, rise: left-rise, size: size)
  text-along(right-line, name, start: 0.5, rise: right-rise, size: size)
  content((22.47, 2.13), text(size: size)[направляющая плоскость])
})
