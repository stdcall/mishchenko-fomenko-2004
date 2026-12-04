// The figures of § 3: the stereographic projections of the sphere and of
// the pseudosphere, lines and triangles of the Lobachevsky plane in its two
// models and on the sphere, each drawn from the data that define it.
#import "common.typ": (
  cetz, drawing, facing, hidden, inside-polygon, orthographic, runs-where,
  sample, seen-hidden, spot, stipple, thick-line, vec-add, vec-cross, vec-dot,
  vec-scale, vec-unit,
)

// The small arrowheads of the figures of § 3.
#let small-tip = (length: 1.6mm, width: 0.8mm, inset: 0.4mm)

// Points of the segment from a to b, in the plane or in space.
#let segment-points(a, b, n: 100) = sample(
  t => a.zip(b).map(((x, y)) => x + (y - x) * t),
  0,
  1,
  n: n,
)

// The arc of the circle about `center` of radius r from the angle `from`
// to the angle `to`, the shorter way round.
#let short-arc(center, r, from, to, n: 60) = {
  let turn = to - from
  if turn > 180deg { turn -= 360deg } else if turn < -180deg {
    turn += 360deg
  }
  sample(
    t => (center.at(0) + r * calc.cos(t), center.at(1) + r * calc.sin(t)),
    from,
    from + turn,
    n: n,
  )
}

// The angle at which the point p is seen from `center`.
#let bearing(center, p) = calc.atan2(
  p.at(0) - center.at(0),
  p.at(1) - center.at(1),
)

// A line of the Poincaré disc of radius 1 given by its ends on the absolute
// at the angles `from` and `to`: the arc of the circle orthogonal to the
// absolute through them. Its centre and radius.
#let orthogonal-circle(from, to) = {
  let (middle, half) = ((from + to) / 2, (to - from) / 2)
  let distance = 1 / calc.cos(half)
  (
    (distance * calc.cos(middle), distance * calc.sin(middle)),
    calc.abs(calc.tan(half)),
  )
}

// Рис. 9. The unit sphere x² + y² + z² = 1 over the plane z = 0 and its
// projection from the north pole N: the point P of the sphere at the polar
// angle θ = 72° and the longitude φ = 50° goes to the point Q of the plane
// at the distance ctg(θ/2) from O, on the line NP. The view puts OQ along
// the page. The sphere hides what lies inside it or behind it, the plane
// what lies under it; the hidden edges of the plane are not drawn.
#let stereographic-sphere() = {
  set text(size: 8.5pt)
  // The radius of the sphere in millimetres.
  let radius = 16.2
  let (polar, longitude) = (72deg, 50deg)
  let view = orthographic(longitude, 14.5deg)
  let picture(p) = (view.project)(p)
  let at(p) = picture(p).map(c => c * radius)
  // The unit vectors of the page in space: along OQ and up.
  let along = (calc.cos(longitude), calc.sin(longitude), 0)
  let up = vec-cross(view.toward, along)
  let across = vec-cross((0, 0, 1), along)
  // The plane: a parallelogram, its corners given along OQ and across it.
  let corners = ((-1.26, 1.12), (2.3, 1.12), (1.65, -2.07), (-1.9, -2.07)).map(
    ((u, v)) => vec-add(vec-scale(u, along), vec-scale(v, across)),
  )
  let plane = corners.map(picture)
  let (n, o, s) = ((0, 0, 1), (0, 0, 0), (0, 0, -1))
  let p = vec-add(
    vec-scale(calc.sin(polar), along),
    (0, 0, calc.cos(polar)),
  )
  let q = vec-scale(1 / calc.tan(polar / 2), along)
  let x-end = (2.44, 0, 0)
  let seen(x) = {
    let (u, v) = picture(x)
    let flat = u * u + v * v
    let inside = vec-dot(x, x) < 1 - 1e-9
    let behind = (
      flat < 1 - 1e-6 and vec-dot(x, view.toward) < calc.sqrt(1 - flat) - 1e-6
    )
    let under = x.at(2) < -1e-9 and inside-polygon((u, v), plane)
    not (inside or behind or under)
  }
  let round(a, b) = sample(
    t => vec-add(vec-scale(calc.cos(t), a), vec-scale(calc.sin(t), b)),
    0deg,
    360deg,
    n: 240,
  )
  drawing({
    import cetz.draw: *
    set-style(mark: small-tip)
    for (i, a) in corners.enumerate() {
      let b = corners.at(calc.rem(i + 1, corners.len()))
      for run in runs-where(segment-points(a, b, n: 300), seen) {
        line(..run.map(at))
      }
    }
    seen-hidden(at, seen, round(along, up))
    seen-hidden(at, seen, round((1, 0, 0), (0, 1, 0)))
    for (a, b) in ((n, s), (n, p), (o, p), (p, q), (o, q), (o, (2.2, 0, 0))) {
      seen-hidden(at, seen, segment-points(a, b))
    }
    line(at((2.2, 0, 0)), at(x-end), mark: (end: "stealth"))
    // The angles θ from ON to OP and φ from the axis x to OQ.
    let polar-arc(t) = vec-scale(0.3, vec-add(
      vec-scale(calc.sin(t), along),
      (0, 0, calc.cos(t)),
    ))
    let phi-arc(t) = vec-scale(0.55, (calc.cos(t), calc.sin(t), 0))
    line(..sample(polar-arc, 0deg, polar, n: 30).map(at))
    line(..sample(phi-arc, 0deg, longitude, n: 30).map(at))
    for point in (n, o, s, p, q) { spot(at(point)) }
    for (point, name) in ((n, $N$), (o, $O$), (s, $S$)) {
      content(at(point), name, anchor: "east")
    }
    // The labels of the sphere and of the angles where the book puts them,
    // in units of the radius on the page from O.
    for (place, name) in (
      ((-0.88, 0.67), $S^2$),
      ((0.2, 0.34), $theta$),
      ((0.66, -0.09), $phi$),
    ) {
      content(place.map(c => c * radius), name)
    }
    content(at((2.25, 0, 0)), $x$, anchor: "south")
  })
}

