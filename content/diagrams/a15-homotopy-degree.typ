// The figures of the answers to § 15. The flows of Рис. 134, 136 and
// 138–142 are built from their data: the integral curves of grad Re f are
// the level lines of Im f, those of grad Im f the level lines of Re f; they
// are drawn from the equations of the level lines or traced along the
// field, and every arrowhead follows the field. The book draws the flows
// of Рис. 134, the pole and the saddle of Рис. 138 and Рис. 141 the other
// way round (−grad); here they follow grad, as their labels say. The
// spheres of Рис. 135, 137 and the polygons of Рис. 143–152 are free
// drawings: vector images with the labels of the book set over them.
#import "common.typ": (
  book-picture, cetz, label-lines, lettered-drawing, runs-where, sample, spot,
)
#import "../main-defs.typ": Im, Re, grad

// ---------------------------------------------------------------------
// The flows: curves, fields, arrowheads.

// The arrowheads of the flows, short and narrow, as printed.
#let flow-head = (
  symbol: "stealth",
  length: 2.2mm,
  width: 1mm,
  inset: 0.5mm,
  fill: black,
)

// The same arrowhead at the end of a line.
#let flow-tip = (
  end: "stealth",
  length: 2.2mm,
  width: 1mm,
  inset: 0.5mm,
  fill: black,
)

// The point at the polar coordinates (r, t), t in radians.
#let polar(r, t) = (r * calc.cos(t), r * calc.sin(t))

// The length of a vector and the angle of a point, in radians.
#let vec-len(v) = calc.sqrt(v.at(0) * v.at(0) + v.at(1) * v.at(1))
#let angle-of(p) = calc.atan2(p.at(0), p.at(1)).rad()

// The point at the fraction `s` of the length of the polyline `points` and
// the direction of the polyline there.
#let along(points, s) = {
  let lengths = (0,)
  for i in range(1, points.len()) {
    let (p, q) = (points.at(i - 1), points.at(i))
    lengths.push(
      lengths.last() + vec-len((q.at(0) - p.at(0), q.at(1) - p.at(1))),
    )
  }
  let target = s * lengths.last()
  let i = 1
  while i < points.len() - 1 and lengths.at(i) < target { i += 1 }
  let (p, q) = (points.at(i - 1), points.at(i))
  let span = lengths.at(i) - lengths.at(i - 1)
  let u = if span > 0 { (target - lengths.at(i - 1)) / span } else { 0 }
  (
    (p.at(0) + u * (q.at(0) - p.at(0)), p.at(1) + u * (q.at(1) - p.at(1))),
    (q.at(0) - p.at(0), q.at(1) - p.at(1)),
  )
}

// An arrowhead centred at the point p, pointing along the vector d.
#let head-at(p, d, head: flow-head) = {
  let n = vec-len(d)
  let u = (d.at(0) / n, d.at(1) / n)
  let half = head.length / 2mm
  let tip = (p.at(0) + half * u.at(0), p.at(1) + half * u.at(1))
  cetz.draw.mark(tip, (tip.at(0) + u.at(0), tip.at(1) + u.at(1)), ..head)
}

// The arrowhead of the field `field` (a function of the point) on the
// polyline `points` at the fraction `s` of its length.
#let flow-mark(points, s, field) = {
  let (p, d) = along(points, s)
  let v = field(p)
  let sign = if d.at(0) * v.at(0) + d.at(1) * v.at(1) < 0 { -1 } else { 1 }
  head-at(p, (sign * d.at(0), sign * d.at(1)))
}

// A curve of the flow with arrowheads at the fractions `at` of its length.
#let flow-line(points, field, at: ()) = {
  cetz.draw.line(..points)
  for s in at { flow-mark(points, s, field) }
}

// The integral curve of the field through `seed`, followed both ways in
// steps of `step` mm (midpoint rule on the unit field) while `keep` holds
// and short of the points `stops`.
#let trace-flow(field, seed, keep, stops: (), step: 0.15, steps: 700) = {
  let walk(sense) = {
    let points = ()
    let p = seed
    for _ in range(steps) {
      let v = field(p)
      let n = vec-len(v)
      if n == 0 { break }
      let mid = (
        p.at(0) + sense * step / 2 * v.at(0) / n,
        p.at(1) + sense * step / 2 * v.at(1) / n,
      )
      let w = field(mid)
      let m = vec-len(w)
      if m == 0 { break }
      p = (
        p.at(0) + sense * step * w.at(0) / m,
        p.at(1) + sense * step * w.at(1) / m,
      )
      if not keep(p) { break }
      if stops.any(q => vec-len((p.at(0) - q.at(0), p.at(1) - q.at(1))) < 0.2) {
        break
      }
      points.push(p)
    }
    points
  }
  walk(-1).rev() + (seed,) + walk(1)
}

