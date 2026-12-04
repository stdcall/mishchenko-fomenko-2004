// The figures of § 4: plane curves from their equations, helices on their
// cylinders, osculating circles, the Viviani curve on its sphere and
// cylinder, the tangent image of a helix.
#import "common.typ": (
  arrowed, cetz, complex-over, drawing, hidden, orthographic, plane-axes,
  runs-where, sample, seen-hidden, spot, spot-radius, thick-line, vec-add,
  vec-cross, vec-dot, vec-scale, vec-unit,
)
#import "../main-defs.typ": bf

// The figures of this section: labels at 8.5 pt, the small arrowheads of
// the book.
#let curve-drawing(body) = {
  set text(size: 8.5pt)
  drawing({
    cetz.draw.set-style(mark: (length: 2.2mm, width: 1mm, inset: 0.5mm))
    body
  })
}

// The dots of a dotted line, as printed.
#let dotted = (
  stroke: (thickness: 0.9pt, dash: (array: (0mm, 0.9mm)), cap: "round"),
)

// The axis of a cylinder: long dashes parted by dots.
#let dash-dot = (
  stroke: (thickness: 0.5pt, dash: (array: (6.5mm, 0.8mm, 0mm, 0.8mm))),
)

// The points of a curve parted into its runs where `keep` holds and where
// it does not, each as (kept, points); neighbouring runs share a point.
#let split-runs(points, keep) = {
  let runs = ()
  for p in points {
    let k = keep(p)
    if runs.len() == 0 or runs.last().at(0) != k {
      let start = if runs.len() == 0 { () } else {
        (runs.last().at(1).last(),)
      }
      runs.push((k, start))
    }
    runs.last().at(1).push(p)
  }
  runs.filter(run => run.at(1).len() > 1)
}

// The point at distance `radius` from `centre` in the direction `angle`.
#let polar(centre, radius, angle) = vec-add(centre, (
  radius * calc.cos(angle),
  radius * calc.sin(angle),
))

// The plane curve through the origin, its tangent there at `angle`, of
// curvature k(s) at the arc length s from the origin, s from `first` to
// `last`: the natural equation integrated in steps of about `step`. Each
// point comes as (s, point, tangent angle in radians).
#let natural-frames(k, angle, first, last, step: 0.01) = {
  let branch(end) = {
    let steps = calc.ceil(calc.abs(end) / step)
    let ds = end / steps
    let (point, turn) = ((0, 0), angle.rad())
    let frames = ((0, point, turn),)
    for i in range(steps) {
      let bend = k((i + 0.5) * ds) * ds
      point = vec-add(point, vec-scale(ds, (
        calc.cos(turn + bend / 2),
        calc.sin(turn + bend / 2),
      )))
      turn += bend
      frames.push(((i + 1) * ds, point, turn))
    }
    frames
  }
  (..branch(first).rev(), ..branch(last).slice(1))
}

// Рис. 15. The S-shaped curve of curvature k(s) = a th(s / 12.339)
// e^(−(s / 28.894)²) at the arc length s from its point of inflection,
// a = 0.0922 for s > 0 and 0.0868 for s < 0, with its normals towards the
// centre of curvature, of length 8.1 before the inflection and 9.3 after
// it: the field turns over at the point of inflection. The dotted lines
// carry the ends of the normals.
#let normal-field() = curve-drawing({
  import cetz.draw: *
  let k(s) = (
    (if s > 0 { 0.0922 } else { 0.0868 })
      * calc.tanh(s / 12.339)
      * calc.exp(-calc.pow(s / 28.894, 2))
  )
  let frames = natural-frames(k, 0deg, -33.6, 33.3, step: 0.1)
  let tip((s, point, turn)) = {
    let (side, length) = if s < 0 { (-1, 8.1) } else { (1, 9.3) }
    polar(point, length, turn * 1rad + side * 90deg)
  }
  let at(s) = frames.sorted(key: f => calc.abs(f.at(0) - s)).first()
  line(..frames.map(f => f.at(1)))
  line(..frames.filter(f => -32 <= f.at(0) and f.at(0) < 0).map(tip), ..dotted)
  line(..frames.filter(f => 0 < f.at(0) and f.at(0) <= 32.5).map(tip), ..dotted)
  for s in (-26.8, -19.5, -11.8, -4, 2.9, 9.8, 18.1, 26.2) {
    arrowed(at(s).at(1), tip(at(s)))
  }
  spot((0, 0))
})