// Рис. 10. The pseudosphere t² − x² − y² = 1, both its sheets up to |t| =
// T, over the plane t = 0, and its projection from the south pole S =
// (0, 0, −1): the point P of the upper sheet goes to the point P′ where the
// line SP meets the plane, inside the unit circle. As printed, the axis t
// is drawn twice as long as x and y. The upper sheet is a bowl open to the
// reader, the lower a dome; the plane hides what lies under it. Short
// strokes along parallels shade both sheets on the right.
#let stereographic-pseudosphere() = {
  set text(size: 8.5pt)
  // Millimetres to the unit of x and y; the unit of t in units of x.
  let unit = 6.7
  let stretch = 2
  let elevation = 11deg
  let view = orthographic(0deg, elevation)
  let at(p) = (view.project)(p).map(c => c * unit)
  // The height on the page of the sheet at the distance r from the axis.
  let height(r) = stretch * calc.sqrt(1 + r * r)
  let rim = 1.97
  let top = height(rim)
  let sheet(side, t, psi) = {
    let r = calc.sqrt(t * t - 1)
    (r * calc.cos(psi), r * calc.sin(psi), side * stretch * t)
  }
  // The plane: a parallelogram, its corners given in the coordinates x, y.
  let plane = ((-1.27, 4.64), (2.34, 4.64), (1.42, -5.29), (-2.25, -5.29)).map(
    ((x, y)) => (x, y, 0),
  )
  let plane-picture = plane.map(view.project)
  let distance(x) = calc.sqrt(x.at(0) * x.at(0) + x.at(1) * x.at(1))
  let in-bowl(x) = x.at(2) > height(distance(x)) and x.at(2) < top
  let in-dome(x) = x.at(2) < -height(distance(x)) and x.at(2) > -top
  // A point is seen if the ray from it towards the reader meets neither the
  // plane nor a sheet: from inside the bowl it must leave through the rim.
  let seen(x) = {
    if x.at(2) < -1e-9 and inside-polygon((view.project)(x), plane-picture) {
      return false
    }
    if in-dome(x) { return false }
    let from-bowl = in-bowl(x)
    for k in range(1, 200) {
      let y = vec-add(x, vec-scale(k * 0.025, view.toward))
      if from-bowl {
        if not in-bowl(y) { return y.at(2) >= top }
      } else if in-bowl(y) or in-dome(y) { return false }
    }
    true
  }
  // The outline of a sheet: the points where it is tangent to the line of
  // sight, from its rim on the left round its pole to its rim on the right.
  let outline(side) = {
    let slope = calc.tan(elevation) / stretch
    let lowest = 1 / calc.sqrt(1 - slope * slope)
    let half = sample(
      t => {
        let y = -side * t * slope
        (calc.sqrt(calc.max(t * t - 1 - y * y, 0)), y, side * stretch * t)
      },
      lowest,
      top / stretch,
      n: 80,
    )
    half.rev().map(((x, y, z)) => (-x, y, z)) + half
  }
  let circle-at(r, z) = sample(
    t => (r * calc.cos(t), r * calc.sin(t), z),
    0deg,
    360deg,
    n: 120,
  )
  let (n, o, s) = ((0, 0, stretch), (0, 0, 0), (0, 0, -stretch))
  let p = sheet(1, 1.92, 225deg)
  let trace = (p.at(0) / (1 + 1.92), p.at(1) / (1 + 1.92), 0)
  drawing({
    import cetz.draw: *
    set-style(mark: small-tip)
    line(..plane.map(at), close: true)
    line(..circle-at(1, 0).map(at))
    line(..circle-at(rim, top).map(at))
    seen-hidden(at, x => x.at(1) <= 0, circle-at(rim, -top))
    for side in (1, -1) { line(..outline(side).map(at)) }
    // The strokes: (t, length) along the parallels from the longitude ψ.
    for (side, psi, strokes) in (
      (
        1,
        -20deg,
        (
          (1.45, 2deg),
          (1.57, 4deg),
          (1.69, 6deg),
          (1.81, 7deg),
          (1.9, 8deg),
          (1.97, 9deg),
          (2.02, 9deg),
          (2.07, 9deg),
        ),
      ),
      (
        -1,
        -45deg,
        (
          (1.56, 2deg),
          (1.71, 4deg),
          (1.85, 6deg),
          (2.0, 7deg),
          (2.1, 8deg),
          (2.15, 8deg),
        ),
      ),
    ) {
      for (t, length) in strokes {
        line(..sample(a => sheet(side, t, a), psi, psi - length, n: 8).map(at))
      }
    }
    seen-hidden(at, seen, segment-points((0, 0, top + 0.5), (0, 0, -top - 1)))
    line(at((0, 0, top + 0.5)), at((0, 0, top + 1.1)), mark: (end: "stealth"))
    line(
      ..sample(
        r => sheet(1, calc.sqrt(1 + r * r), 225deg),
        calc.sqrt(
          1.92 * 1.92 - 1,
        ),
        0,
        n: 60,
      ).map(at),
    )
    seen-hidden(at, seen, segment-points(p, s))
    line(at(trace), at(o))
    for point in (n, o, s, p, trace) { spot(at(point)) }
    content(at(n), $N$, anchor: "south-west")
    // The unit circle is too flat to hold O beside the centre: O stands
    // over its far point, by the axis.
    content(at((0, 1, 0)), $O$, anchor: "south-west")
    content(at(s), $S$, anchor: "north-west")
  })
}