// The points where the polyline crosses the circle of radius `radius`
// about the origin.
#let circle-crossings(points, radius) = {
  let found = ()
  for i in range(1, points.len()) {
    let (p, q) = (points.at(i - 1), points.at(i))
    let (a, b) = (vec-len(p) - radius, vec-len(q) - radius)
    if a * b < 0 {
      let u = a / (a - b)
      found.push((
        p.at(0) + u * (q.at(0) - p.at(0)),
        p.at(1) + u * (q.at(1) - p.at(1)),
      ))
    }
  }
  found
}

// Points kept in a box of half-sides hw, hh about the origin, and the
// distance from the origin to its side along the angle t.
#let in-box(hw, hh) = p => calc.abs(p.at(0)) <= hw and calc.abs(p.at(1)) <= hh
#let box-reach(hw, hh) = t => calc.min(
  hw / calc.max(calc.abs(calc.cos(t)), 1e-9),
  hh / calc.max(calc.abs(calc.sin(t)), 1e-9),
)

// ---------------------------------------------------------------------
// The flows of z^m, m = ±3: the multiple pole and the multiple zero.

// The field of z^m: grad Re f = conj(f′(z)) = m conj(z)^(m − 1), of the
// direction −(m − 1)φ, π more for m < 0; turned by `turn` (π/2 for
// grad Im f = i conj(f′(z))).
#let power-field(m, turn) = p => {
  let t = -(m - 1) * angle-of(p) + (if m < 0 { calc.pi } else { 0 }) + turn
  (calc.cos(t), calc.sin(t))
}

// The level lines of the flow of z^m in the six sectors from the angle
// `start` on: the petals r = R sin^(1/3) 3(φ − a) of the pole (m < 0) or
// the curves r = R / sin^(1/3) 3(φ − a) of the zero, for each R of `sizes`;
// the runs of each where `keep` holds, with the size and whether the curve
// is whole.
#let power-curves(m, start, sizes, keep) = {
  let curves = ()
  for k in range(6) {
    let a = start + k * calc.pi / 3
    for size in sizes {
      let ends = if m < 0 { (0, 1) } else { (0.0005, 0.9995) }
      let points = sample(
        t => {
          let phi = a + calc.pi / 3 * (1 - calc.cos(calc.pi * t)) / 2
          let s = calc.pow(calc.max(calc.sin(3 * (phi - a)), 1e-12), 1 / 3)
          polar(if m < 0 { size * s } else { size / s }, phi)
        },
        ..ends,
        n: 240,
      )
      let runs = runs-where(points, keep)
      for run in runs {
        curves.push((
          points: run,
          size: size,
          whole: runs.len() == 1 and run.len() == points.len(),
        ))
      }
    }
  }
  curves
}

// The arrowheads of a level line of z^m as printed: two on the sides of a
// whole petal (none on the smallest), one far out on a petal cut off by
// the frame, one at the vertex of a curve of the zero.
#let power-marks(m, curve, field) = {
  let points = curve.points
  if m > 0 {
    flow-mark(points, 0.5, field)
  } else if curve.whole {
    if curve.size > 6 {
      flow-mark(points, 0.28, field)
      flow-mark(points, 0.72, field)
    }
  } else {
    let outward = vec-len(points.first()) < vec-len(points.last())
    flow-mark(points, if outward { 0.75 } else { 0.25 }, field)
  }
}

// One panel of Рис. 134: the flow of z^m in the frame of half-sides hw, hh
// with the rays of the level line 0, which carry arrowheads for the pole.
#let power-panel(m, start, turn, sizes, hw, hh) = {
  let field = power-field(m, turn)
  for curve in power-curves(m, start, sizes, in-box(hw, hh)) {
    cetz.draw.line(..curve.points)
    power-marks(m, curve, field)
  }
  let reach = box-reach(hw, hh)
  for k in range(6) {
    let t = start + k * calc.pi / 3
    let end = polar(reach(t), t)
    cetz.draw.line((0, 0), end)
    if m < 0 { flow-mark(((0, 0), end), 0.8, field) }
  }
}

// The labels under a panel: the first two lines flush right, the rest
// centred under them; the corner `at` is the upper right one.
#let panel-label(at, ..lines) = cetz.draw.content(
  at,
  anchor: "north-east",
  label-lines(..lines, align: (x, y) => if y < 2 { right } else { center }),
)