// Рис. 16. The cardioid r = a(1 + cos φ), a = 12.9.
#let cardioid() = curve-drawing({
  import cetz.draw: *
  let a = 12.9
  line(
    ..sample(
      phi => {
        let r = a * (1 + calc.cos(phi))
        (r * calc.cos(phi), r * calc.sin(phi))
      },
      0,
      2 * calc.pi,
      n: 240,
    ),
    close: true,
  )
  plane-axes(
    x-start: -0.62 * a,
    y-start: -1.44 * a,
    2.34 * a,
    1.64 * a,
    origin-name: $0$,
  )
  content((0, a), $a$, anchor: "south-east")
  content((0, -a), $-a$, anchor: "east")
  content((2 * a, 0), $2 a$, anchor: "north-east")
})

// Рис. 17. The spiral of Archimedes r = a φ, 0 ⩽ φ ⩽ 6.71, a = 4.28.
#let archimedes-spiral() = curve-drawing({
  import cetz.draw: *
  let a = 4.28
  line(..sample(
    phi => (a * phi * calc.cos(phi), a * phi * calc.sin(phi)),
    0,
    6.71,
    n: 300,
  ))
  plane-axes(
    x-start: -4.77 * a,
    y-start: -5.85 * a,
    7.68 * a,
    3.7 * a,
    origin-name: $0$,
  )
  content((0, a * calc.pi / 2 + 1.4), $(a pi)/2$, anchor: "west")
  content((-a * calc.pi, 0), $-a pi$, anchor: "north-east")
  content((2 * calc.pi * a, 0), $2 pi a$, anchor: "north-east")
  content((0, -3 * calc.pi * a / 2), $(-3 a pi)/2$, anchor: "north-east")
})

// Рис. 18. The astroid (a cos³ t, a sin³ t), a = 14.2.
#let astroid() = curve-drawing({
  import cetz.draw: *
  let a = 14.2
  line(
    ..sample(
      t => (a * calc.pow(calc.cos(t), 3), a * calc.pow(calc.sin(t), 3)),
      0,
      2 * calc.pi,
      n: 400,
    ),
    close: true,
  )
  plane-axes(
    x-start: -1.19 * a,
    y-start: -1.22 * a,
    1.375 * a,
    1.345 * a,
    origin-name: $0$,
  )
  content((0, a + 0.5), $a$, anchor: "east")
  content((0, -a), $-a$, anchor: "east")
  content((-a, 0), $-a$, anchor: "north")
  content((a, 0), $a$, anchor: "north")
})

// Рис. 19. The cycloid (a(t − sin t), a(1 − cos t)), a = 4.21, from the top
// of one arch to the top of another.
#let cycloid() = curve-drawing({
  import cetz.draw: *
  let a = 4.21
  line(..sample(
    t => (a * (t - calc.sin(t)), a * (1 - calc.cos(t))),
    -9.27,
    9.5,
    n: 500,
  ))
  plane-axes(
    x-start: -9.74 * a,
    y-start: -1.09 * a,
    10.56 * a,
    2.9 * a,
    origin-name: $0$,
  )
  content((-2 * calc.pi * a, 0), $-2 pi a$, anchor: "north")
  content((2 * calc.pi * a, 0), $2 pi a$, anchor: "north")
})

