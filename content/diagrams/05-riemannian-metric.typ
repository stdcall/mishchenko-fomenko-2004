// The figures of § 5: surfaces from their parametrisations, drawn as the
// meshes of their coordinate lines, with curves on them from their
// equations (the answers of the section give them); the free curves of
// Рис. 32 and 42 as printed.
#import "common.typ": (
  cetz, cutout, drawing, lettered-drawing, orthographic, polygon-part-where,
  sample, seen-hidden, spline-through, spot, stipple, thick-line, vec-add,
  vec-cross, vec-dot, vec-scale, vec-unit,
)
#import "space.typ": mesh, shade, surface

#let steps(a, b, n) = range(n + 1).map(k => a + (b - a) * k / n)
#let turn(n, from: 0) = steps(from, from + 2 * calc.pi, n)

// The cells of the surface `f(u, v)` (`surface` of space.typ) between the
// coordinate lines u = `us` and v = `vs`, each cut into `fine` × `fine`
// smaller cells, so that the picture keeps close to the surface where it
// turns away from the eye; only the lines u = `us` and v = `vs` are drawn.
#let fine-surface(f, us, vs, fine: 4, bend: 2, fill: white) = {
  let split(ts) = (
    ts.windows(2).map(((a, b)) => steps(a, b, fine).slice(0, -1)).join()
      + (ts.last(),)
  )
  let on(t, ts) = ts.any(s => calc.abs(t - s) < 1e-9)
  surface(
    f,
    split(us),
    split(vs),
    fill: fill,
    bend: bend,
    hide: (u, v) => not (on(u, us) or on(v, vs)),
  )
}

// The pieces of a curve in space through `points`, each drawn with
// `stroke` in the painter's order of the picture. A curve on a surface is
// brought `lift` towards the viewer in that order, so that it is drawn after
// the cells it lies on and before those in front of it.
#let space-curve(points, stroke: mesh, lift: 0) = {
  let pairs = points.windows(2).filter(((a, b)) => a != b)
  pairs.map(((a, b)) => (
    kind: "piece",
    from: a,
    to: b,
    center: a.zip(b).map(((p, q)) => (p + q) / 2),
    stroke: stroke,
    lift: lift,
  ))
}

// The outline of the surface `f(u, v)` in `view`: the curve where the
// surface turns away from the eye, found on the grid u = `us`, v = `vs` as
// the change of sign of the normal along the line of sight; drawn as a
// curve on the surface, `lift` as in `space-curve`.
#let contour(f, us, vs, view, lift: 0.1, stroke: mesh) = {
  let h = 1e-5
  let facing(u, v) = vec-dot(
    vec-cross(
      vec-add(f(u + h, v), vec-scale(-1, f(u - h, v))),
      vec-add(f(u, v + h), vec-scale(-1, f(u, v - h))),
    ),
    view.toward,
  )
  let values = us.map(u => vs.map(v => facing(u, v)))
  let pieces = ()
  for i in range(us.len() - 1) {
    for j in range(vs.len() - 1) {
      let corners = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
      let cuts = ()
      for k in range(4) {
        let (a, b) = (corners.at(k), corners.at(calc.rem(k + 1, 4)))
        let ga = values.at(a.at(0)).at(a.at(1))
        let gb = values.at(b.at(0)).at(b.at(1))
        if (ga < 0) != (gb < 0) {
          let t = ga / (ga - gb)
          let (ua, va) = (us.at(a.at(0)), vs.at(a.at(1)))
          let (ub, vb) = (us.at(b.at(0)), vs.at(b.at(1)))
          cuts.push(f(ua + (ub - ua) * t, va + (vb - va) * t))
        }
      }
      for pair in cuts.chunks(2, exact: true) {
        pieces += space-curve(pair, stroke: stroke, lift: lift)
      }
    }
  }
  pieces
}

// A line drawn over the whole picture, such as an axis through a surface,
// with the arrowhead of the book at its end if `head`.
#let over(points, stroke: mesh, head: false) = (
  (kind: "over", points: points, stroke: stroke, head: head),
)

// A label at the point `at` of space, its side `anchor` towards the point.
#let tag(at, body, anchor: "center", padding: 0.8mm) = (
  (kind: "label", at: at, body: body, anchor: anchor, padding: padding),
)