// Рис. 134. The flows grad Re and grad Im of z^(−3) and z^3: the petals of
// the pole of sizes 4.6–28 mm, the curves of the zero with vertices 5.5, 9
// and 13.2 mm from it. The book draws all four flows reversed (−grad); here
// they follow grad. The book's frames differ by up to 3 mm and the lower
// two nearly touch; here all four are 39 × 40 mm, 5.5 mm apart, in a grid.
#let power-petals = (4.6, 8.8, 13.8, 17.6, 22.5, 28)
#let power-vertices = (5.5, 9, 13.2)
#let power-flows() = lettered-drawing({
  import cetz.draw: *
  let pi = calc.pi
  let (hw, hh) = (19.5, 20)
  let (column, row) = (2 * hw + 5.5, -54)
  for (x, y, m, start, turn, sizes) in (
    (0, 0, -3, 0, 0, power-petals),
    (column, 0, 3, 0, 0, power-vertices),
    (0, row, -3, pi / 6, pi / 2, power-petals),
    (column, row, 3, pi / 6, pi / 2, power-vertices),
  ) {
    group({
      translate((x, y))
      power-panel(m, start, turn, sizes, hw, hh)
    })
  }
  // The labels 1 mm under the frames, their right edges as printed.
  let (top, bottom) = (-hh - 1, row - hh - 1)
  panel-label((14.4, top), $grad Re(z^(-n)), n > 0$, $(n = 3)$)
  panel-label((column + 12, top), $grad Re(z^n), n > 0$, $(n = 3)$)
  panel-label(
    (14, bottom),
    $grad Im(z^(-n)), n > 0$,
    $(n = 3)$,
    [Кратный полюс],
  )
  panel-label(
    (column + 12.3, bottom),
    $grad Im(z^n), n > 0$,
    $(n = 3)$,
    [Кратный ноль],
  )
})

// ---------------------------------------------------------------------
// Рис. 136. The flow grad Re f of the Zhukovsky function f = z + 1/z, the
// unit 12.4 mm: the level lines (ρ − 1/ρ) sin φ = c of Im f, outside the
// unit circle for c = ±0.33, ±0.61, ±0.84, ±1.06, inside it the loops of
// c = ±0.47, ±1.13, ±2.26 through the pole; the circle and the real axis
// (c = 0).
#let flow-around-disc() = lettered-drawing({
  import cetz.draw: *
  let unit = 12.4
  // conj f′(z) = conj(1 − 1/z²).
  let field = p => {
    let (x, y) = (p.at(0) / unit, p.at(1) / unit)
    let r4 = calc.pow(x * x + y * y, 2)
    (1 - (x * x - y * y) / r4, -2 * x * y / r4)
  }
  // The level line Im f = c in the upper or lower half-plane.
  let level(c, lower) = sample(
    t => {
      let phi = (
        (if lower { calc.pi } else { 0 })
          + calc.pi * (1 - calc.cos(calc.pi * t)) / 2
      )
      let k = c / calc.sin(phi)
      polar(unit * (k + calc.sqrt(k * k + 4)) / 2, phi)
    },
    0.0005,
    0.9995,
    n: 240,
  )
  for c in (0.33, 0.61, 0.84, 1.06) {
    for (value, lower) in ((c, false), (-c, true)) {
      for run in runs-where(level(value, lower), in-box(27, 30)) {
        flow-line(run, field, at: (0.14, 0.5, 0.86))
      }
    }
  }
  for c in (0.47, 1.13, 2.26) {
    flow-line(level(-c, false), field, at: (0.5,))
    flow-line(level(c, true), field, at: (0.5,))
  }
  circle((0, 0), radius: unit)
  head-at((0, unit), field((0, unit)))
  head-at((0, -unit), field((0, -unit)))
  line((-29.3, 0), (29.3, 0))
  for x in (-18.5, -8, 8, 18.5) { head-at((x, 0), field((x, 0))) }
  for x in (-unit, 0, unit) { spot((x, 0)) }
  content((0, 23.1), [Обтекание диска (шара) в потоке жидкости])
  content((0, -22.1), anchor: "north", label-lines(
    [$f(z) = z + 1/z$ (функция Жуковского)],
    [Нарисуйте второй, сопряженный поток],
  ))
})