// Рис. 20. The helix of problem 4.7, (r cos t, r sin t, h t) with h > 0
// (right-handed), r = 16.85, the pitch 2π h = 0.806 r, on its cylinder seen
// 14.8° from above: 2.9 turns down from the outline at t = 0, the near half
// first. The far half of the bottom and of the helix is dashed; the axis is
// drawn through.
#let helix() = curve-drawing({
  import cetz.draw: *
  let r = 16.85
  let view = orthographic(0deg, 14.8deg)
  let at = view.project
  let height = 2.78 * r
  let pitch = 0.806 * r
  let start = height - 0.215 * r
  let point(t) = (
    r * calc.cos(t),
    r * calc.sin(t),
    start + pitch * t / (2 * calc.pi),
  )
  let near(p) = p.at(1) < 0
  let rim(z) = sample(
    t => (r * calc.cos(t), r * calc.sin(t), z),
    0,
    2 * calc.pi,
    n: 120,
  )
  line(..rim(height).map(at), close: true)
  seen-hidden(at, near, rim(0))
  for x in (-r, r) { line(at((x, 0, 0)), at((x, 0, height))) }
  seen-hidden(
    at,
    near,
    sample(point, 0, -2.924 * 2 * calc.pi, n: 600),
  )
  line(
    (0, -0.35 * r),
    (0, at((0, 0, height)).at(1) + 0.46 * r),
    ..dash-dot,
  )
})

// Рис. 21. The Frenet frame of the helix (r cos t, r sin t, z₀ + h t) on its
// cylinder, h = 0.374 r, at t = −0.84 on the near side: the vectors v, n, b
// of length 15, the right angle between n and v marked by two arcs.
#let helix-frenet() = curve-drawing({
  import cetz.draw: *
  set-style(mark: (length: 2.6mm, width: 1.2mm, inset: 0.6mm))
  let r = 16.97
  let view = orthographic(0deg, 14.5deg)
  let at = view.project
  let height = 4.03 * r
  let rise = 0.374 * r
  let base = 1.795 * r
  let point(t) = (r * calc.cos(t), r * calc.sin(t), base + rise * t)
  let near(p) = p.at(1) < 0
  let rim(z) = sample(
    t => (r * calc.cos(t), r * calc.sin(t), z),
    0,
    2 * calc.pi,
    n: 120,
  )
  line(..rim(height).map(at), close: true)
  seen-hidden(at, near, rim(0))
  for x in (-r, r) { line(at((x, 0, 0)), at((x, 0, height))) }
  seen-hidden(at, near, sample(point, -4.55, 2 * calc.pi - 0.6, n: 500))
  // The frame.
  let t = -0.84
  let speed = calc.sqrt(r * r + rise * rise)
  let v = (-r * calc.sin(t) / speed, r * calc.cos(t) / speed, rise / speed)
  let n = (-calc.cos(t), -calc.sin(t), 0)
  let b = vec-cross(v, n)
  let p = point(t)
  let foot = at(p)
  let (tip-v, tip-n, tip-b) = (v, n, b).map(u => at(vec-add(
    p,
    vec-scale(15, u),
  )))
  for tip in (tip-v, tip-n, tip-b) { arrowed(foot, tip) }
  for radius in (2.4, 2.9) {
    cetz.angle.angle(foot, tip-v, tip-n, direction: "near", radius: radius)
  }
  spot(foot)
  content(tip-v, $bf(v)$, anchor: "south-east")
  content((rel: (0.6, 0.6), to: tip-n), $bf(n)$, anchor: "south-west")
  content((rel: (1, -2.4), to: tip-b), $bf(b)$, anchor: "west")
})