// The picture of `items` seen in `view`, `unit` millimetres to the unit of
// length: the cells of the surfaces and the pieces of curves go from the
// farthest to the nearest, then the lines over the picture and the labels.
// The coordinate lines of the surfaces are drawn with `lines`.
//
// A cell seen almost edge-on lies by an outline, where the surface folds
// over in the view: the cells of the sheet behind it lie as near, and
// ordered as wholes they would bite its lines. If only some of its sides
// are drawn, as in `fine-surface`, they therefore go as pieces of curves
// lifted by its size; a cell outlined all round keeps its outline. With
// `folds: false` they stay in the cell: where two sheets meet at a sharp
// edge seen edge-on, the lifted lines of the hidden sheet would show.
#let scene(view, unit, lines: mesh, folds: true, ..items) = {
  set text(size: 8.5pt)
  drawing({
    import cetz.draw: content, line, set-style
    set-style(mark: (length: 2.4mm, width: 1mm, inset: 0.5mm))
    let project(p) = (view.project)(p).map(c => c * unit)
    let less(p, q) = vec-add(p, vec-scale(-1, q))
    let lifted(it) = {
      let c = it.sides.map(side => side.points.first())
      let (d, e) = (less(c.at(2), c.at(0)), less(c.at(3), c.at(1)))
      let n = vec-cross(d, e)
      let edge-on = (
        calc.abs(vec-dot(n, view.toward)) < 0.3 * calc.sqrt(vec-dot(n, n))
      )
      let drawn = it.sides.filter(side => side.drawn)
      if not edge-on or drawn.len() in (0, 4) { return (it,) }
      (it + (lifted: true),)
      let lift = calc.sqrt(vec-dot(d, d))
      for side in drawn {
        let ps = side.points
        let (from, to) = (ps.first(), ps.last())
        (
          (
            kind: "piece",
            from: from,
            to: to,
            points: ps,
            center: from.zip(to).map(((p, q)) => (p + q) / 2),
            stroke: lines,
            lift: lift,
          ),
        )
      }
    }
    let items = items
      .pos()
      .flatten()
      .map(it => if folds and it.kind == "cell" { lifted(it) } else { (it,) })
      .join()
    let depth(it) = (
      vec-dot(it.center, view.toward) + it.at("lift", default: 0)
    )
    let shapes = items.filter(it => it.kind in ("cell", "piece"))
    for it in shapes.sorted(key: depth) {
      if it.kind == "cell" {
        let outline = it.sides.map(side => side.points.slice(1)).join()
        // The drawn sides of a lifted cell go as pieces of curves.
        let here = not it.at("lifted", default: false)
        let all-drawn = here and it.sides.all(side => side.drawn)
        // A white cell not outlined in black gets a thin white edge: it
        // closes the seams between the small cells of `fine-surface`.
        let edge = if all-drawn { lines } else if it.fill == white {
          (paint: white, thickness: 0.3pt, join: "round")
        }
        line(..outline.map(project), close: true, fill: it.fill, stroke: edge)
        if here and not all-drawn {
          for side in it.sides.filter(side => side.drawn) {
            line(..side.points.map(project), stroke: lines)
          }
        }
      } else {
        let points = it.at("points", default: (it.from, it.to))
        line(..points.map(project), stroke: it.stroke)
      }
    }
    for it in items.filter(it => it.kind == "over") {
      line(
        ..it.points.map(project),
        stroke: it.stroke,
        mark: if it.head { (end: "stealth") },
      )
    }
    for it in items.filter(it => it.kind == "label") {
      content(
        project(it.at),
        it.body,
        anchor: it.anchor,
        padding: it.padding,
      )
    }
  })
}

// An axis from the origin (or `from`) to `to`, over the picture, with its
// name at the arrowhead on the side `anchor`.
#let axis-over(to, name, anchor, from: (0, 0, 0)) = (
  over((from, to), head: true) + tag(to, name, anchor: anchor)
)

// The surface `f(u, v)` with its coordinate lines u = `us`, v = `vs` and
// its outline in `view`.
#let outlined(f, us, vs, view, fine: 4, trace: 6, lift: 0.25) = (
  fine-surface(f, us, vs, fine: fine)
    + contour(
      f,
      steps(us.first(), us.last(), trace * (us.len() - 1)),
      steps(vs.first(), vs.last(), trace * (vs.len() - 1)),
      view,
      lift: lift,
    )
)

// Рис. 28. The sphere of problem 5.1 а), a = 1: the parallels v = kπ/6
// and the meridians u = kπ/6.
#let sphere-surface() = {
  let view = orthographic(135deg, 42deg)
  let f(v, u) = (
    calc.cos(v) * calc.cos(u),
    calc.cos(v) * calc.sin(u),
    calc.sin(v),
  )
  scene(
    view,
    10.6,
    outlined(f, steps(-calc.pi / 2, calc.pi / 2, 6), turn(12), view),
    axis-over((0, 0, 2.07), $z$, "east"),
    axis-over((1.8, 0, 0), $x$, "south-east"),
    axis-over((0, 1.8, 0), $y$, "south-west"),
  )
}

// Рис. 29. The ellipsoid of problem 5.1 б) with a = 1, b = 1,07, c = 1/3:
// the parallels v = kπ/6 and the meridians u = kπ/6; the points a, b, c
// where the axes leave it.
#let ellipsoid-surface() = {
  let view = orthographic(119.7deg, 26deg)
  let (a, b, c) = (1, 1.07, 1 / 3)
  let f(v, u) = (
    a * calc.cos(v) * calc.cos(u),
    b * calc.cos(v) * calc.sin(u),
    c * calc.sin(v),
  )
  scene(
    view,
    20.2,
    outlined(f, steps(-calc.pi / 2, calc.pi / 2, 6), turn(12), view),
    axis-over((0, 0, 1.04), $z$, "east"),
    axis-over((2.1, 0, 0), $x$, "south-east"),
    axis-over((0, 1.5, 0), $y$, "north-east"),
    // The labels stand on the lines of the surface, in cut-outs, as
    // printed.
    tag((0, 0, 0), cutout($O$), anchor: "north", padding: 1.2mm),
    tag((a, 0, 0), cutout($a$), anchor: "south-east"),
    tag((0, b, 0), cutout($b$), anchor: "north-east"),
    tag((0, 0, c), cutout($c$), anchor: "south-west"),
  )
}