// ---------------------------------------------------------------------
// Рис. 138. The pole of 1/z: the level lines of Im(1/z) are the circles
// r = D sin φ tangent to the real axis at the pole, D = 1.57, 3.8, 8.6 and
// 13 mm, and of D = 20 mm their arcs within 8.8 mm of it; the saddle of z²:
// the hyperbolas xy = 10 and 22 mm² and the axes; the zero of order five
// split into four simple ones, f′(z) = (z² − 1.6²)(z² − 3.65²), its flow
// traced along the field. The book draws the first two flows reversed
// (−grad); here they follow grad.
#let splitting-flows() = lettered-drawing({
  import cetz.draw: *
  let pi = calc.pi
  // The pole: conj(f′(z)) = −z²/|z|⁴, of the direction 2φ + π.
  let pole-field = p => {
    let t = 2 * angle-of(p) + pi
    (calc.cos(t), calc.sin(t))
  }
  let on-circle(d, t) = polar(d * calc.abs(calc.sin(t)), t)
  for d in (1.57, 3.8, 8.6, 13) {
    circle((0, d / 2), radius: d / 2)
    circle((0, -d / 2), radius: d / 2)
  }
  for (d, sides) in ((8.6, (48deg, 130deg)), (13, (40deg, 137deg))) {
    for t in sides {
      for sign in (1, -1) {
        let p = on-circle(d, sign * t.rad())
        head-at(p, pole-field(p))
      }
    }
  }
  let reach = calc.asin(8.8 / 20).rad()
  for (a, b) in ((0, reach), (pi - reach, pi)) {
    for sign in (1, -1) {
      let arc = sample(t => on-circle(20, sign * t), a, b, n: 40)
      flow-line(arc, pole-field, at: (if a == 0 { 0.85 } else { 0.15 },))
    }
  }
  line((-14.7, 0), (14.7, 0))
  for x in (-9.8, 10.5) { head-at((x, 0), pole-field((x, 0))) }
  content((0.2, -14.4), anchor: "north", label-lines(
    $grad Re(1/z)$,
    [Полюс 1-го порядка],
  ))

  // The saddle: conj(2z), the direction of (x, −y); the branches of the
  // hyperbolas end at the given y and x, with an arrowhead at the end of
  // the outgoing arm along the real axis.
  group({
    translate((32.2, -0.2))
    let field = p => (p.at(0), -p.at(1))
    for (c, x-end, y-end) in ((10, 11.9, 12.5), (22, 10.6, 11)) {
      for (sx, sy) in ((1, 1), (-1, 1), (-1, -1), (1, -1)) {
        let branch = sample(
          u => {
            let x = x-end * calc.pow(c / y-end / x-end, u)
            (sx * x, sy * c / x)
          },
          0,
          1,
          n: 120,
        )
        line(..branch.rev(), mark: flow-tip)
        let p = (sx * 8, sy * c / 8)
        head-at(p, field(p))
      }
    }
    line((-14.4, 0), (14.4, 0))
    line((0, -15.3), (0, 15.3))
    for x in (-4.3, 4.3) { head-at((x, 0), field((x, 0))) }
    for y in (-14.2, 14.2) { head-at((0, y), field((0, y))) }
    spot((0, 0))
    // The label under the arrowhead of the lower arm, the common gap below it.
    let foot = -14.2 - flow-head.length / 2mm
    content((0.8, foot), anchor: "north", label-lines(
      $grad Re(z^2)$,
      [Невырожденное седло],
    ))
  })

  // The split zero: grad Re f = conj f′(z).
  group({
    translate((-4.5, -49.4))
    let (a, b) = (1.6, 3.65)
    let field = p => {
      let (x, y) = p
      let (u, v) = (x * x - y * y, 2 * x * y)
      let (p1, p2) = (u - a * a, u - b * b)
      (p1 * p2 - v * v, -v * (p1 + p2))
    }
    let keep = p => (
      calc.abs(p.at(0)) <= 19.6
        and calc.abs(p.at(1)) <= 24.2
        and vec-len(p) <= 25.8
    )
    let zeros = ((-b, 0), (-a, 0), (a, 0), (b, 0))
    // The separatrices from the four saddles, across the axis.
    for z in zeros {
      for sign in (1, -1) {
        let seed = (z.at(0), sign * 0.25)
        let curve = trace-flow(field, seed, keep, stops: zeros)
        flow-line((z,) + curve, field, at: (0.35,))
      }
    }
    // The other level lines, through the points at the distances `near`
    // and `far` from (0, 0), ((a + b)/2, 0) and (b, 0) on the lines rising
    // from them at 90°, 54° and 18°, and their mirror images: the lines
    // close to the separatrices with arrowheads, the far ones without.
    let seeds = (
      ((0, 0), 90deg, (3, 7, 12), (18.5,)),
      (((a + b) / 2, 0), 54deg, (2.5, 7, 13), (19,)),
      ((b, 0), 18deg, (2.5, 6.5), (12.5,)),
    )
    for (base, angle, near, far) in seeds {
      let sides = if base.at(0) == 0 { (1,) } else { (1, -1) }
      for (t, marks) in near.map(t => (t, (0.4, 0.6))) + far.map(t => (t, ())) {
        for sx in sides {
          for sy in (1, -1) {
            let seed = (
              sx * (base.at(0) + t * calc.cos(angle)),
              sy * t * calc.sin(angle),
            )
            let curve = trace-flow(field, seed, keep, stops: zeros)
            flow-line(curve, field, at: marks)
          }
        }
      }
    }
    line((-19.6, 0), (19.6, 0))
    for x in (-12.2, 12.2) { head-at((x, 0), field((x, 0))) }
    for z in zeros { spot(z) }
    content((41.2, 7.7), anchor: "north", label-lines(
      [Распад нуля кратности $n$],
      [в объединение простых нулей],
    ))
    content((41.1, -5.6), anchor: "north", label-lines(
      [Нарисуйте распад кратного],
      [полюса на простые полюсы],
    ))
  })
})

