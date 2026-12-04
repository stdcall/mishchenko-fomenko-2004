// The figures of the answers to § 6: the lines of curvature of a triaxial
// ellipsoid with its umbilics, and two surfaces meeting along a curve.
#import "common.typ": (
  cetz, drawing, lettered-drawing, orthographic, spot, thin-line, vec-add,
  vec-dot, vec-scale,
)
#import "../main-defs.typ": bf

// The runs of the curve through `points` (in space) on which `keep` holds,
// each run a list of points.
#let runs-in-space(points, keep) = {
  let runs = ()
  let open = false
  for p in points {
    if keep(p) {
      if not open { runs.push(()) }
      runs.last().push(p)
      open = true
    } else { open = false }
  }
  runs.filter(run => run.len() > 1)
}

// Рис. 117. The ellipsoid x²/a + y²/b + z²/c = 1, a > b > c (a, b, c the
// squares of its semi-axes), with its lines of curvature: the curves where
// the confocal hyperboloids x²/(a − λ) + y²/(b − λ) + z²/(c − λ) = 1 meet
// it, λ = u in (c, b) (one sheet, the lines round the z-axis) and λ = v in
// (b, a) (two sheets, the lines round the x-axis). The lines u → b and
// v → b close round the umbilics (x, y, z) = (±√(a(a − b)/(a − c)), 0,
// ±√(c(b − c)/(a − c))). Only the side facing the viewer is drawn; the
// outline is the projection of the ellipsoid.
#let ellipsoid-umbilics() = drawing({
  import cetz.draw: *
  let (a, b, c) = (2.1 * 2.1, 1.55 * 1.55, 1.2 * 1.2)
  let (azimuth, elevation) = (32deg, 50deg)
  let view = orthographic(azimuth, elevation)
  let unit = 11.4
  let at(p) = (view.project)(p).map(k => k * unit)
  let seen(p) = (
    vec-dot((p.at(0) / a, p.at(1) / b, p.at(2) / c), view.toward) > 0
  )
  let style = (stroke: (thickness: 1.2pt, join: "round", cap: "round"))
  let steps = 360
  let around(f) = range(steps + 1).map(i => f(2 * calc.pi * i / steps))
  let draw-seen(points) = {
    for run in runs-in-space(points, seen) { line(..run.map(at), ..style) }
  }
  // The lines u = const, above and below the plane z = 0.
  for q in (0, 0.28, 0.55, 0.78, 0.93, 0.99) {
    let u = c + (b - c) * q
    for sign in (1, -1) {
      draw-seen(around(t => (
        calc.sqrt(a * (a - u) / (a - c)) * calc.cos(t),
        calc.sqrt(b * (b - u) / (b - c)) * calc.sin(t),
        sign
          * calc.sqrt(c * (u - c) / ((a - c) * (b - c)))
          * calc.sqrt((b - c) + (a - b) * calc.pow(calc.sin(t), 2)),
      )))
    }
  }
  // The lines v = const, on the sides x > 0 and x < 0.
  for q in (0.04, 0.2, 0.42, 0.68, 1) {
    let v = b + (a - b) * q
    for sign in (1, -1) {
      draw-seen(around(s => (
        sign
          * calc.sqrt(a * (a - v) / ((a - b) * (a - c)))
          * calc.sqrt((a - c) - (b - c) * calc.pow(calc.sin(s), 2)),
        calc.sqrt(b * (v - b) / (a - b)) * calc.cos(s),
        calc.sqrt(c * (v - c) / (a - c)) * calc.sin(s),
      )))
    }
  }
  // The outline: the image of the ellipsoid is the ellipse with the matrix
  // P diag(a, b, c) Pᵀ, P the projection; L Lᵀ of it maps the unit circle
  // onto the outline.
  let (ex, ey, ez) = ((1, 0, 0), (0, 1, 0), (0, 0, 1)).map(view.project)
  let m11 = a * ex.at(0) * ex.at(0) + b * ey.at(0) * ey.at(0)
  let m12 = (
    a * ex.at(0) * ex.at(1) + b * ey.at(0) * ey.at(1) + c * ez.at(0) * ez.at(1)
  )
  let m22 = (
    a * ex.at(1) * ex.at(1) + b * ey.at(1) * ey.at(1) + c * ez.at(1) * ez.at(1)
  )
  let l11 = calc.sqrt(m11)
  let l21 = m12 / l11
  let l22 = calc.sqrt(m22 - l21 * l21)
  line(
    ..around(t => (
      l11 * calc.cos(t) * unit,
      (l21 * calc.cos(t) + l22 * calc.sin(t)) * unit,
    )),
    ..style,
  )
  // The umbilic facing the viewer most; the other visible one, near the
  // outline, is left unmarked, as printed.
  let (x0, z0) = (
    calc.sqrt(a * (a - b) / (a - c)),
    calc.sqrt(c * (b - c) / (a - c)),
  )
  let front = ((x0, 0, z0), (-x0, 0, z0), (x0, 0, -z0), (-x0, 0, -z0))
    .sorted(key: p => vec-dot(
      (p.at(0) / a, p.at(1) / b, p.at(2) / c),
      view.toward,
    ))
    .last()
  spot(at(front), radius: 0.8mm)
})