// Рис. 30. The cone of problem 5.1 в) with a = b = 1, c = 1,2, |v| ⩽ 1: the
// circles v = ±1/2, ±1 and the rulings u = kπ/8.
#let cone-surface() = {
  let view = orthographic(106deg, 11.5deg)
  let c = 1.2
  let f(v, u) = (v * calc.cos(u), v * calc.sin(u), c * v)
  scene(
    view,
    13.8,
    outlined(f, steps(-1, 1, 4), turn(16, from: calc.pi / 16), view),
    axis-over((0, 0, 1.74), $z$, "east", from: (0, 0, -1.42)),
    axis-over((3.8, 0, 0), $x$, "south"),
    axis-over((0, 1.54, 0), $y$, "north-east"),
    tag((0, 0, 0), $O$, anchor: "east", padding: 1mm),
  )
}

// Рис. 31. The cylinder of problem 5.1 г) with a = b = c = 1, |v| ⩽ 1: the
// circles v = k/2 and the rulings u = kπ/6; the points a, b where the axes
// leave it.
#let cylinder-surface() = {
  let (azimuth, elevation) = (106.5deg, 24.3deg)
  let view = orthographic(azimuth, elevation)
  // The outline on the right is the ruling u = azimuth; its point at the
  // height of the point b in the view.
  let (c, s) = (calc.cos(azimuth), calc.sin(azimuth))
  let beside-b = (c, s, calc.tan(elevation) * c)
  let f(v, u) = (calc.cos(u), calc.sin(u), v)
  scene(
    view,
    11.9,
    outlined(f, steps(-1, 1, 4), turn(12), view),
    axis-over((0, 0, 1.92), $z$, "east"),
    axis-over((3.57, 0, 0), $x$, "west"),
    axis-over((0, 1.56, 0), $y$, "north-east"),
    tag((1, 0, 0), $a$, anchor: "south-east"),
    // b beside the outline, clear of it.
    tag(beside-b, $b$, anchor: "south-west"),
  )
}

// The distance between the points p and q of the plane or of space.
#let distance(p, q) = calc.sqrt(
  p.zip(q).map(((a, b)) => (a - b) * (a - b)).sum(),
)

// Points of the polyline `points` every `step` of its length, from its
// first point to its last.
#let resample(points, step) = {
  let out = (points.first(),)
  let rest = step
  for (a, b) in points.windows(2) {
    let d = distance(a, b)
    let used = 0
    while d - used >= rest {
      used += rest
      out.push(a.zip(b).map(((p, q)) => p + (q - p) * used / d))
      rest = step
    }
    rest -= d - used
  }
  if distance(out.last(), points.last()) > step / 4 {
    out.push(points.last())
  } else { out.at(-1) = points.last() }
  out
}

// The view of a picture in oblique parallel projection: the plane y = 0 as
// it is, the axis y drawn at the angle `lean` to the horizontal; the eye on
// the side of y < 0.
#let oblique(lean) = (
  project: ((x, y, z)) => (x + y * calc.cos(lean), z + y * calc.sin(lean)),
  toward: vec-unit((calc.cos(lean), -1, calc.sin(lean))),
)

// The cells of the cylinder over the curve `edge` of the plane y = 0 (its
// points (x, z) closely spaced) with the generators along y up to `length`:
// the edge drawn, a generator at every `every`-th of its points and at its
// last, none along the far edge.
#let cylinder-strip(edge, length, every, fill: white) = {
  let at(p, t) = (p.at(0), t, p.at(1))
  let last = edge.len() - 1
  let ruled(i) = calc.rem(i, every) == 0 or i == last
  let cells = ()
  for i in range(last) {
    let (p, q) = (edge.at(i), edge.at(i + 1))
    let middle = p.zip(q).map(((a, b)) => (a + b) / 2)
    for (t0, t1) in steps(0, length, 5).windows(2) {
      cells.push((
        kind: "cell",
        sides: (
          (points: (at(p, t0), at(q, t0)), drawn: t0 == 0),
          (points: (at(q, t0), at(q, t1)), drawn: ruled(i + 1)),
          (points: (at(q, t1), at(p, t1)), drawn: false),
          (points: (at(p, t1), at(p, t0)), drawn: ruled(i)),
        ),
        center: at(middle, (t0 + t1) / 2),
        fill: fill,
      ))
    }
  }
  cells
}

// Рис. 32. A cylindrical surface: the cylinder over a free plane curve
// through the points `profile` (mm), its generators going back at the angle
// of the picture, one every 2,4 mm of the curve.
#let cylindrical-surface() = {
  let profile = (
    (0.0, 0.0),
    (-4.7, -0.4),
    (-9.3, -1.7),
    (-13.1, -3.2),
    (-15.7, -5.1),
    (-17.6, -7.0),
    (-19.1, -9.1),
    (-19.7, -11.6),
    (-19.8, -14.2),
    (-19.3, -16.7),
    (-17.6, -19.3),
    (-15.2, -20.3),
    (-12.5, -20.7),
    (-9.7, -20.3),
    (-7.2, -18.8),
    (-4.9, -17.1),
    (-3.4, -15.0),
    (-3.0, -13.3),
    (-2.8, -11.2),
    (-2.2, -10.5),
    (-1.3, -10.3),
    (-0.2, -11.0),
    (1.5, -13.3),
    (3.0, -15.9),
    (4.7, -18.8),
    (6.4, -21.4),
    (8.0, -23.7),
    (10.2, -25.6),
    (12.3, -26.5),
    (14.2, -26.5),
    (15.5, -25.6),
    (16.2, -23.9),
    (16.4, -21.8),
    (16.1, -19.3),
    (15.2, -16.7),
    (14.2, -14.4),
    (14.0, -12.5),
    (14.6, -11.2),
    (16.1, -10.2),
    (18.0, -9.7),
    (20.1, -9.9),
    (22.0, -10.8),
    (23.5, -12.1),
    (24.6, -14.2),
    (25.0, -16.3),
    (24.6, -18.4),
    (22.4, -20.5),
    (20.7, -22.2),
    (19.5, -24.6),
    (19.3, -26.9),
    (20.3, -28.6),
    (22.9, -29.6),
    (26.2, -29.6),
    (29.2, -29.2),
    (30.9, -29.0),
  )
  let edge = resample(spline-through(profile, n: 8), 0.8)
  scene(oblique(54deg), 1, cylinder-strip(edge, 13, 3))
}