// ---------------------------------------------------------------------
// Рис. 139. The flows of ln z: grad Re ln z along the 16 rays, 27.5 mm
// long, grad Im ln z round the circles of radii 7.1, 13.8 and 21.4 mm.
#let logarithm-flows() = lettered-drawing({
  import cetz.draw: *
  let ray-head = (
    end: "stealth",
    length: 3mm,
    width: 1.2mm,
    inset: 0.6mm,
  )
  for k in range(16) {
    line((0, 0), polar(27.5, k * calc.pi / 8), mark: ray-head)
  }
  for r in (7.1, 13.8, 21.4) {
    circle((0, 0), radius: r)
    for t in (98deg, 280deg) {
      head-at(polar(r, t.rad()), (-calc.sin(t), calc.cos(t)))
    }
  }
  content((0, -29.1), anchor: "north")[
    $grad Re(ln z)$ и $grad Im(ln z)$
  ]
})

// ---------------------------------------------------------------------
// Рис. 140. The dipole f = ln((z − a)/(z − b)), a and b 14.4 mm apart:
// the level lines of Im f = arg(z − a) − arg(z − b) are the arcs of the
// circles through a and b; four whole arcs on each side, rising 3.3–15 mm,
// and near a and b the arcs leaving them at 5.8°, 14°, 24° and 35° to the
// axis, 12.5 mm long.
#let dipole() = lettered-drawing({
  import cetz.draw: *
  let d = 7.2
  // conj f′(z) = (z − a)/|z − a|² − (z − b)/|z − b|².
  let field = p => {
    let (x, y) = p
    let (ra, rb) = (calc.pow(x + d, 2) + y * y, calc.pow(x - d, 2) + y * y)
    ((x + d) / ra - (x - d) / rb, y / ra - y / rb)
  }
  // The arc above the axis of the circle through a and b with its centre
  // at (0, k), from b over the top to a; or only its piece at a or b with
  // the chord 12.5 mm.
  let arc(k, part: none) = {
    let radius = calc.sqrt(d * d + k * k)
    let start = calc.atan2(d, -k).rad()
    let stop = calc.atan2(-d, -k).rad()
    if stop < start { stop += 2 * calc.pi }
    let (a, b) = if part == none { (start, stop) } else {
      let span = 2 * calc.asin(6.25 / radius).rad()
      if part == "b" { (start, start + span) } else { (stop - span, stop) }
    }
    sample(t => (radius * calc.cos(t), k + radius * calc.sin(t)), a, b, n: 90)
  }
  let mirror(points) = points.map(((x, y)) => (x, -y))
  for h in (3.3, 6.75, 10.8, 14.95) {
    let k = (h * h - d * d) / (2 * h)
    flow-line(arc(k), field, at: (0.22, 0.78))
    flow-line(mirror(arc(k)), field, at: (0.22, 0.78))
  }
  for alpha in (5.8deg, 14deg, 24deg, 35deg) {
    let k = d / calc.tan(alpha)
    for part in ("a", "b") {
      flow-line(arc(k, part: part), field, at: (0.55,))
      flow-line(mirror(arc(k, part: part)), field, at: (0.55,))
    }
  }
  line((-d - 13.2, 0), (d + 13.2, 0))
  content((-0.25, 17.4), [«Диполь»])
  content((0, -17.6), anchor: "north", label-lines(
    $f(z) = ln((z - a)/(z - b))$,
    [Нарисуйте второй,],
    [сопряженный поток],
  ))
})