// Рис. 118. Two surfaces through one curve C, the graphs over the plane
// (x, y): M₁ of z = −κx² − μy², and M₂ of the same function less
// x(σ + τy), rising to the left. They meet where x(σ + τy) = 0, along the
// curve C of points x = 0; at its end y = 0 the normals are n₁ = (0, 0, 1)
// and n₂ = (σ, 0, 1)/√(1 + σ²), at the angle θ = arctg σ. To the right of
// C the surface M₁ lies above M₂, to the left M₂ lies above M₁; of each
// surface its wide part on its upper side is drawn, and of the strip on the
// other side what shows below the front edge of the surface above it.
#let intersecting-surfaces() = lettered-drawing({
  import cetz.draw: *
  let (kappa, mu, sigma, tau) = (0.1, 0.015, 0.5, 0)
  let (azimuth, elevation) = (26deg, 29deg)
  let view = orthographic(azimuth, elevation)
  let unit = 7.4
  let at(p) = (view.project)(p).map(k => k * unit)
  let first(x, y) = (x, y, -kappa * x * x - mu * y * y)
  let second(x, y) = {
    let (_, _, z) = first(x, y)
    (x, y, z - x * (sigma + tau * y))
  }
  let depth = 6.9
  // The x-extent of the wide parts, narrower at the back.
  let right(y) = 3.05 - 0.15 * y
  let left(y) = -2.9 + 0.2 * y
  let strip = 2.1
  let steps = 60
  let path(f, from, to) = range(steps + 1).map(i => f(
    from + (to - from) * i / steps,
  ))
  let outline = (thickness: thin-line, join: "round", cap: "round")
  // The front edges y = 0, each through the common point.
  let front-first = path(x => at(first(x, 0)), -strip, right(0))
  let front-second = path(x => at(second(x, 0)), left(0), strip)
  line(..front-first, stroke: outline)
  line(..front-second, stroke: outline)
  // The wide parts: their far sides and back edges.
  line(
    ..path(y => at(first(right(y), y)), 0, depth),
    ..path(x => at(first(x, depth)), right(depth), 0),
    stroke: outline,
  )
  line(
    ..path(y => at(second(left(y), y)), 0, depth),
    ..path(x => at(second(x, depth)), left(depth), 0),
    stroke: outline,
  )
  // The curve C.
  line(..path(y => at(first(0, y)), 0, depth), stroke: outline)
  // The strips below: their sides up to the front edge of the surface above.
  let side-until(points, edge) = {
    let kept = (points.first(),)
    for (p, q) in points.windows(2) {
      let cut = none
      for (r, s) in edge.windows(2) {
        let d = (q.at(0) - p.at(0), q.at(1) - p.at(1))
        let e = (s.at(0) - r.at(0), s.at(1) - r.at(1))
        let det = d.at(0) * e.at(1) - d.at(1) * e.at(0)
        if det != 0 {
          let w = (r.at(0) - p.at(0), r.at(1) - p.at(1))
          let t = (w.at(0) * e.at(1) - w.at(1) * e.at(0)) / det
          let h = (w.at(0) * d.at(1) - w.at(1) * d.at(0)) / det
          if t >= 0 and t <= 1 and h >= 0 and h <= 1 {
            cut = vec-add(p, vec-scale(t, d))
          }
        }
      }
      if cut != none {
        kept.push(cut)
        return kept
      }
      kept.push(q)
    }
    kept
  }
  line(
    ..side-until(path(y => at(first(-strip, y)), 0, depth), front-second),
    stroke: outline,
  )
  line(
    ..side-until(path(y => at(second(strip, y)), 0, depth), front-first),
    stroke: outline,
  )
  // The normals at the common point, the angle between them.
  let origin = at((0, 0, 0))
  let length = 2.6
  let n1 = (0, 0, 1)
  let n2 = vec-scale(1 / calc.sqrt(1 + sigma * sigma), (sigma, 0, 1))
  let tip = (end: "stealth", length: 2.2mm, width: 0.9mm, inset: 0.5mm)
  let ends = (n1, n2).map(n => at(vec-scale(length, n)))
  for end in ends { line(origin, end, mark: tip, stroke: 0.9pt) }
  let angle-of(p) = calc.atan2(p.at(0) - origin.at(0), p.at(1) - origin.at(1))
  let (from, to) = ends.map(angle-of)
  arc(
    origin,
    start: from,
    stop: to,
    radius: 0.38 * length * unit,
    anchor: "origin",
    stroke: 0.5pt,
  )
  let middle = (from + to) / 2
  content(
    vec-add(origin, vec-scale(0.5 * length * unit, (
      calc.cos(middle),
      calc.sin(middle),
    ))),
    $theta$,
  )
  // The names of the normals to the left of their shafts, below the tips.
  for (k, n) in ((0, $bf(n)_1$), (1, $bf(n)_2$)) {
    let near-tip = vec-add(origin, vec-scale(0.95, vec-add(
      ends.at(k),
      vec-scale(-1, origin),
    )))
    content(near-tip, n, anchor: "east", padding: 0.8)
  }
  content(
    at(first(0.55, 0.72 * depth)),
    $C$,
    anchor: "west",
    padding: 1.2,
  )
  // M₁ above its front edge; M₂ on its strip, between the front edges.
  content(at(first(0.72 * right(0), 0)), $M_1$, anchor: "south", padding: 1)
  let x = 0.78 * strip
  content(
    vec-scale(1 / 2, vec-add(at(first(x, 0)), at(second(x, 0)))),
    $M_2$,
  )
  spot(origin, radius: 0.5mm)
})