// The view `view` turned in the page by the angle `roll`.
#let rolled(view, roll) = (
  project: p => {
    let (x, y) = (view.project)(p)
    let (c, s) = (calc.cos(roll), calc.sin(roll))
    (x * c - y * s, x * s + y * c)
  },
  toward: view.toward,
)

// Рис. 33. A ruled surface ρ(s) + λe(s), 0 ⩽ s ⩽ 2,5π, 0 ⩽ λ ⩽ 1: the
// rulings along e(s) = (cos s, sin s, −0,3) leave the line ρ(s) = (0, 0,
// −h(s)), where h is 0 for s ⩽ 0,75π, 1,3 for s ⩾ 1,75π and rises smoothly
// between; the rulings every 18°, the lines λ = k/14.
#let ruled-surface() = {
  let view = rolled(orthographic(260deg, 40deg), 16.7deg)
  let top = 2.5 * calc.pi
  // h(s): still at the ends, rising smoothly in the middle.
  let rise(s) = {
    let t = calc.clamp((s - 0.3 * top) / (0.4 * top), 0, 1)
    1.3 * t * t * (3 - 2 * t)
  }
  let f(s, l) = (l * calc.cos(s), l * calc.sin(s), -rise(s) - 0.3 * l)
  scene(
    view,
    19.5,
    fine-surface(f, steps(0, top, 25), steps(0, 1, 14), fine: 2),
  )
}

// The angle of the vector (x, y) of the plane, a float in radians.
#let direction((x, y)) = calc.atan2(x, y).rad()

// A plane curve of arcs and segments as a function of its length: `pieces`
// are arcs (centre, radius, start angle, signed turn) and segments (start,
// angle, length); the result maps s to the point and the angle of the
// tangent there.
#let pieced(pieces) = s => {
  let rest = s
  let k = 0
  while k < pieces.len() - 1 and rest > pieces.at(k).length {
    rest -= pieces.at(k).length
    k += 1
  }
  let it = pieces.at(k)
  if it.kind == "arc" {
    let sign = if it.turn > 0 { 1 } else { -1 }
    let a = it.from + sign * rest / it.radius
    (
      vec-add(it.center, vec-scale(it.radius, (calc.cos(a), calc.sin(a)))),
      a + sign * calc.pi / 2,
    )
  } else {
    let (c, d) = (calc.cos(it.angle), calc.sin(it.angle))
    (vec-add(it.start, vec-scale(rest, (c, d))), it.angle)
  }
}

#let arc-piece(center, radius, from, turn) = (
  kind: "arc",
  center: center,
  radius: radius,
  from: from,
  turn: turn,
  length: radius * calc.abs(turn),
)

#let segment-piece(start, angle, length) = (
  kind: "line",
  start: start,
  angle: angle,
  length: length,
)

// Рис. 34. A canal surface: the tube r = ρ + R(n cos φ + b sin φ) of radius
// R = 8,2 mm about a plane curve ρ of segments and arcs of radius 9,4 mm, a
// little more than R, so that the tube nearly closes up on the inner side of
// each turn. The curve winds clockwise about C₁ and C₂ and anticlockwise
// about C₃; the tube is drawn with its circles s = const every 2,5 mm and
// the lines φ = kπ/10, the plane of the curve seen from above at 30°.
#let canal-surface() = {
  let view = orthographic(0deg, 30deg)
  let (big, small) = (8.2, 9.4)
  let (c1, c2, c3) = ((0, 0), (18.3, -30.2), (1.5, -62))
  let full = 2 * calc.pi
  // Clockwise about c1 and c2: the segment between them parallel to c1c2.
  let along = direction(vec-add(c2, vec-scale(-1, c1)))
  let off12 = along + calc.pi / 2
  let start = 160deg.rad()
  // Clockwise about c2, anticlockwise about c3: the segment crosses c2c3.
  let to3 = vec-add(c3, vec-scale(-1, c2))
  let d23 = calc.sqrt(vec-dot(to3, to3))
  let tilt = calc.asin(2 * small / d23).rad()
  let t23 = direction(to3) - tilt
  let off23 = t23 + calc.pi / 2
  let exit = -40deg.rad()
  let last = exit - calc.pi / 2
  let cw(a, b) = -calc.rem-euclid(a - b, full)
  let ccw(a, b) = calc.rem-euclid(b - a, full)
  let on(c, a) = vec-add(c, vec-scale(small, (calc.cos(a), calc.sin(a))))
  let pieces = (
    arc-piece(c1, small, start, cw(start, off12)),
    segment-piece(on(c1, off12), along, distance(c1, c2)),
    arc-piece(c2, small, off12, cw(off12, off23)),
    segment-piece(
      on(c2, off23),
      t23,
      calc.sqrt(d23 * d23 - 4 * small * small),
    ),
    arc-piece(c3, small, off23 + calc.pi, ccw(off23 + calc.pi, last)),
    segment-piece(on(c3, last), exit, 18),
  )
  let path = pieced(pieces)
  let f(s, phi) = {
    let ((x, y), a) = path(s)
    let r = big * calc.cos(phi)
    (x - r * calc.sin(a), y + r * calc.cos(a), big * calc.sin(phi))
  }
  let total = pieces.map(it => it.length).sum()
  let ss = steps(0, total, int(calc.round(total / 2.5)))
  let phis = turn(20)
  scene(
    view,
    1,
    fine-surface(f, ss, phis, fine: 1, bend: 3),
    contour(
      f,
      steps(0, total, 2 * (ss.len() - 1)),
      turn(60),
      view,
      lift: 1.5,
    ),
  )
}