// ---------------------------------------------------------------------
// Рис. 141. The flows grad Re of Рис. 134 (printed reversed) in the circle of
// radius 17.6 mm about the pole and the zero, the field drawn where the
// curves cross the circle: the petals of the pole of sizes 4.9, 8.3 and
// 13.6 mm inside it and 17.9, 20.1 and 27.6 mm across it, the curves of
// the zero with vertices 4.5, 8.5, 12.7 and 16.8 mm from it, all within
// 21.6 mm of the centre. Below, the circles alone with the rays of the
// level line 0 and the vectors of the field at the same points. The book
// sets the panels 42 mm apart, so that the curves of the two upper ones
// meet; here they stand 49 mm apart, 5 mm between the ends of the rays, in a
// grid with the labels centred under them.
#let power-index-circles() = lettered-drawing({
  import cetz.draw: *
  let pi = calc.pi
  let radius = 17.6
  let (column-gap, row) = (49, -52)
  let keep = p => vec-len(p) <= radius + 4
  let panels = (
    (m: -3, turn: 0, sizes: (4.9, 8.3, 13.6, 17.9, 20.1, 27.6)),
    (m: 3, turn: 0, sizes: (4.5, 8.5, 12.7, 16.8)),
  )
  for (column, panel) in panels.enumerate() {
    let (m, turn, sizes) = (panel.m, panel.turn, panel.sizes)
    let field = power-field(m, turn)
    let curves = power-curves(m, 0, sizes, keep)
    let rays = range(6).map(k => (
      points: ((0, 0), polar(radius + 4.5, k * pi / 3)),
      whole: false,
      size: 0,
    ))
    let crossings = ()
    for curve in curves + rays {
      for p in circle-crossings(curve.points, radius) {
        crossings.push(p)
      }
    }
    group({
      translate((column * column-gap, 0))
      for curve in curves {
        line(..curve.points)
        if m > 0 {
          flow-mark(curve.points, 0.5, field)
        } else if curve.whole and curve.size > 6 {
          flow-mark(curve.points, 0.28, field)
          flow-mark(curve.points, 0.72, field)
        }
      }
      for ray in rays { line(..ray.points) }
      circle((0, 0), radius: radius)
      for p in crossings { head-at(p, field(p)) }
    })
    group({
      translate((column * column-gap, row))
      circle((0, 0), radius: radius)
      for k in range(3) {
        line(polar(radius, k * pi / 3), polar(radius, k * pi / 3 + pi))
      }
      for p in crossings {
        let v = field(p)
        let n = vec-len(v)
        let end = (p.at(0) + 3.4 * v.at(0) / n, p.at(1) + 3.4 * v.at(1) / n)
        line(p, end, mark: flow-tip)
      }
    })
  }
  content((0, -23.8), $f(z) = z^(-n)$)
  content((column-gap, -23.8), $f(z) = z^n$)
  content((0, row - 22.1), [Полюс порядка $n$])
  content((column-gap, row - 22.1), [Ноль порядка $n$])
})

// ---------------------------------------------------------------------
// Рис. 142. The sphere glued from a lens S² = aa⁻¹: the arcs from S to N,
// 37.9 mm apart, bulging 0, ±3.16, ±6.6 mm and the sides a, ±9.24 mm with
// long hollow arrowheads; beside it a sink and a source, eight rays 5 mm
// long.
#let sphere-two-singularities() = lettered-drawing({
  import cetz.draw: *
  let h = 18.95
  let up = p => (0, 1)
  // The arc from S to N bulging by w to the right (left for w < 0).
  let lens-arc(w) = {
    if w == 0 { return ((0, -h), (0, h)) }
    let radius = (w * w + h * h) / (2 * calc.abs(w))
    let centre = if w > 0 { w - radius } else { w + radius }
    let t = calc.atan2(radius - calc.abs(w), h).rad()
    let side = if w > 0 { 0 } else { calc.pi }
    sample(
      s => (
        centre + radius * calc.cos(side + s),
        radius * calc.sin(side + s) * (if w > 0 { 1 } else { -1 }),
      ),
      -t,
      t,
      n: 90,
    )
  }
  for w in (-6.6, -3.16, 0, 3.16, 6.6) {
    flow-line(lens-arc(w), up, at: (0.28, 0.74))
  }
  let hollow = (
    symbol: "triangle",
    length: 3.4mm,
    width: 1.3mm,
    fill: white,
  )
  for w in (-9.24, 9.24) {
    line(..lens-arc(w))
    head-at((w, 1.2), (0, 1), head: hollow)
  }
  spot((0, h))
  spot((0, -h))
  content((-2.27, 19.77), $N$)
  content((-2.86, -18.54), $S$)
  content((-11.33, 0.43), $a$)
  content((11.37, 0.18), $a$)
  content((-14.7, -9.3), $S^2 = a a^(-1)$)
  // The sink: the arrowheads on the rays, inward; the source: at their
  // ends, outward.
  let (sink, source) = ((13.9, 15.4), (13.6, -13.4))
  for k in range(8) {
    let out = polar(5, k * calc.pi / 4)
    line(sink, (sink.at(0) + out.at(0), sink.at(1) + out.at(1)))
    head-at(
      (sink.at(0) + 0.75 * out.at(0), sink.at(1) + 0.75 * out.at(1)),
      (-out.at(0), -out.at(1)),
    )
    line(
      source,
      (source.at(0) + out.at(0), source.at(1) + out.at(1)),
      mark: flow-tip,
    )
  }
  content((14.11, 8.61), [Сток])
  content((14.11, -20.7), [Источник])
  content((1.3, -23.1), anchor: "north", label-lines(
    [Векторное поле на $S^2$],
    [с двумя особенностями],
  ))
})