// Рис. 22. A convex arc y = c u² + d u³, its tangent at M, the distances
// p from O to the tangent and l from O to M.
#let pedal-distance() = curve-drawing({
  import cetz.draw: *
  let (c, d) = (0.01366, 1.947e-4)
  let curve(u) = (u, c * u * u + d * u * u * u)
  let slope(u) = 2 * c * u + 3 * d * u * u
  let m = curve(6.47)
  let along = vec-unit((1, slope(6.47)))
  let o = (-7.15, -22.5)
  let foot = vec-add(m, vec-scale(
    vec-dot(vec-add(o, vec-scale(-1, m)), along),
    along,
  ))
  line(..sample(curve, -16.2, 26.5))
  line(vec-add(m, vec-scale(-29.8, along)), vec-add(m, vec-scale(
    33.7,
    along,
  )))
  arrowed(o, foot)
  arrowed(o, m)
  for q in (o, foot, m) { spot(q) }
  content((-13.8, 4.05), $gamma$)
  content((rel: (0.4, 0.3), to: m), $M$, anchor: "south")
  // The gap of the label from the edge of the spot.
  content(o, $O$, anchor: "north", padding: 1 + spot-radius / 1mm)
  content(vec-scale(0.5, vec-add(o, foot)), $p$, anchor: "east")
  content(vec-scale(0.5, vec-add(o, m)), $l$, anchor: "west")
})

// The curve of curvature k(σ) / R at the arc length σ R from the origin.
#let natural-curve(k, angle, first, last, radius) = natural-frames(
  k,
  angle,
  first,
  last,
).map(frame => vec-scale(radius, frame.at(1)))

// Рис. 23. The curve of curvature k(σ) / R at the arc length σ R from the
// point of contact, R = 14.4, k(σ) = 1 + c th(σ / w) − d (g(σ) − g(0)),
// g(σ) = 1 / (1 + e^(−(σ − m) / 0.06)), c = 1.151, w = 0.257, d = 1.025,
// m = 0.713, and its osculating circle there, of radius R: the curvature
// grows through the point, and the curve crosses the circle.
#let osculating-crossing() = curve-drawing({
  import cetz.draw: *
  let radius = 14.4
  let tilt = 12.15deg
  let step(s) = 1 / (1 + calc.exp(-(s - 0.713) / 0.06))
  let k(s) = 1 + 1.151 * calc.tanh(s / 0.257) - 1.025 * (step(s) - step(0))
  line(..natural-curve(k, tilt, -1.91, 1.36, radius))
  circle(polar((0, 0), radius, 90deg + tilt), radius: radius)
  spot((0, 0))
})

// Рис. 24. The curve of curvature k(σ) / R at the arc length σ R from its
// vertex, R = 14.4, k(σ) = (1 + c σ² / p)^(−p), c = 83, p = 0.53 for σ < 0
// and 0.38 for σ > 0: k(0) = 1, k̇(0) = 0 and k̈(0) = −2c on both sides,
// so the curvature is greatest at the vertex (problem 4.30). The numbers c
// and p are fitted to the printed curve; the tilt 5.51° of the tangent at
// the vertex and the ends of the arc are as printed. With its osculating
// circle there, of radius R, and the radius to the point of contact: the
// circle stays on one side of the curve.
#let osculating-touching() = curve-drawing({
  import cetz.draw: *
  let radius = 14.4
  let tilt = 5.51deg
  let c = 83
  let k(s) = {
    let p = if s < 0 { 0.53 } else { 0.38 }
    calc.pow(1 + c * s * s / p, -p)
  }
  line(..natural-curve(k, tilt, -1.9, 1.58, radius))
  let centre = polar((0, 0), radius, 90deg + tilt)
  circle(centre, radius: radius)
  line(centre, (0, 0))
  spot(centre)
  spot((0, 0))
})