// Рис. 35. The catenoid of problem 5.2 к), a = 1, |z| ⩽ 1,5: the
// parallels z = 3k/16 and the meridians φ = kπ/8.
#let catenoid-surface() = {
  let view = orthographic(101.25deg, 38deg)
  let f(z, phi) = (
    calc.cosh(z) * calc.cos(phi),
    calc.cosh(z) * calc.sin(phi),
    z,
  )
  scene(
    view,
    10.2,
    outlined(f, steps(-1.5, 1.5, 16), turn(16), view, fine: 2, trace: 3),
  )
}

// Рис. 36. The pseudosphere of problem 5.3, a = 1, between the parallels
// u = 0,13 and u = π − 0,13 (radius sin 0,13 ≈ a/8): the parallels in eight
// equal steps of u on either side of the edge u = π/2, the meridians
// v = kπ/8. As printed, the heights are drawn at half the scale of the
// widths. The two halves meet at the sharp edge seen almost edge-on: no
// `folds`.
#let beltrami-pseudosphere() = {
  let view = orthographic(90deg, 21.5deg)
  let f(u, v) = (
    calc.sin(u) * calc.cos(v),
    calc.sin(u) * calc.sin(v),
    (calc.ln(calc.tan(u / 2)) + calc.cos(u)) / 2,
  )
  let low = 0.13
  let us = (
    steps(low, calc.pi / 2, 8) + steps(calc.pi / 2, calc.pi - low, 8).slice(1)
  )
  scene(
    view,
    29.4,
    folds: false,
    outlined(f, us, turn(16), view, fine: 2, trace: 3, lift: 0.15),
  )
}

// A bold curve on a surface.
#let bold-stroke = (thickness: 1.2pt, cap: "round", join: "round")

// The helicoid of Рис. 37 and 43, (u cos v, u sin v, av) with a = 0,234,
// |u| ⩽ 1, between the rulings v = −3,42 and v = 1,70: the helices u = k/12
// and 25 rulings in equal steps of v, with `extra` items on it. With a
// `shift`, v is counted from the ruling v = −`shift`: the helicoid and the
// eye turn together about the axis, the picture stays.
#let helicoid-a = 0.234
#let helicoid(u, v) = (u * calc.cos(v), u * calc.sin(v), helicoid-a * v)
#let helicoid-rulings(shift) = steps(-3.42 + shift, 1.7 + shift, 24)
#let helicoid-picture(shift: 0, ..extra) = scene(
  orthographic(25deg + shift * 1rad, 27deg),
  31.26,
  fine-surface(helicoid, steps(-1, 1, 24), helicoid-rulings(shift), fine: 1),
  ..extra,
)

// Рис. 37. The helicoid of problem 5.6, a = 0,234, and on it, bold, the
// lines u + v = 0 and u − v = 0, |v| ⩽ 1.
#let helicoid-two-lines() = helicoid-picture(
  space-curve(
    sample(t => helicoid(t, t), -1, 1),
    stroke: bold-stroke,
    lift: 0.1,
  ),
  space-curve(
    sample(t => helicoid(-t, t), -1, 1),
    stroke: bold-stroke,
    lift: 0.1,
  ),
)

// The paraboloid of revolution of problem 5.14, (u cos v, u sin v, u²/2)
// (`turned` upside down: z = −u²/2), 0 ⩽ u ⩽ `top`, seen in `view`: the
// parallels in eight equal steps of u, the meridians v = kπ/6. Bold, its
// curve v = c ± g(u), g(u) = √(u² + 1) + ln((√(u² + 1) − 1)/u), which
// bisects the angles between the coordinate lines, from the angle `edge` on
// the edge u = `top` down to u = 0,05.
#let paraboloid-picture(view, unit, top, edge, sign, turned: false) = {
  let lift = if turned { -1 } else { 1 }
  let f(u, v) = (u * calc.cos(v), u * calc.sin(v), lift * u * u / 2)
  let g(u) = {
    let w = calc.sqrt(u * u + 1)
    w + calc.ln((w - 1) / u)
  }
  let v(u) = edge.rad() + sign * (g(u) - g(top))
  scene(
    view,
    unit,
    outlined(f, steps(0, top, 8), turn(12), view, fine: 4),
    space-curve(
      sample(u => f(u, v(u)), 0.05, top, n: 300),
      stroke: bold-stroke,
      lift: 0.08 * top,
    ),
  )
}

// Рис. 38. The paraboloid seen from below, u ⩽ 2,05.
#let paraboloid-bisector() = paraboloid-picture(
  orthographic(18deg, -29.7deg),
  10.59,
  2.05,
  -20deg,
  1,
)