// ---------------------------------------------------------------------
// Рис. 135, 137. Spheres with flows on them, as drawn; the labels of more
// than one line set as one, centred where the printed lines stand.
#let zhukovsky-sphere() = lettered-drawing(book-picture(
  "/assets/figures/zhukovsky-sphere.svg",
  75.94,
  labels: (
    ((34.39, 98.22), $S^2$),
    ((59.42, 94.06), $N$),
    ((59.25, 64.09), $S$),
    ((44.40, 82.01), std.rotate(-90deg, reflow: true)[Седло]),
    ((74.35, 76.33), std.rotate(90deg, reflow: true)[Седло]),
    ((20.72, 54.31), label-lines($f(z) = z + 1/z$, [Функция Жуковского])),
    ((59.61, 53.78), label-lines[Поток на полусфере][Вид сбоку]),
    ((40.27, 2.98), label-lines[Найти индекс][полюса первого порядка]),
  ),
))

#let sphere-flows() = lettered-drawing(book-picture(
  "/assets/figures/sphere-flows.svg",
  79.76,
  labels: (
    ((18.48, 107.28), $N$),
    ((34.43, 102.38), $S^2$),
    ((21.19, 77.58), $S$),
    ((74.54, 102.76), $S^2$),
    ((22.04, 65.25), [Одна долька]),
    (
      (60.05, 61.45),
      label-lines(
        $f(z) = ln z$,
        [«Параллели»],
        [и «меридианы»],
      ),
    ),
    ((1.72, 58.06), $S$),
    ((44.65, 58.21), $N$),
    ((2.80, 53.20), $0$),
    ((2.78, 50.53), [или]),
    ((2.76, 48.03), $oo$),
    ((44.63, 52.99), $oo$),
    ((44.70, 50.42), [или]),
    ((44.55, 48.07), $0$),
    ((23.89, 45.76), [$f(z) = z^n$ или $f(z) = z^(-n)$]),
    ((35.11, 37.87), $S^2$),
    ((60.08, 39.01), $N$),
    ((59.91, 9.67), $S$),
    ((59.89, 5.69), label-lines[Поток на полусфере][Вид сбоку]),
    ((19.98, 2.29), [$f(z) = 1/z$ или $f(z) = z$]),
  ),
))

// ---------------------------------------------------------------------
// Рис. 143–152. Polygons glued into surfaces with a field of one singular
// point, and the structure of the singular point, as drawn.
#let sphere-square-flow() = lettered-drawing(book-picture(
  "/assets/figures/sphere-square-flow.svg",
  58.97,
  labels: (
    ((26.77, 37.40), $b$),
    ((3.35, 36.81), $A$),
    ((33.37, 36.53), $C$),
    ((35.72, 27.98), $b$),
    ((1.02, 16.02), $a$),
    ((2.57, 2.72), $B$),
    ((32.54, 2.40), $A$),
    ((12.94, 2.40), $a$),
    (
      (30.25, -0.47),
      label-lines(
        [Векторное поле на $S^2$],
        [с одной особенностью],
        $S^2 = a b b^(-1) a^(-1)$,
      ),
      "north",
    ),
  ),
))

#let sphere-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/sphere-one-singularity.svg",
  36.91,
  labels: (
    ((26.94, 36.72), $b$),
    ((33.50, 35.91), $C$),
    ((3.48, 35.96), $A$),
    ((35.81, 27.34), $b$),
    ((1.27, 15.00), $a$),
    ((2.95, 1.59), $B$),
    ((32.99, 1.53), $A$),
    ((13.45, 1.34), $a$),
  ),
))