// Рис. 11. Lines of the Lobachevsky plane. In the unit disc: three
// diameters and three arcs of circles orthogonal to the absolute, each
// given by its ends on the absolute; in the upper half-plane: two vertical
// half-lines and three semicircles about points of the real axis. The
// arrows point to the absolute.
#let lobachevsky-lines() = drawing({
  import cetz.draw: *
  set-style(mark: small-tip)
  let both = (start: "stealth", end: "stealth")
  // The disc of radius 13.1 mm.
  let radius = 13.1
  circle((0, 0), radius: radius)
  for angle in (131.7deg, 95.3deg, 51deg) {
    let end = (radius * calc.cos(angle), radius * calc.sin(angle))
    line(end.map(c => -c), end, mark: both)
  }
  for (from, to) in (
    (153.4deg, 204.4deg),
    (76.9deg, -4.1deg),
    (251.9deg, 367.5deg),
  ) {
    let (center, r) = orthogonal-circle(from, to)
    let ends = (from, to).map(a => bearing(center, (calc.cos(a), calc.sin(a))))
    line(
      ..short-arc(center, r, ..ends, n: 80).map(p => p.map(c => c * radius)),
      mark: both,
    )
  }
  // The half-plane: its absolute from 18 mm to 58.6 mm, 13.55 mm below the
  // centre of the disc.
  let foot = -13.55
  line((18, foot), (58.6, foot))
  for x in (25.8, 36.6) { line((x, 10.6), (x, foot), mark: (end: "stealth")) }
  for (center, r) in ((36.7, 14.27), (41.5, 7.2), (48.26, 5.29)) {
    line(..short-arc((center, foot), r, 180deg, 0.01deg, n: 80), mark: both)
  }
})