// Рис. 39. The paraboloid turned upside down, seen from above, u ⩽ 4.
#let paraboloid-lines() = paraboloid-picture(
  orthographic(17.6deg, 46.7deg),
  3.66,
  4,
  212.6deg,
  -1,
  turned: true,
)

// Рис. 40. The surface of problem 5.15, a = 1, (u cos v, u sin v, arch u),
// 1,03 ⩽ u ⩽ 1,87, seen from below; as printed, the heights are drawn 3,64
// times larger than the widths. The parallels in eleven equal steps of u,
// the meridians v = kπ/12; bold, two of the curves v = arch u + c, which
// cross the meridians at the angle π/4.
#let loxodromes() = {
  let k = 3.64
  let (low, top) = (1.03, 1.87)
  let arch(u) = calc.ln(u + calc.sqrt(u * u - 1))
  let f(u, v) = (u * calc.cos(v), u * calc.sin(v), k * arch(u))
  let curve(from) = space-curve(
    sample(u => f(u, from.rad() + arch(u) - arch(low)), low, top, n: 60),
    stroke: bold-stroke,
    lift: 0.15,
  )
  let view = orthographic(3.6deg, -11.7deg)
  scene(
    view,
    14.11,
    outlined(f, steps(low, top, 11), turn(24), view, fine: 2, trace: 3),
    curve(-141.4deg),
    curve(-81.4deg),
  )
}

// Рис. 41. The unit sphere (cos φ cos λ, cos φ sin λ, sin φ): the parallels
// φ = kπ/10, the meridians λ = kπ/6; bold, the loxodrome λ = c + ln tg(π/4 +
// φ/2) of problem 5.17, which crosses the meridians at the angle π/4, drawn
// through φ = 2 arctg e^t − π/2, λ = c + t, |t| ⩽ 5.
#let sphere-loxodrome() = {
  let view = orthographic(20.6deg, 19.2deg)
  let f(phi, lam) = (
    calc.cos(phi) * calc.cos(lam),
    calc.cos(phi) * calc.sin(lam),
    calc.sin(phi),
  )
  let c = -31deg.rad()
  let lat(t) = 2 * calc.atan(calc.exp(t)).rad() - calc.pi / 2
  scene(
    view,
    24.02,
    outlined(
      f,
      steps(-calc.pi / 2, calc.pi / 2, 10),
      turn(12),
      view,
      fine: 2,
      trace: 3,
    ),
    space-curve(
      sample(t => f(lat(t), c + t), -5, 5, n: 400),
      stroke: bold-stroke,
      lift: 0.2,
    ),
  )
}