#let torus-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/torus-one-singularity.svg",
  92.49,
  labels: (
    ((26.94, 41.47), $b$),
    ((35.89, 31.67), $a$),
    ((1.06, 19.66), $a$),
    ((2.72, 5.98), $Q$),
    ((32.97, 5.98), $Q$),
    ((3.61, 40.56), $Q$),
    ((33.41, 40.88), $Q$),
    ((13.26, 6.36), $b$),
    ((67.35, 1.68), [Структура особенности]),
  ),
))

#let pretzel-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/pretzel-one-singularity.svg",
  81.04,
  labels: (
    ((19.43, 65.42), $Q$),
    ((14.93, 60.31), $b$),
    ((23.65, 60.06), $a$),
    ((5.64, 51.51), $Q$),
    ((33.01, 51.46), $Q$),
    ((3.52, 40.67), $a$),
    ((34.90, 40.86), $b$),
    ((37.04, 33.24), $Q$),
    ((1.44, 33.18), $Q$),
    ((2.80, 27.66), $d$),
    ((34.79, 27.34), $c$),
    ((5.60, 14.68), $Q$),
    ((32.46, 14.38), $Q$),
    ((24.35, 7.72), $d$),
    ((14.23, 7.15), $c$),
    ((19.41, 1.97), $Q$),
    ((60.56, 9.16), [Структура особенности]),
  ),
))

#let genus-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/genus-one-singularity.svg",
  88.67,
  labels: (
    ((35.02, 78.19), $b_1$),
    ((51.40, 78.24), $a_2$),
    ((14.72, 65.42), $a_1$),
    ((70.36, 66.25), $b_2$),
    ((7.64, 52.02), $b_1$),
    ((78.28, 52.72), $a_2$),
    ((7.87, 29.32), $a_1$),
    ((78.77, 31.78), $b_2$),
    ((72.63, 18.65), $a_g$),
    ((18.67, 13.34), $b_g$),
    ((37.36, 2.21), $a_g$),
    ((52.02, 2.44), $b_g$),
  ),
))

#let projective-square-flow() = lettered-drawing(book-picture(
  "/assets/figures/projective-square-flow.svg",
  38.40,
  labels: (
    ((3.22, 39.37), $Q$),
    ((29.27, 39.65), $b$),
    ((35.98, 39.58), $P$),
    ((1.15, 31.59), $a$),
    ((37.55, 9.86), $a$),
    ((2.76, 1.95), $P$),
    ((9.46, 1.97), $b$),
    ((35.77, 1.63), $Q$),
  ),
))

#let projective-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/projective-one-singularity.svg",
  59.61,
  labels: (
    ((2.84, 38.42), $Q$),
    ((27.49, 38.76), $b$),
    ((34.83, 38.61), $P$),
    ((1.06, 28.70), $a$),
    ((36.11, 11.73), $a$),
    ((2.46, 1.95), $P$),
    ((27.83, 1.97), $b$),
    ((34.24, 1.68), $Q$),
  ),
))

#let klein-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/klein-one-singularity.svg",
  78.49,
  labels: (
    ((2.82, 37.36), $Q$),
    ((18.54, 37.34), $b$),
    ((33.94, 37.06), $Q$),
    ((0.98, 19.07), $a$),
    ((35.89, 19.07), $a$),
    ((3.14, 1.99), $Q$),
    ((18.46, 2.31), $b$),
    ((33.81, 2.02), $Q$),
    ((61.99, 1.85), [Структура особенности]),
  ),
))

#let klein-aabb-singularity() = lettered-drawing(book-picture(
  "/assets/figures/klein-aabb-singularity.svg",
  78.07,
  labels: (
    ((2.82, 38.44), $Q$),
    ((7.89, 38.67), $b$),
    ((24.73, 38.29), $a$),
    ((34.79, 38.38), $Q$),
    ((36.83, 27.68), $b$),
    ((0.89, 13.77), $a$),
    ((3.10, 1.55), $Q$),
    ((12.37, 1.91), $b$),
    ((34.66, 1.55), $Q$),
    ((61.09, 3.12), [Найти индекс]),
  ),
))

#let nonorientable-one-singularity() = lettered-drawing(book-picture(
  "/assets/figures/nonorientable-one-singularity.svg",
  66.61,
  labels: (
    ((23.44, 68.43), $a_1$),
    ((41.15, 68.33), $a_2$),
    ((1.93, 47.48), $a_1$),
    ((64.91, 40.81), $a_2$),
    ((64.59, 29.59), $a_3$),
    ((2.18, 23.19), $a_k$),
    ((25.03, 1.57), $a_k$),
    ((39.65, 1.63), $a_3$),
  ),
))