// Рис. 25. A curve whose radius of curvature is ρ₀ e^(β θ) at the tangent
// angle θ (a logarithmic spiral), ρ₀ = 24.41, β = 0.667, from θ = 55.5° to
// −95°: at four of its points the constant vector a, the tangent vector v
// and the angle α between them.
#let constant-vector-angle() = curve-drawing({
  import cetz.draw: *
  let (rho, beta) = (24.41, 0.667)
  let primitive(angle) = complex-over(
    vec-scale(rho * calc.exp(beta * angle.rad()), (
      calc.cos(angle),
      calc.sin(angle),
    )),
    (beta, 1),
  )
  let point(angle) = vec-add(primitive(50deg), vec-scale(
    -1,
    primitive(
      angle,
    ),
  ))
  line(..sample(point, 55.5deg, -95deg, n: 200))
  let along = 73.3deg
  for (angle, length, radius) in (
    (40.8deg, 9.3, 4.3),
    (16.6deg, 9.5, 4.5),
    (-15.5deg, 8.6, 3.2),
    (-65.9deg, 7.5, 2.8),
  ) {
    let p = point(angle)
    let tip = polar(p, 10.2, along)
    arrowed(p, tip)
    arrowed(p, polar(p, length, angle))
    line(..sample(phi => polar(p, radius, phi), angle, along, n: 30))
    spot(p)
    content((rel: (-2.4, -1.7), to: tip), $bf(a)$)
  }
  content(
    (rel: (-1.5, 1.15), to: polar(point(16.6deg), 9.5, 16.6deg)),
    $bf(v)(t)$,
  )
  content((rel: (5.3, 1.6), to: point(-15.5deg)), $alpha(t)$)
})

// Рис. 26. The Viviani curve: the sphere of radius a = 24.4 about O and the
// cylinder of radius a / 2 through O, its axis at 40° to the right of the
// view, seen 6.5° from above. On the sphere: the parallels of latitude 60°,
// 30°, 0°, −30° and the meridians 65°, 35°, 5° left and 25°, 55° right of
// the view; on the cylinder: its rims, its circles at the heights ±0.2 a,
// ±0.6 a, its outline (the lines 90° from the near side) and its lines 20°,
// 23° from the near side and 147°, 191° from it, as printed. The bodies hide
// each other; the curve (a/2 (1 + cos t), a/2 sin t, a sin(t/2)) in the
// frame of the cylinder is dashed where hidden.
#let viviani-curve() = curve-drawing({
  import cetz.draw: *
  let a = 24.4
  let half = a / 2
  let elevation = 6.5deg
  let view = orthographic(0deg, elevation)
  let at = view.project
  let (cb, sb) = (calc.cos(elevation), calc.sin(elevation))
  let toward = view.toward
  // Towards the double point of the curve, and across.
  let turn = 40deg
  let out = (calc.sin(turn), -calc.cos(turn), 0)
  let across = (calc.cos(turn), calc.sin(turn), 0)
  let centre = vec-scale(half, out)
  let (bottom, top) = (-1.03 * a, a)
  let eps = 1e-4 * a
  // The ray from p towards the viewer meets the ball …
  let meets-ball(p) = {
    let pd = vec-dot(p, toward)
    let disc = pd * pd - vec-dot(p, p) + a * a
    disc > 0 and -pd + calc.sqrt(disc) > eps
  }
  // … or the wall of the cylinder; it moves by −cos e in y, sin e in z.
  let meets-wall(p) = {
    let dx = p.at(0) - centre.at(0)
    if calc.abs(dx) >= half { return false }
    let w = calc.sqrt(half * half - dx * dx)
    for y in (centre.at(1) + w, centre.at(1) - w) {
      let t = (p.at(1) - y) / cb
      let z = p.at(2) + t * sb
      if t > eps and bottom <= z and z <= top { return true }
    }
    false
  }
  let seen(p) = not meets-ball(p) and not meets-wall(p)
  let visible(points) = {
    for run in runs-where(points, seen) { line(..run.map(at)) }
  }
  let round(f) = sample(f, 0deg, 360deg, n: 240)
  // The sphere: outline, parallels, meridians.
  let (right, up) = ((1, 0, 0), (0, sb, cb))
  visible(round(u => vec-add(
    vec-scale(a * calc.cos(u), right),
    vec-scale(a * calc.sin(u), up),
  )))
  for lat in (60deg, 30deg, 0deg, -30deg) {
    visible(round(u => (
      a * calc.cos(lat) * calc.cos(u),
      a * calc.cos(lat) * calc.sin(u),
      a * calc.sin(lat),
    )))
  }
  for lon in (-65deg, -35deg, -5deg, 25deg, 55deg) {
    visible(sample(
      lat => (
        a * calc.cos(lat) * calc.sin(lon),
        -a * calc.cos(lat) * calc.cos(lon),
        a * calc.sin(lat),
      ),
      -90deg,
      90deg,
      n: 160,
    ))
  }
  // The cylinder.
  let wall(u, z) = vec-add(centre, (
    half * calc.sin(u),
    -half * calc.cos(u),
    z,
  ))
  for z in (bottom, top, ..(0.6, 0.2, -0.2, -0.6).map(h => h * a)) {
    visible(round(u => wall(u, z)))
  }
  for u in (-90deg, -20deg, 23deg, 90deg, 147deg, 191deg) {
    visible(sample(z => wall(u, z), bottom, top, n: 160))
  }
  // The curve.
  let curve(t) = vec-add(
    vec-scale(half * (1 + calc.cos(t)), out),
    vec-scale(half * calc.sin(t), across),
    (0, 0, a * calc.sin(t / 2)),
  )
  for (shown, run) in split-runs(
    sample(curve, 0, 4 * calc.pi, n: 800),
    seen,
  ) {
    if shown { line(..run.map(at), stroke: thick-line) } else {
      line(..run.map(at), stroke: (
        thickness: thick-line,
        dash: (array: (1.8mm, 0.8mm)),
      ))
    }
  }
})