// Рис. 42. A sketch of the loxodrome as printed (lengths in millimetres):
// the outline of the sphere, its equator with the back half dashed, and the
// curve, which winds out of a spiral about the north pole and into a spiral
// about the south pole.
#let sphere-loxodrome-poles() = drawing({
  import cetz.draw: circle, line
  let centre = (26.67, -26.67)
  let equator(t0, t1) = sample(
    t => vec-add(centre, (24.05 * calc.cos(t), 7.28 * calc.sin(t))),
    t0,
    t1,
    n: 90,
  )
  let curve = (
    (28.4, -7.9),
    (28.4, -7.7),
    (27.8, -7.2),
    (27.4, -7.0),
    (26.7, -7.1),
    (25.7, -7.2),
    (24.7, -7.5),
    (24.2, -7.9),
    (24.0, -8.3),
    (24.2, -8.9),
    (24.8, -9.2),
    (25.7, -9.4),
    (27.0, -9.4),
    (28.5, -9.2),
    (29.1, -8.9),
    (29.4, -8.5),
    (29.6, -7.8),
    (29.8, -7.4),
    (30.2, -7.4),
    (30.9, -7.6),
    (31.5, -8.0),
    (31.7, -8.4),
    (31.6, -8.8),
    (31.3, -9.1),
    (30.7, -9.5),
    (29.8, -9.9),
    (28.1, -10.4),
    (25.8, -10.5),
    (24.1, -10.3),
    (22.6, -9.8),
    (22.0, -9.4),
    (21.8, -9.0),
    (21.7, -8.3),
    (21.8, -7.8),
    (22.1, -7.5),
    (23.2, -6.8),
    (24.4, -6.4),
    (26.6, -6.0),
    (28.9, -6.0),
    (30.9, -6.2),
    (32.6, -6.7),
    (33.7, -7.3),
    (34.4, -8.0),
    (34.6, -8.4),
    (34.7, -8.9),
    (34.6, -9.6),
    (34.0, -10.4),
    (33.0, -11.1),
    (31.4, -11.8),
    (29.9, -12.2),
    (27.9, -12.5),
    (26.7, -12.5),
    (24.4, -12.5),
    (22.1, -12.2),
    (20.9, -11.8),
    (19.8, -11.3),
    (19.0, -10.6),
    (18.5, -9.8),
    (18.4, -8.8),
    (18.7, -7.9),
    (19.3, -7.1),
    (20.3, -6.4),
    (21.6, -5.6),
    (22.8, -5.2),
    (24.6, -4.9),
    (26.8, -4.6),
    (29.1, -4.6),
    (30.6, -4.7),
    (31.9, -4.9),
    (33.3, -5.3),
    (34.8, -5.8),
    (35.9, -6.4),
    (37.1, -7.3),
    (38.3, -8.3),
    (39.3, -9.4),
    (40.1, -10.4),
    (40.7, -11.5),
    (41.3, -12.9),
    (42.0, -15.6),
    (42.2, -18.3),
    (41.8, -20.3),
    (40.9, -22.7),
    (39.6, -24.8),
    (37.1, -27.7),
    (35.4, -29.3),
    (33.2, -30.9),
    (31.1, -32.3),
    (28.4, -33.7),
    (24.3, -35.1),
    (21.9, -35.7),
    (19.9, -36.1),
    (17.4, -36.5),
    (14.9, -36.6),
    (11.8, -36.6),
    (9.5, -36.3),
    (7.3, -35.8),
    (5.9, -35.4),
    (5.0, -34.9),
    (4.4, -34.5),
    (4.1, -34.1),
    (3.9, -33.6),
    (3.9, -33.1),
    (4.3, -32.1),
    (5.1, -31.2),
    (6.5, -30.3),
    (8.0, -29.6),
    (10.4, -28.8),
    (13.3, -28.0),
    (15.4, -27.7),
    (17.9, -27.4),
    (23.8, -27.2),
    (28.9, -27.7),
    (33.4, -28.4),
    (36.6, -29.3),
    (39.0, -30.2),
    (40.9, -31.2),
    (42.8, -32.6),
    (44.0, -34.0),
    (44.3, -34.6),
    (44.5, -35.4),
    (44.6, -36.6),
    (44.0, -38.3),
    (43.1, -39.8),
    (41.7, -41.6),
    (39.9, -43.3),
    (37.4, -45.0),
    (35.1, -46.2),
    (32.8, -47.1),
    (30.5, -47.6),
    (28.0, -47.9),
    (25.5, -47.8),
    (21.7, -47.5),
    (20.2, -47.1),
    (18.8, -46.7),
    (17.6, -46.2),
    (16.8, -45.6),
    (16.0, -44.9),
    (15.6, -44.3),
    (15.5, -43.6),
    (15.5, -42.6),
    (15.8, -41.9),
    (16.2, -41.3),
    (17.0, -40.7),
    (18.1, -40.0),
    (19.2, -39.5),
    (20.4, -39.1),
    (23.7, -38.5),
    (27.0, -38.4),
    (29.7, -38.6),
    (31.2, -38.8),
    (32.5, -39.1),
    (33.4, -39.6),
    (34.2, -40.1),
    (34.7, -40.7),
    (34.9, -41.1),
    (34.9, -41.6),
    (34.7, -42.5),
    (34.1, -43.3),
    (33.1, -44.1),
    (31.5, -44.9),
    (30.1, -45.4),
    (28.4, -45.7),
    (26.1, -45.9),
    (23.8, -45.8),
    (21.6, -45.3),
    (20.2, -44.8),
    (19.6, -44.3),
    (19.3, -44.0),
    (19.1, -43.6),
    (19.0, -43.1),
    (19.1, -42.6),
    (19.5, -42.0),
    (20.7, -41.2),
    (22.3, -40.4),
    (24.3, -40.0),
    (26.3, -39.8),
    (28.6, -40.0),
    (29.6, -40.3),
    (30.2, -40.6),
    (30.8, -41.1),
    (31.1, -41.7),
    (31.1, -42.2),
    (30.8, -42.8),
    (30.2, -43.3),
    (29.6, -43.7),
    (28.6, -44.0),
    (27.6, -44.3),
    (26.1, -44.4),
    (25.1, -44.4),
    (23.9, -44.2),
    (22.9, -43.9),
    (22.4, -43.5),
    (22.2, -43.1),
    (22.3, -42.4),
    (22.8, -41.8),
    (23.6, -41.3),
    (24.8, -41.0),
    (26.3, -40.9),
    (27.6, -41.1),
    (28.0, -41.3),
    (28.3, -41.7),
    (28.4, -42.3),
    (28.0, -42.8),
    (26.8, -43.3),
  )
  circle(centre, radius: 24.17)
  line(..equator(0, calc.pi), stroke: (dash: (1.7mm, 0.7mm)))
  line(..equator(calc.pi, 2 * calc.pi))
  line(..spline-through(curve, n: 4), stroke: bold-stroke)
  for pole in ((26.92, -8.3), (26.32, -42.55)) {
    circle(pole, radius: 0.3, fill: black, stroke: none)
  }
})

// Рис. 43. The helicoid of problem 5.20 drawn as in Рис. 37, its point
// (u, v) at the point (au, v) of the picture: the mirror image of the
// surface at the scale a. Stippled, the triangle 0 ⩽ u ⩽ sh v, 0 ⩽ v ⩽ 1,5
// with the coordinate lines of the picture over it; bold, its side u = sh v.
#let helicoid-triangle() = {
  let (shift, top) = (0.43, 1.5)
  let f = helicoid
  let edge(v) = helicoid-a * calc.sinh(v)
  let inside = surface(
    (s, v) => f(s * edge(v), v),
    steps(0, 1, 6),
    steps(0, top, 24),
    fill: shade,
    bend: 2,
    hide: (s, v) => true,
  ).map(cell => cell + (lift: 0.02))
  let rulings = helicoid-rulings(shift)
    .filter(v => 0 < v and v < top)
    .map(v => space-curve(sample(t => f(t, v), 0, edge(v), n: 8), lift: 0.04))
  let helices = range(1, 13)
    .map(k => k / 12)
    .filter(u => u < edge(top))
    .map(u => space-curve(
      sample(v => f(u, v), calc.asinh(u / helicoid-a), top, n: 24),
      lift: 0.04,
    ))
  helicoid-picture(
    shift: shift,
    inside,
    rulings,
    helices,
    space-curve(sample(v => f(0, v), 0, top, n: 4), lift: 0.04),
    space-curve(sample(t => f(t, top), 0, edge(top), n: 8), lift: 0.04),
    space-curve(
      sample(v => f(edge(v), v), 0, top),
      stroke: bold-stroke,
      lift: 0.04,
    ),
  )
}