// Рис. 12. Triangles of the unit sphere and of the Lobachevsky plane. On
// the sphere, the triangle of the vertices given cut by the equator and two
// great circles through its upper vertex; the hidden halves of the circles
// dashed. In the upper half-plane, the triangle bounded by the unit
// semicircle and two semicircles of radius 0.6 about ±0.565.
#let triangles-lobachevsky-sphere() = drawing({
  import cetz.draw: *
  // The sphere of radius 16.4 mm.
  let radius = 16.4
  let view = orthographic(0deg, 15.7deg)
  let at(p) = (view.project)(p).map(c => c * radius)
  let (upper, left, right) = (
    (0.284, -0.565, 0.775),
    (0.052, -0.9986, 0),
    (0.711, -0.703, 0),
  ).map(vec-unit)
  let great-arc(a, b) = sample(
    s => vec-unit(vec-add(vec-scale(1 - s, a), vec-scale(s, b))),
    0,
    1,
    n: 40,
  )
  circle((0, 0), radius: radius)
  for (a, b) in (((1, 0, 0), (0, 1, 0)), (upper, left), (upper, right)) {
    let w = vec-unit(vec-add(b, vec-scale(-vec-dot(a, b), a)))
    let points = sample(
      t => vec-add(vec-scale(calc.cos(t), a), vec-scale(calc.sin(t), w)),
      0deg,
      360deg,
      n: 240,
    )
    seen-hidden(at, p => facing(view, p), points)
  }
  let edges = (
    great-arc(upper, right),
    great-arc(right, left),
    great-arc(
      left,
      upper,
    ),
  )
  line(..edges.join().map(at), close: true, fill: stipple, stroke: none)
  for edge in edges { line(..edge.map(at), stroke: thick-line) }
  for corner in (upper, left, right) { spot(at(corner)) }
  // The half-plane: the unit 15.88 mm, its absolute 15.3 mm below the
  // centre of the sphere and the semicircles about 34.5 mm to its right.
  let (scale, origin) = (15.88, (34.5, -15.3))
  let to-page((x, y)) = (origin.at(0) + scale * x, origin.at(1) + scale * y)
  let (shift, r) = (0.565, 0.6)
  line(to-page((-1.234, 0)), to-page((1.234, 0)))
  let arc-of(center, r, from, to) = short-arc((center, 0), r, from, to).map(
    to-page,
  )
  for (center, r) in ((0, 1), (-shift, r), (shift, r)) {
    line(..arc-of(center, r, 180deg, 0.01deg))
  }
  // The corners: on the unit semicircle over ∓0.849 and their meeting over 0.
  let side = (r * r - 1 - shift * shift) / (2 * shift)
  let high = calc.sqrt(1 - side * side)
  let (west, east, low) = (
    (side, high),
    (-side, high),
    (
      0,
      calc.sqrt(
        r * r - shift * shift,
      ),
    ),
  )
  let bounds = (
    arc-of(0, 1, bearing((0, 0), west), bearing((0, 0), east)),
    arc-of(shift, r, bearing((shift, 0), east), bearing((shift, 0), low)),
    arc-of(-shift, r, bearing((-shift, 0), low), bearing((-shift, 0), west)),
  )
  line(..bounds.join(), close: true, fill: stipple, stroke: none)
  for bound in bounds { line(..bound, stroke: thick-line) }
  for corner in (west, east, low) { spot(to-page(corner)) }
})