// Рис. 27. The helix (r cos t, r sin t, h t), r = 8.4, h = 2.77, seen 32.7°
// from above between the lines of its cylinder, with its tangent vectors of
// length 6 at three points of one turn. Its unit tangent vectors, laid off
// from the centre O of the sphere S², rise at the angle arctg(h / r) ≈ 18°
// over the plane of the equator: their ends make the parallel of that
// latitude. The sphere is seen 8° from above, with eleven of the vectors to
// the near half of the parallel.
#let tangent-image() = curve-drawing({
  import cetz.draw: *
  let radius = 16.5
  let (r, h) = (8.4, 2.77)
  // The sphere.
  let globe = orthographic(0deg, 8deg).project
  circle((0, 0), radius: radius)
  let lat = calc.atan(h / r)
  let parallel(u) = globe((
    radius * calc.cos(lat) * calc.cos(u),
    radius * calc.cos(lat) * calc.sin(u),
    radius * calc.sin(lat),
  ))
  line(..sample(parallel, 0deg, 360deg, n: 160), close: true)
  // The ends evenly spaced across the near half.
  for k in range(11) {
    arrowed((0, 0), parallel(-calc.acos(-0.88 + k * 0.176)))
  }
  spot((0, 0))
  for (rho, from, to) in (
    (0.94, -92deg, -3deg),
    (0.815, -82deg, -12deg),
    (0.545, -72deg, -33deg),
  ) {
    line(..sample(
      angle => polar((0, 0), rho * radius, angle),
      from,
      to,
      n: 40,
    ))
  }
  content((-2.3, -1.5), $O$)
  content((-10.3, -15.2), $S^2$)
  // The helix, its axis 37.3 to the right; its turn ends 22.8 above O.
  let screen = orthographic(0deg, 32.7deg).project
  let base = 22.8 / calc.cos(32.7deg) - h * calc.pi
  let point(t) = (r * calc.cos(t), r * calc.sin(t), base + h * t)
  let place(q) = vec-add((37.3, 0), screen(q))
  line(..sample(
    t => place(point(t)),
    -6 * calc.pi + 1.02,
    1.5 * calc.pi,
    n: 900,
  ))
  for x in (37.3 - r, 37.3 + r) { line((x, -24.9), (x, 25.8), ..hidden) }
  let speed = calc.sqrt(r * r + h * h)
  for t in (-3 * calc.pi + 0.5, -2 * calc.pi - 1.277, -2 * calc.pi - 0.65) {
    let tangent = (-r * calc.sin(t), r * calc.cos(t), h).map(c => (
      6 * c / speed
    ))
    arrowed(place(point(t)), place(vec-add(point(t), tangent)))
  }
  bezier((24.5, 15.2), (13.3, 14.6), (18.7, 16.6), mark: (end: "stealth"))
})