// Рис. 44. The spherical lune of problem 5.21 on the unit sphere seen along
// its z-axis, the page being the xy-plane: its vertex V = (−0,061; 0,835;
// 0,547) in front, the vertex −V behind; its sides, halves of great circles,
// leave V along A = (−0,337; −0,533; 0,776) and along A turned through the
// angle α = 43° about V. The great circles are solid in front and dashed
// behind; the visible part of the lune is stippled; dots mark V and −V.
#let spherical-lune() = lettered-drawing({
  import cetz.draw: circle, content, line, set-style
  set-style(stroke: (thickness: thick-line))
  let radius = 19
  let at(p) = vec-scale(radius / calc.sqrt(vec-dot(p, p)), p.slice(0, 2))
  let v = (-0.061, 0.835, 0.547)
  let a = (-0.337, -0.533, 0.776)
  let side(s) = vec-add(
    vec-scale(calc.cos(s), a),
    vec-scale(-calc.sin(s), vec-cross(v, a)),
  )
  let arc(w, to) = sample(
    t => vec-add(vec-scale(calc.cos(t), v), vec-scale(calc.sin(t), w)),
    0,
    to,
    n: 240,
  )
  let sides = (side(0), side(43deg.rad()))
  let lune = arc(sides.first(), calc.pi) + arc(sides.last(), calc.pi).rev()
  line(
    ..polygon-part-where(lune, p => p.at(2)).map(at),
    close: true,
    fill: stipple,
    stroke: none,
  )
  circle((0, 0), radius: radius)
  for w in sides {
    seen-hidden(at, p => p.at(2) >= 0, arc(w, 2 * calc.pi))
  }
  for p in (v, vec-scale(-1, v)) { spot(at(p)) }
  content((16.6, -13), $S^2$)
})

// Рис. 45. The catenoid (ch v cos u, ch v sin u, v) cut along its meridian
// u = ±π and bent into the helicoid (sh v sin u, −sh v cos u, u) through
// the surfaces (cos θ sh v sin u + sin θ ch v cos u, −cos θ sh v cos u +
// sin θ ch v sin u, u cos θ + v sin θ), |u| ⩽ π, |v| ⩽ 0,82, all with the
// metric ch² v (du² + dv²): θ = 90°, 80°, 60°, 40°, 20°, 0° in the panels
// а–е, one beside the other, each with the z-axis. The meridians u = kπ/4,
// the parallels in four equal steps of v. As printed, the heights are drawn
// at 0,78 of the widths, and the labels stand by points (u, v) of each
// surface: p by the parallel v = 0, m by the meridian u = π/4, inside the
// surface. In the panels г and д the cells there are too small for the
// labels: p stands in the middle of its cell and m beyond the lower end of
// the meridian, at the outline.
#let catenoid-bending() = {
  let (high, rise, gap, axis) = (0.82, 0.78, 17.6 / 5.57, 2.73)
  let view = orthographic(90deg, 9deg)
  // The points of p and m, the side of m towards its point and the gap.
  let inside = ((0.21, -0.16), (0.8, -0.66, "east", 0.4mm))
  let twisted = (
    (calc.pi / 8, -high / 3),
    (calc.pi / 4, -high, "west", 0.8mm),
  )
  let panel(k, theta, ((pu, pv), (mu, mv, side, room))) = {
    let (c, s) = (calc.cos(theta), calc.sin(theta))
    let f(u, v) = (
      c * calc.sinh(v) * calc.sin(u) + s * calc.cosh(v) * calc.cos(u),
      gap * k - c * calc.sinh(v) * calc.cos(u) + s * calc.cosh(v) * calc.sin(u),
      rise * (u * c + v * s),
    )
    // The names of the points, small, as printed, in cut-outs of the mesh.
    let point-name(body) = cutout(text(size: 6.5pt, body))
    let letter = text(
      size: 10pt,
      top-edge: "x-height",
      bottom-edge: "baseline",
      emph("абвгде".clusters().at(k)),
    )
    (
      fine-surface(
        f,
        steps(-calc.pi, calc.pi, 8),
        steps(-high, high, 4),
        fine: 4,
      ),
      contour(
        f,
        steps(-calc.pi, calc.pi, 48),
        steps(-high, high, 24),
        view,
        lift: 0.25,
      ),
      space-curve(
        sample(t => (0, gap * k, t), -axis, axis, n: 60),
      ),
      tag(f(pu, pv), point-name($p$)),
      tag(f(mu, mv), point-name($m$), anchor: side, padding: room),
      tag((0, gap * k, -axis), letter, anchor: "north", padding: 1.2mm),
    )
  }
  scene(
    view,
    5.57,
    ..(
      (90deg, inside),
      (80deg, inside),
      (60deg, inside),
      (40deg, twisted),
      (20deg, twisted),
      (0deg, inside),
    )
      .enumerate()
      .map(((k, (theta, labels))) => panel(k, theta.rad(), labels)),
  )
}