// Рис. 13. Two points A, B of the upper half-plane, on a vertical line and
// on a semicircle about a point of the absolute, and the angles α, β of
// the rays OA, OB from its right end O with the real axis.
#let half-plane-distance() = {
  set text(size: 8.5pt)
  drawing({
    import cetz.draw: *
    // In millimetres, the absolute along x, the vertical line through 0.
    line((-5.8, 0), (57.3, 0))
    line((0, 0), (0, 29.5))
    let (a, b) = ((0, 10.25), (0, 25.8))
    line(a, b, stroke: thick-line)
    for (point, name) in ((a, $A$), (b, $B$)) {
      spot(point)
      content(point, name, anchor: "east")
    }
    content((0, 0), $O$, anchor: "north")
    // The semicircle about 20.8 mm of radius 16.5 mm.
    let (center, r) = (20.8, 16.5)
    let point(angle) = (center + r * calc.cos(angle), r * calc.sin(angle))
    line(..sample(point, 0deg, 180deg, n: 120))
    line(..sample(point, 91.5deg, 145.6deg, n: 40), stroke: thick-line)
    let (a, b, o) = (point(145.6deg), point(91.5deg), point(0deg))
    line(o, a)
    line(o, b)
    for (point, name, side) in ((a, $A$, "east"), (b, $B$, "south")) {
      spot(point)
      content(point, name, anchor: side)
    }
    content(o, $O$, anchor: "north")
    for (end, r, name) in ((a, 6.44, $alpha$), (b, 10.25, $beta$)) {
      let angle = bearing(o, end)
      line(..short-arc(o, r, 0deg, angle).slice(1), ..hidden)
      content(
        (o.at(0) + r * calc.cos(60deg), r * calc.sin(60deg)),
        name,
        anchor: "south-west",
      )
    }
  })
}

// Рис. 14. A regular triangle of the Poincaré disc: three lines, each with
// its ends on the absolute 64° either side of the directions 90°, 210°,
// 330°, meet pairwise at its vertices. Its sides bold, the rest of the
// lines thin with arrows to the absolute.
#let regular-triangle-lobachevsky() = drawing({
  import cetz.draw: *
  set-style(mark: small-tip)
  // The disc of radius 20.9 mm.
  let radius = 20.9
  let half = 64deg
  let lines = (90deg, 210deg, 330deg).map(d => orthogonal-circle(
    d - half,
    d + half,
  ))
  let r = lines.first().at(1)
  // The vertex of lines i and j: the nearer to O of the meetings of their
  // circles, which have one radius.
  let vertex(i, j) = {
    let ((a, _), (b, _)) = (lines.at(i), lines.at(j))
    let middle = vec-scale(1 / 2, vec-add(a, b))
    let gap = vec-add(b, vec-scale(-1, a))
    let length = calc.sqrt(vec-dot(gap, gap))
    let rise = calc.sqrt(r * r - length * length / 4) / length
    let normal = (-gap.at(1) * rise, gap.at(0) * rise)
    (vec-add(middle, normal), vec-add(middle, vec-scale(-1, normal)))
      .sorted(
        key: p => vec-dot(p, p),
      )
      .first()
  }
  let page(points) = points.map(p => p.map(c => c * radius))
  circle((0, 0), radius: radius)
  let sides = ()
  for i in range(3) {
    let (center, r) = lines.at(i)
    let corners = (vertex(i, calc.rem(i + 2, 3)), vertex(i, calc.rem(i + 1, 3)))
    sides.push(short-arc(center, r, ..corners.map(p => bearing(center, p))))
    for corner in corners {
      // The end on the absolute nearer to this vertex.
      let ends = (90deg + 120deg * i - half, 90deg + 120deg * i + half).map(
        a => (calc.cos(a), calc.sin(a)),
      )
      let end = ends
        .sorted(key: e => {
          let d = vec-add(e, vec-scale(-1, corner))
          vec-dot(d, d)
        })
        .first()
      line(
        ..page(short-arc(center, r, bearing(center, corner), bearing(
          center,
          end,
        ))),
        mark: (end: "stealth"),
      )
    }
  }
  line(..page(sides.join()), close: true, fill: stipple, stroke: none)
  for side in sides { line(..page(side), stroke: thick-line) }
})
