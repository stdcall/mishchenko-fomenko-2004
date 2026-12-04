// The figures of § 21: the projective plane glued from a sphere with a
// square hole, the cross-cap and the neighbourhood of its pinch point, the
// figure-eight immersion of the Klein bottle, the Möbius band; Boy's
// surface (at the end of the file).
#import "common.typ": (
  book-picture, cetz, cutout, drawing, inside-convex, lettered-drawing,
  orthographic, sample, seen-hidden, spline-through, spot, vec-add, vec-cross,
  vec-dot, vec-scale, vec-unit,
)
#import "space.typ": mesh

// The lines of the free drawing of Рис. 92, as printed: the computed
// sections set below it take the same weight.
#let figure-line = 0.9pt
// The longer dashes of the hidden lines of these figures.
#let long-dashes = (dash: (array: (2.1mm, 1mm)))

// The curve `points` under the projection `at`: solid where `seen(p)`
// holds, elsewhere dashed with `dashes` or, if `dashes` is none, left out;
// neighbouring pieces share their ends.
#let solid-dashed(at, seen, points, dashes: long-dashes) = {
  let runs = ()
  for p in points {
    let s = seen(p)
    if runs.len() == 0 or runs.last().at(0) != s {
      let start = if runs.len() == 0 { () } else { (runs.last().at(1).last(),) }
      runs.push((s, start))
    }
    runs.last().at(1).push(at(p))
  }
  for (s, run) in runs.filter(run => run.at(1).len() > 1) {
    if s { cetz.draw.line(..run) } else if dashes != none {
      cetz.draw.line(..run, stroke: dashes)
    }
  }
}

// The real roots of a t³ + b t² + c t + d, a ≠ 0: by Cardano's formula,
// or by the cosines when all three are real.
#let cubic-roots(a, b, c, d) = {
  let (b, c, d) = (b / a, c / a, d / a)
  let p = c - b * b / 3
  let q = 2 * b * b * b / 27 - b * c / 3 + d
  let disc = q * q / 4 + p * p * p / 27
  if disc > 0 {
    let r = calc.sqrt(disc)
    let cube-root(v) = if v < 0 { -calc.root(-v, 3) } else { calc.root(v, 3) }
    (cube-root(-q / 2 + r) + cube-root(-q / 2 - r) - b / 3,)
  } else if p == 0 {
    (-b / 3,)
  } else {
    let m = 2 * calc.sqrt(-p / 3)
    let turn = calc.acos(calc.clamp(3 * q / (p * m), -1, 1)) / 3
    range(3).map(i => m * calc.cos(turn - i * 120deg) - b / 3)
  }
}

// The cross-cap of problem 21.7 with k₂ = 1, k₁ = k > 1, the surface of
// Рис. 87–89:
// r(θ, φ) = (cos θ cos φ, cos θ sin φ, 1 + sin θ)/D(φ),
// D(φ) = k cos²φ + sin²φ, −π/2 ⩽ θ ⩽ π/2. Its meridian φ is the circle on
// the segment from the origin to the point 2/D(φ) of the axis z; the
// surface meets itself along the axis between the pinch points z = 2/k
// and z = 2. On it F = (kx² + y²)(x² + y² + z²) − 2z(x² + y²) vanishes.
#let cap-scale(k, phi) = 1 + (k - 1) * calc.pow(calc.cos(phi), 2)

#let cap-point(k, theta, phi) = {
  let d = cap-scale(k, phi)
  let c = calc.cos(theta)
  (c * calc.cos(phi) / d, c * calc.sin(phi) / d, (1 + calc.sin(theta)) / d)
}

// The meridians φ and φ + π, one circle.
#let cap-meridian(k, phi, n: 360) = sample(
  theta => cap-point(k, theta, phi),
  -90deg,
  270deg,
  n: n,
)

// The section z = c: below the pinch point 2/k one closed curve, above it
// two lobes where D(φ) ⩽ 2/c, each from the axis round and back.
#let cap-section(k, c, n: 240) = {
  let around(phi) = {
    let r = calc.sqrt(calc.max(0, c * (2 / cap-scale(k, phi) - c)))
    (r * calc.cos(phi), r * calc.sin(phi), c)
  }
  if c <= 2 / k { (sample(around, 0deg, 360deg, n: 2 * n),) } else {
    let w = calc.acos(calc.sqrt((2 / c - 1) / (k - 1)))
    (90deg, 270deg).map(mid => sample(
      t => around(mid + (90deg - w) * calc.sin(t)),
      -90deg,
      90deg,
      n: n,
    ))
  }
}

// A view of the cross-cap: the orthographic view of common.typ of the
// surface stretched `stretch` times along z, turned by `roll` in the
// picture, `unit` mm to the unit, the origin at `origin`. `ray` is the
// direction to the viewer in the coordinates of the surface.
#let cap-view(azimuth, elevation, stretch, unit, origin, roll: 0deg) = {
  let view = orthographic(azimuth, elevation)
  let (c, s) = (calc.cos(roll), calc.sin(roll))
  (
    at: p => {
      let (u, v) = (view.project)((p.at(0), p.at(1), stretch * p.at(2)))
      vec-add(origin, (unit * (u * c - v * s), unit * (u * s + v * c)))
    },
    ray: view.toward.slice(0, 2) + (view.toward.at(2) / stretch,),
  )
}

// Whether the ray from the point p of the cross-cap along `ray` meets the
// surface again above the plane z = floor, past t = eps: F(p + t·ray)/t is
// a cubic in t.
#let cap-hidden(k, ray, p, floor: -1, eps: 0.01) = {
  let (x, y, z) = p
  let (u, v, w) = ray
  let (a0, a1, a2) = (
    k * x * x + y * y,
    2 * (k * x * u + y * v),
    k * u * u + v * v,
  )
  let (q0, q1, q2) = (x * x + y * y, 2 * (x * u + y * v), u * u + v * v)
  let (s0, s1, s2) = (q0 + z * z, q1 + 2 * z * w, q2 + w * w)
  cubic-roots(
    a2 * s2,
    a1 * s2 + a2 * s1 - 2 * w * q2,
    a0 * s2 + a1 * s1 + a2 * s0 - 2 * (z * q2 + w * q1),
    a0 * s1 + a1 * s0 - 2 * (z * q1 + w * q0),
  ).any(t => t > eps and t < 6 and z + t * w >= floor)
}

// Whether the outer side of the cross-cap at p, that of
// −n = −r_θ × r_φ / cos θ, faces along `ray`.
#let cap-faces(k, ray, p) = {
  let (x, y, z) = p
  let phi = calc.atan2(x, y)
  let d = cap-scale(k, phi)
  let theta = calc.atan2(calc.sqrt(x * x + y * y) * d, z * d - 1)
  let (u, v, w) = ray
  let a = u * calc.cos(phi) + v * calc.sin(phi)
  let b = v * calc.cos(phi) - u * calc.sin(phi)
  let m = (k - 1) * calc.sin(2 * phi) / d
  let (ct, st) = (calc.cos(theta), calc.sin(theta))
  ct * ct * a - m * (1 + st) * b + st * ct * w > 0
}

// The contour of the cross-cap seen along `ray`, as curves. On the
// meridian φ the normal is square to the ray at θ = π/2 − 2 arctan σ for
// the roots σ > 0 of c σ³ + (mb − 2a) σ² − cσ + mb, where a, b, c are the
// components of the ray along (cos φ, sin φ, 0), (−sin φ, cos φ, 0) and
// the axis z, m = (k − 1) sin 2φ / D(φ). The roots of neighbouring
// meridians are joined; where the number of roots changes, at a fold of
// the contour or at an end of the meridians, the meridians are taken
// closer up to the place of the change, found by halving, and the two
// roots that arise or vanish together at a fold are joined there.
#let cap-contour(k, ray, n: 720) = {
  let (u, v, w) = ray
  let roots(phi) = {
    let a = u * calc.cos(phi) + v * calc.sin(phi)
    let b = v * calc.cos(phi) - u * calc.sin(phi)
    let m = (k - 1) * calc.sin(2 * phi) / cap-scale(k, phi)
    cubic-roots(w, m * b - 2 * a, -w, m * b)
      .filter(s => s > -1e-9)
      .map(s => calc.pi / 2 - 2 * calc.atan(calc.max(s, 0)).rad())
      .sorted()
  }
  let phis = (0deg,)
  for i in range(1, n + 1) {
    let (lo, hi) = (360deg * (i - 1) / n, 360deg * i / n)
    let (a, b) = (lo, hi)
    let count = roots(lo).len()
    if roots(hi).len() != count {
      for _ in range(36) {
        let mid = (a + b) / 2
        if roots(mid).len() == count { a = mid } else { b = mid }
      }
      for j in range(9, 0, step: -1) {
        phis.push(a - (a - lo) * calc.pow(j / 10, 2))
      }
      for j in range(0, 10) { phis.push(b + (hi - b) * calc.pow(j / 10, 2)) }
    }
    phis.push(hi)
  }
  // The curves as arrays of points, those still growing as (θ of the last
  // point, index), and the ends joined: (index, 0) the first point of a
  // curve, (index, 1) its last.
  let (curves, open, links, start) = ((), (), (), ())
  for (i, phi) in phis.enumerate() {
    let (next, taken, born) = ((), (), ())
    for theta in roots(phi) {
      let near = none
      for (j, (last, _)) in open.enumerate() {
        let gap = calc.abs(last - theta)
        if (
          gap < 0.2
            and j not in taken
            and (near == none or gap < calc.abs(open.at(near).at(0) - theta))
        ) { near = j }
      }
      let index = if near == none {
        curves.push(())
        born.push(curves.len() - 1)
        curves.len() - 1
      } else {
        taken.push(near)
        open.at(near).at(1)
      }
      curves.at(index).push(cap-point(k, theta, phi))
      next.push((theta, index))
    }
    if i == 0 { start = next } else if born.len() == 2 {
      links.push(born.map(index => (index, 0)))
    }
    let died = open.enumerate().filter(((j, _)) => j not in taken)
    if died.len() == 2 { links.push(died.map(((_, c)) => (c.at(1), 1))) }
    open = next
  }
  // The curves open at φ = 2π go on with those that start at φ = 0.
  for (theta, index) in open {
    let other = start.find(((t, _)) => calc.abs(t - theta) < 1e-9)
    if other != none { links.push(((index, 1), (other.at(1), 0))) }
  }
  let partner(end) = {
    for (x, y) in links {
      if x == end { return y }
      if y == end { return x }
    }
    none
  }
  // Each chain of joined curves from one of its free ends, or round.
  let (chains, used) = ((), ())
  for index in range(curves.len()) {
    if index in used { continue }
    let end = (index, 0)
    for _ in range(curves.len()) {
      let other = partner(end)
      if other == none or other.at(0) == index { break }
      end = (other.at(0), 1 - other.at(1))
    }
    let points = ()
    while end != none and end.at(0) not in used {
      let (c, side) = end
      used.push(c)
      points += if side == 0 { curves.at(c) } else { curves.at(c).rev() }
      let other = partner((c, 1 - side))
      end = other
    }
    chains.push(points)
  }
  chains
}

// The runs of the curve `points` above the plane z = floor, each cut where
// it crosses the plane.
#let above-floor(points, floor) = {
  let runs = ((),)
  let before = none
  for p in points {
    let inside = p.at(2) >= floor
    if before != none and (before.at(2) >= floor) != inside {
      let t = (floor - before.at(2)) / (p.at(2) - before.at(2))
      runs
        .last()
        .push(vec-add(before, vec-scale(t, vec-add(
          p,
          vec-scale(-1, before),
        ))))
      if not inside { runs.push(()) }
    }
    if inside { runs.last().push(p) }
    before = p
  }
  runs.filter(run => run.len() > 1)
}

// A picture of the part z ⩾ floor of the cross-cap in `view`: its
// sections z = c for c in `levels` and the meridians φ in `meridians`,
// seen parts solid, hidden ones dashed or, without `dashes`, left out;
// with `facing`, also the parts on whose outer side the viewer does not
// look are left out. Besides, the section z = floor if the floor cuts the
// surface, the double line above it, and the outline: the contour with no
// part of the surface in front of it nor, if `outer`, behind it.
#let cap-picture(
  k,
  view,
  floor: -1,
  levels: (),
  meridians: (),
  dashes: long-dashes,
  facing: false,
  outer: true,
) = {
  let ray = view.ray
  let seen(p) = (
    not cap-hidden(k, ray, p, floor: floor)
      and (not facing or cap-faces(k, ray, p))
  )
  let curves = meridians.map(phi => cap-meridian(k, phi))
  for c in levels { curves += cap-section(k, c) }
  for curve in curves {
    for run in above-floor(curve, floor) {
      solid-dashed(view.at, seen, run, dashes: dashes)
    }
  }
  if floor > 0 {
    for curve in cap-section(k, floor) {
      solid-dashed(
        view.at,
        p => not cap-hidden(k, ray, p, floor: floor),
        curve,
        dashes: dashes,
      )
    }
  }
  cetz.draw.line(
    (view.at)((0, 0, calc.max(floor, 2 / k))),
    (view.at)((0, 0, 2)),
  )
  let back = ray.map(c => -c)
  let rim(p) = (
    not cap-hidden(k, ray, p, floor: floor, eps: 0.03)
      and not (outer and cap-hidden(k, back, p, floor: floor, eps: 0.03))
  )
  for curve in cap-contour(k, ray) {
    for run in above-floor(curve, floor) {
      solid-dashed(view.at, rim, run, dashes: none)
    }
  }
}

// Рис. 87. Left: a sphere of radius 13,6 mm seen orthographically and a
// small square ABCD on it, its corners those of the printed drawing lifted
// to the front of the sphere, its sides arcs of great circles; beyond the
// square, the great circles of its diagonals, front solid, back dashed.
// Middle: the sphere with the square hole drawn out, A and C pulled up, B
// and D brought together; a sketch that no data define, its curves through
// the points of the printed drawing (mm). Right: the cross-cap with
// k = 1,393, stretched 1,145 times along z, seen from the azimuth 113,15°
// and the elevation 21,04°, 14,02 mm to the unit: the sections z = 1,88,
// 1,715, 1,455 (two lobes each, the last just above the lower pinch point
// 2/k = 1,436), 1,0875, 0,6 and 0,134, the meridians φ = 0, π/2 (full
// circles), the double line and the outline; the edge of the hole has
// become the double line, A = C at the upper pinch point and B = D at the
// lower.
#let projective-plane-gluing() = lettered-drawing({
  import cetz.draw: *
  // The letters of the square, smaller than the lettering of the other
  // figures, as printed: the square is small.
  let letter = text.with(size: 6.5pt)
  // The points of the page, in mm from its top left corner.
  let page((x, y)) = (x, -y)
  // Left.
  let (centre, radius) = ((33.2, 141.8), 13.6)
  let lift((x, y)) = {
    let (u, v) = (x - centre.at(0), centre.at(1) - y)
    (u, v, calc.sqrt(radius * radius - u * u - v * v))
  }
  let shown(p) = page(vec-add(centre, (p.at(0), -p.at(1))))
  let (a, b, c, d) = (
    (29.65, 131.22),
    (34.1, 130.55),
    (35.95, 133.5),
    (31.66, 133.95),
  ).map(lift)
  // The great circle from p through q: its points by the angle from p and
  // the angle of q.
  let great(p, q) = {
    let e1 = vec-unit(p)
    let e2 = vec-unit(vec-cross(vec-cross(p, q), p))
    (
      at: t => vec-scale(radius, vec-add(
        vec-scale(calc.cos(t), e1),
        vec-scale(calc.sin(t), e2),
      )),
      to: calc.atan2(vec-dot(q, e1), vec-dot(q, e2)),
    )
  }
  circle(page(centre), radius: radius)
  for (p, q) in ((a, b), (b, c), (c, d), (d, a)) {
    let side = great(p, q)
    line(..sample(side.at, 0deg, side.to, n: 20).map(shown))
  }
  for (p, q) in ((a, c), (b, d)) {
    let diagonal = great(p, q)
    solid-dashed(
      shown,
      point => point.at(2) >= 0,
      sample(diagonal.at, diagonal.to, 360deg, n: 300),
    )
  }
  // The corners named in the widest gaps between the lines that leave
  // them; above A and B the outline is too near. A stands further out, clear
  // of D on its left.
  for (p, name, side, gap) in (
    (a, $A$, "north-east", 2),
    (b, $B$, "west", 1),
    (c, $C$, "north", 1),
    (d, $D$, "east", 1),
  ) {
    content(shown(p), letter(name), anchor: side, padding: gap)
  }
  // Middle.
  let traced(..points) = spline-through(points.pos().map(page))
  let (a, b, c, d) = (
    (57.44, 128.5),
    (62.9, 131.9),
    (68.65, 128.75),
    (
      62.75,
      134.35,
    ),
  )
  line(..traced(
    a,
    (56.40, 130),
    (55.85, 131),
    (55.34, 132),
    (54.83, 133),
    (54.11, 134),
    (53.60, 135),
    (53.18, 136),
    (52.75, 137),
    (52.42, 138),
    (52.08, 139),
    (51.74, 140),
    (51.53, 141),
    (51.40, 142),
    (51.31, 143),
    (51.31, 144),
    (51.40, 145),
    (51.57, 146),
    (51.82, 147),
    (52.16, 148),
    (52.58, 149),
    (53.09, 150),
    (53.73, 151),
    (54.49, 152),
    (55.30, 153),
    (56.36, 154),
    (57.80, 155),
    (60, 156.19),
    (62, 156.82),
    (64, 157.08),
    (66, 156.99),
    (68, 156.74),
    (70, 156.10),
    (72, 155.00),
    (73.60, 154),
    (74.75, 153),
    (75.51, 152),
    (76.06, 151),
    (76.95, 150),
    (77.42, 149),
    (77.84, 148),
    (78.05, 147),
    (78.26, 146),
    (78.35, 145),
    (78.43, 144),
    (78.43, 143),
    (78.31, 142),
    (78.09, 141),
    (77.84, 140),
    (77.58, 139),
    (77.16, 138),
    (76.82, 137),
    (76.23, 136),
    (75.64, 135),
    (74.92, 134),
    (73.98, 133),
    (73.05, 132),
    (71.86, 131),
    (70.51, 130),
    c,
  ))
  // The arc AC of the edge, in front at its ends, behind the hole between.
  line(..traced(
    a,
    (56.55, 130),
    (55.75, 131.5),
    (55.2, 132.6),
    (
      54.85,
      133.4,
    ),
  ))
  line(
    ..traced(
      (54.85, 133.4),
      (54.62, 134),
      (54.19, 135),
      (53.86, 136),
      (53.35, 138),
      (52.92, 140),
      (52.75, 142),
      (52.84, 144),
      (53.18, 146),
      (53.77, 148),
      (54.92, 150),
      (56.99, 152),
      (59.92, 154),
      (62.03, 155),
      (64, 155.51),
      (66, 155.89),
      (68, 155.89),
      (70, 155.68),
      (71.2, 155.45),
    ),
    stroke: long-dashes,
  )
  line(..traced(
    c,
    (69.66, 130),
    (70.55, 131),
    (71.36, 132),
    (72.63, 134),
    (73.81, 136),
    (74.75, 138),
    (75.51, 140),
    (76.10, 142),
    (76.44, 144),
    (76.61, 146),
    (76.61, 147),
    (76.44, 149),
    (76.19, 150),
    (75.9, 151.3),
  ))
  // The arcs AB, AD, CB, CD of the edge; from B and D the arc BD of the
  // sphere, the one from B behind the hole below.
  line(..traced(
    a,
    (58, 128.81),
    (59, 129.07),
    (60, 129.62),
    (61, 130.25),
    (62, 131.14),
    b,
    (63.26, 133),
    (63.6, 134.2),
    (64.5, 135.7),
  ))
  line(
    ..traced(
      (64.5, 135.7),
      (64.87, 137),
      (65.55, 139),
      (66.14, 141),
      (66.74, 143),
      (67.25, 145),
      (67.71, 147),
      (67.97, 149),
      (68.18, 151),
      (68.18, 152),
      (68.01, 154),
      (67.75, 155),
      (67, 155.9),
    ),
    stroke: long-dashes,
  )
  line(..traced(a, (59, 130.08), (60, 131.14), (61, 132.25), (62, 133.56), d))
  line(..traced(
    b,
    (64, 131.36),
    (65, 130.68),
    (66, 130.04),
    (67.2, 129.6),
    (
      68,
      129.19,
    ),
    c,
  ))
  line(..traced(
    c,
    (67, 130.1),
    (66, 130.97),
    (65, 131.99),
    (64, 133.09),
    (
      63.43,
      133.9,
    ),
    d,
  ))
  line(..traced(
    d,
    (62.63, 135),
    (62.54, 137),
    (62.54, 141),
    (62.54, 145),
    (62.67, 148),
    (62.80, 150),
    (63.05, 152),
    (63.43, 154),
    (63.73, 155),
    (64.3, 157.0),
  ))
  for (p, name, side) in (
    (a, $A$, "south"),
    (b, $B$, "south"),
    (c, $C$, "south"),
    (d, $D$, "east"),
  ) {
    content(page(p), letter(name), anchor: side)
  }
  // Right.
  cap-picture(
    1.3931,
    cap-view(113.15deg, 21.04deg, 1.1454, 14.02, page((96.87, 158.79))),
    levels: (1.88, 1.715, 1.455, 1.0875, 0.6, 0.1336),
    meridians: (0deg, 90deg),
  )
  content(page((95.91, 127.26)), letter($A$))
  content(page((98.42, 127.23)), letter($C$))
  // B and D at the lower pinch point, among the sections: in cut-outs.
  content(page((94.35, 138.73)), cutout(letter($B$)))
  content(page((96.75, 139.66)), cutout(letter($D$)))
})

// Рис. 88. The cross-cap with k = 1,419 cut by the plane z = 0,7286 below
// its lower pinch point, stretched 1,195 times along z, seen from the
// azimuth 115,85° and the elevation 22,16°, 18,22 mm to the unit: the
// sections z = 1,86, 1,70, 1,455 (two lobes each, the last just above the
// lower pinch point 2/k = 1,41) and 1,0607, the meridians φ = 0, π/2 (full
// circles), the double line, the edge of the cut and the outline; hidden
// lines dashed.
#let cross-cap() = drawing({
  import cetz.draw: *
  cap-picture(
    1.4188,
    cap-view(115.85deg, 22.16deg, 1.1946, 18.22, (0, 0)),
    floor: 0.7286,
    levels: (1.86, 1.70, 1.455, 1.0607),
    meridians: (0deg, 90deg),
  )
})

// Рис. 89. The neighbourhood z ⩾ 1,084 of the upper pinch point of the
// cross-cap with k = 4,4, seen from below: the azimuth 136,1°, the
// elevation −30,3°, the picture turned by −27,1°, 27,14 mm to the unit.
// Its sections z = 2 − 0,916 f for f = 0,066, 0,238, 0,406, 0,598, 0,798
// are drawn where they are seen on the outer side of the surface, the edge
// of the cut where it is seen; the double line from the pinch point, the
// outline. No hidden lines.
#let pinch-point() = drawing({
  import cetz.draw: *
  let (k, floor) = (4.4, 1.0841)
  let view = cap-view(136.06deg, -30.26deg, 1, 27.14, (0, 0), roll: -27.07deg)
  cap-picture(
    k,
    view,
    floor: floor,
    levels: (0.066, 0.238, 0.406, 0.598, 0.798).map(f => 2 - (2 - floor) * f),
    dashes: none,
    facing: true,
    outer: false,
  )
  spot((view.at)((0, 0, 2)), radius: 0.45mm)
})

// Рис. 94. Left: the circle of radius R = 18,7 mm along which the figure
// eight (A sin v, B sin 2v), A = 9,15 mm, B = 1,6 mm (the section of the
// immersion of problem 21.4 б)) is carried, its plane through the centre;
// at the left end of the circle the section with its lobes α outside and β
// inside, at the right end the same section carried half round the circle
// and turned half round its crossing, so that α and β change places. From
// each section the outline of the tube, the circles of radius R ± A, runs
// on a little solid, then dashed. Right: a sketch of the immersion that no
// data define; its curves pass through the points of the printed drawing
// (mm), the hidden halves of the section dashed.
#let klein-bottle-immersion() = {
  set text(size: 10pt)
  drawing({
    import cetz.draw: *
    let (radius, a, b) = (18.7, 9.15, 1.6)
    let dashes = (dash: (array: (1.1mm, 0.8mm)))
    circle((0, 0), radius: radius)
    // The section at the angle `at` of the circle: the figure eight about the
    // point there and the outline arcs of the tube that leave it (outer,
    // inner: the turn to the end of the solid and of the dashed part,
    // clockwise).
    let section(at, outer, inner) = {
      let centre = (radius * calc.cos(at), radius * calc.sin(at))
      let point(v) = vec-add(centre, (
        a * calc.sin(v) * calc.cos(at) - b * calc.sin(2 * v) * calc.sin(at),
        a * calc.sin(v) * calc.sin(at) + b * calc.sin(2 * v) * calc.cos(at),
      ))
      line(..sample(point, 0deg, 360deg, n: 160), close: true)
      for (r, (solid, dashed)) in ((radius + a, outer), (radius - a, inner)) {
        let arc-point(t) = (r * calc.cos(at - t), r * calc.sin(at - t))
        line(..sample(arc-point, 0deg, solid, n: 30))
        line(..sample(arc-point, solid, dashed, n: 30), stroke: dashes)
      }
    }
    section(180deg, (13deg, 29deg), (28deg, 54deg))
    section(0deg, (13deg, 29deg), (28deg, 54deg))
    // The labels below the lobes at the left end and above them at the right
    // end, where the names have changed places, as printed.
    content((-25.52, -4.32), $alpha$)
    content((-12.30, -4.32), $beta$)
    content((11.78, 4.11), $alpha$)
    content((25.57, 4.11), $beta$)
    // The sketch, its points from the crossing of its section.
    let sketch(points, close: false) = spline-through(
      points.map(p => vec-add((46.95, -0.9), p)),
      close: close,
    )
    line(
      ..sketch(
        (
          (13.00, 18.60),
          (6.10, 17.50),
          (1.30, 15.50),
          (-3.80, 11.50),
          (-7.00, 7.50),
          (-8.90, 3.50),
          (-9.50, -0.50),
          (-9.00, -4.50),
          (-7.00, -8.50),
          (-3.30, -12.50),
          (3.60, -16.50),
          (11.10, -17.85),
          (19.10, -16.50),
          (26.80, -12.50),
          (30.90, -8.50),
          (33.00, -4.50),
          (34.35, -0.50),
          (34.70, 3.50),
          (33.90, 7.50),
          (31.20, 11.50),
          (26.40, 14.70),
          (22.50, 16.50),
          (19.95, 17.50),
        ),
        close: true,
      ),
      close: true,
    )
    line(..sketch((
      (26.00, 14.60),
      (27.66, 12.50),
      (29.95, 8.50),
      (30.79, 4.50),
      (30.54, 0.50),
      (29.14, -3.50),
      (25.92, -7.50),
      (19.31, -11.50),
      (13.60, -12.35),
      (8.51, -11.50),
      (4.91, -9.50),
      (2.91, -7.50),
      (1.52, -5.50),
      (0.63, -3.50),
      (0.12, -1.50),
      (0.00, 0.00),
      (0.37, 2.50),
      (2.11, 6.50),
      (5.67, 10.50),
      (9.48, 12.50),
      (14.10, 13.31),
      (18.10, 12.72),
      (22.10, 10.81),
      (24.90, 7.20),
      (25.88, 4.50),
      (25.33, 0.50),
      (24.48, -1.50),
      (21.10, -4.48),
      (17.10, -5.20),
      (13.10, -3.55),
      (11.73, -1.50),
      (11.25, 1.50),
    )))
    line(..sketch((
      (11.25, 1.50),
      (11.64, 3.50),
      (12.66, 5.50),
      (14.91, 7.50),
      (18.10, 8.61),
      (22.10, 8.48),
      (24.90, 7.20),
    )))
    line(
      ..sketch((
        (12.10, 13.60),
        (16.10, 14.03),
        (20.10, 13.10),
        (24.61, 10.50),
        (27.41, 6.50),
        (28.00, 2.50),
        (27.02, -1.50),
        (24.10, -6.35),
        (20.10, -9.53),
        (16.10, -11.18),
        (13.10, -12.15),
      )),
      stroke: dashes,
    )
    // The section, its two lobes meeting at the crossing: the upper halves
    // seen, the lower halves hidden.
    line(..sketch((
      (-9.40, -0.10),
      (-8.57, 1.50),
      (-6.75, 2.50),
      (-4.40, 2.95),
      (-2.17, 2.50),
      (-0.65, 1.50),
      (-0.15, 0.80),
      (0.00, 0.00),
    )))
    line(..sketch((
      (0.00, 0.00),
      (0.15, 0.80),
      (0.41, 1.50),
      (1.52, 2.50),
      (2.10, 2.97),
      (4.10, 4.16),
      (6.10, 4.71),
      (8.10, 4.46),
      (10.10, 3.36),
      (11.25, 1.70),
    )))
    line(
      ..sketch((
        (-9.40, -0.50),
        (-8.90, -2.40),
        (-6.90, -3.93),
        (-5.40, -3.95),
        (-2.90, -2.87),
        (-1.90, -2.15),
        (0.00, -0.20),
      )),
      stroke: dashes,
    )
    line(
      ..sketch((
        (0.00, -0.20),
        (1.10, -1.22),
        (2.10, -1.98),
        (4.10, -2.75),
        (5.60, -3.00),
        (7.10, -2.87),
        (9.10, -2.15),
        (11.20, 0.80),
      )),
      stroke: dashes,
    )
  })
}

// Рис. 95. Left: the Möbius band r(t, φ) of problem 21.5 seen along the
// axis z: R = 15,8 mm the radius of its axial circle t = 0, |t| ⩽ h =
// 6,1 mm. The segment of the point φ (counted from the top) makes the
// angle φ/2 with the axis z and is seen as the radial segment between
// R ∓ h sin(φ/2); its ends draw the edges. The axial circle is broken where
// the edges cross over it, |φ| < 14,7°; the segments are drawn as double
// arrows every 34,6° from the bottom. Right: a paper band folded flat into
// a triangle: three strips of width 2w = 6,86 mm along the sides of the
// equilateral triangle of side 28,4 mm (its axial line), each folded onto
// the next along the line through the corner parallel to the opposite
// side; the top strip lies over both others, the right one over the left.
// Hidden lines dashed. The leaders of the label meet the axial lines.
#let mobius-strip() = lettered-drawing({
  import cetz.draw: *
  let (radius, h) = (15.8, 6.1)
  let around(r, from, to) = sample(
    phi => {
      let rho = r(phi)
      (rho * calc.sin(phi), rho * calc.cos(phi))
    },
    from,
    to,
    n: 180,
  )
  let edge(sign) = phi => radius + sign * h * calc.sin(phi / 2)
  line(..around(edge(1), 0deg, 360deg))
  line(..around(edge(-1), 0deg, 360deg))
  line(..around(phi => radius, 14.7deg, 345.3deg))
  let tips = (start: "stealth", end: "stealth", length: 1.5mm, width: 0.9mm)
  for k in range(-4, 5) {
    let phi = 180deg + k * 34.6deg
    let (inner, outer) = (edge(-1)(phi), edge(1)(phi))
    let u = (calc.sin(phi), calc.cos(phi))
    line(vec-scale(inner, u), vec-scale(outer, u), mark: tips)
  }
  // The folded triangle: its corners in turn, top left, top right, bottom,
  // the strips from each to the next, the top one uppermost.
  let (side, w) = (28.4, 3.43)
  let top = (40.64, 7.57)
  let corners = (
    vec-add(top, (-side / 2, 0)),
    vec-add(top, (side / 2, 0)),
    vec-add(top, (0, -side * calc.sqrt(3) / 2)),
  )
  let meet((p, u), (q, v)) = {
    // The point p + su on the line through q along v.
    let det = u.at(0) * v.at(1) - u.at(1) * v.at(0)
    let s = ((q.at(0) - p.at(0)) * v.at(1) - (q.at(1) - p.at(1)) * v.at(0))
    vec-add(p, vec-scale(s / det, u))
  }
  let direction(i) = vec-unit(vec-add(
    corners.at(calc.rem(i + 1, 3)),
    vec-scale(-1, corners.at(i)),
  ))
  // The fold at a corner bisects the turn of the band there.
  let fold(i) = (corners.at(i), vec-add(direction(i - 1), direction(i)))
  let strips = range(3).map(i => {
    let u = direction(i)
    let n = (u.at(1), -u.at(0))
    // The edges and the axial line, each from fold to fold.
    let lines = (w, 0, -w).map(d => {
      let p = vec-add(corners.at(i), vec-scale(d, n))
      (
        meet((p, u), fold(i)),
        meet((p, u), fold(calc.rem(i + 1, 3))),
      )
    })
    (
      lines: lines,
      outline: (
        lines.at(0).at(0),
        lines.at(0).at(1),
        lines.at(2).at(1),
        lines.at(2).at(0),
      ),
    )
  })
  for (i, strip) in strips.enumerate() {
    let seen(p) = range(i).all(j => {
      not inside-convex(
        p,
        strips.at(j).outline,
      )
    })
    for (p, q) in strip.lines {
      seen-hidden(
        x => x,
        seen,
        sample(
          t => vec-add(p, vec-scale(t, vec-add(
            q,
            vec-scale(-1, p),
          ))),
          0,
          1,
          n: 400,
        ),
      )
    }
    line(strip.lines.at(0).at(0), strip.lines.at(2).at(0))
  }
  // The label, its leaders from the axial circle and from the axial line of
  // the left strip.
  let corner = (20.85, -22.15)
  let on-circle = 137.2deg
  line(
    (radius * calc.sin(on-circle), radius * calc.cos(on-circle)),
    corner,
    vec-add(corners.at(2), vec-scale(0.26, vec-add(
      corners.at(0),
      vec-scale(-1, corners.at(2)),
    ))),
    stroke: (thickness: 0.6pt),
  )
  content(
    vec-add(corner, (1.7, -0.36)),
    text(size: 8.5pt)[Осевая окружность],
    anchor: "north",
    padding: 0,
  )
})

// Boy's surface of § 21 (problem 21.2), Рис. 90–93: computer pictures of
// its level curves and of its mesh. The horizontal sections of Рис. 92 are
// those of the surface of Apéry's parametrisation printed in 21.2: their
// sequence, with the triple point below the saddle points and the whole
// circle of the equator in the section through the saddles, is that of
// this surface. The whole surface of Рис. 90, 91 and 93 is Apéry's
// polynomial immersion of the projective plane (reflected, as the pictures
// show it): its outline is that of the printed pictures, while the surface
// of 21.2, seen along its axis, is a three-pointed star. Its level curves
// are drawn without the parts that the surface hides.
// Apéry's parametrisation of 21.2: the point r(θ, φ), θ the latitude on
// the sphere (the pole θ = π/2 goes to the origin), b its parameter.
#let boy-ellipses(theta, phi, b) = {
  let (r1, r2) = (calc.sqrt(2) / 3, 2 / 3)
  let d = 1 - b * calc.sin(3 * phi) * calc.sin(2 * theta)
  let (c, s) = (calc.cos(theta), calc.sin(theta))
  let (a, bb) = (c * c / d, s * c / d)
  (
    a * r1 * calc.cos(2 * phi) + bb * r2 * calc.cos(phi),
    a * r1 * calc.sin(2 * phi) - bb * r2 * calc.sin(phi),
    a,
  )
}

// Apéry's polynomial immersion of the projective plane: the point of the
// surface of the point (x, y, z) of the unit sphere, the same for (−x, −y,
// −z). The surface turns into itself by a third of a turn about the third
// axis, which the sphere's (1, 1, 1) direction goes to.
#let boy-polynomial((x, y, z)) = {
  let (xx, yy, zz) = (x * x, y * y, z * z)
  let w = x + y + z
  (
    (
      (2 * xx - yy - zz) * (xx + yy + zz)
        + 2 * y * z * (yy - zz)
        + z * x * (xx - zz)
        + x * y * (yy - xx)
    )
      / 2,
    calc.sqrt(3)
      / 2
      * ((yy - zz) * (xx + yy + zz) + z * x * (zz - xx) + x * y * (yy - xx)),
    w * (w * w * w + 4 * (y - x) * (z - y) * (x - z)) / 8,
  )
}

// A chart of the projective plane: the hemisphere about the unit vector
// `pole`, the points u = sin t · pole + cos t (cos f · e1 + sin f · e2) at
// the nodes t = π/2 · i/nt (i = 0 on the equator, whose opposite points are
// one point of the plane), f = 2π · j/nf (column nf repeats column 0).
// `surface(u, t, f)` gives the point of the surface. The nodes are stored
// row by row.
#let chart(surface, pole, e1, e2, nt, nf) = {
  let (us, ps) = ((), ())
  for i in range(nt + 1) {
    let t = calc.pi / 2 * i / nt
    let (st, ct) = (calc.sin(t), calc.cos(t))
    for j in range(nf + 1) {
      let f = 2 * calc.pi * j / nf
      let (cf, sf) = (ct * calc.cos(f), ct * calc.sin(f))
      let u = (
        st * pole.at(0) + cf * e1.at(0) + sf * e2.at(0),
        st * pole.at(1) + cf * e1.at(1) + sf * e2.at(1),
        st * pole.at(2) + cf * e1.at(2) + sf * e2.at(2),
      )
      us.push(u)
      ps.push(surface(u, t, f))
    }
  }
  (nt: nt, nf: nf, us: us, ps: ps)
}

// The level curves `values` = c of a function given at the nodes of a
// chart, for the increasing `levels` c: for each level its polylines, each
// point a crossing (k1, k2, s) of the side of a cell from node k1 to node
// k2 at the fraction s. A curve that reaches the
// equator ends there; its continuation from the opposite point is another
// polyline.
#let level-curves(values, nt, nf, levels) = {
  let w = nf + 1
  let h-edges = (nt + 1) * nf
  let count = levels.len()
  // The cells that each level crosses: those with a corner below it and
  // one at it or above, found by halving the list of levels.
  let cells = range(count).map(_ => ())
  for i in range(nt) {
    for j in range(nf) {
      let k = i * w + j
      let (a, b, c, d) = (
        values.at(k),
        values.at(k + 1),
        values.at(k + w + 1),
        values.at(k + w),
      )
      let (bottom, top) = (calc.min(a, b, c, d), calc.max(a, b, c, d))
      let (low, high) = (0, count)
      while low < high {
        let middle = calc.quo(low + high, 2)
        if levels.at(middle) > bottom { high = middle } else {
          low = middle + 1
        }
      }
      for n in range(low, count) {
        if levels.at(n) > top { break }
        cells.at(n).push((i, j))
      }
    }
  }
  // The nodes of the side e of the cell (i, j), counterclockwise from the
  // side towards the equator; the number of that side; the cell across it
  // and the number of the same side in that cell.
  let side-nodes(i, j, e) = {
    let k = i * w + j
    ((k, k + 1), (k + 1, k + w + 1), (k + w + 1, k + w), (k + w, k)).at(e)
  }
  let side-id(i, j, e) = (
    i * nf + j,
    h-edges + i * nf + calc.rem(j + 1, nf),
    (i + 1) * nf + j,
    h-edges + i * nf + j,
  ).at(e)
  let across(i, j, e) = (
    if i > 0 { (i - 1, j, 2) },
    (i, calc.rem(j + 1, nf), 3),
    if i + 1 < nt { (i + 1, j, 0) },
    (i, calc.rem(j + nf - 1, nf), 1),
  ).at(e)
  let result = ()
  for (n, level) in levels.enumerate() {
    let up(k) = values.at(k) >= level
    let crossed(i, j, e) = {
      let (k1, k2) = side-nodes(i, j, e)
      up(k1) != up(k2)
    }
    // The side by which the curve leaves the cell (i, j) entered by side
    // e; where it crosses all four sides, the sides cut off the corners
    // on the other side of the level than the middle of the cell.
    let exit(i, j, e) = {
      let others = range(1, 4).map(d => calc.rem(e + d, 4))
      let sides = others.filter(o => crossed(i, j, o))
      if sides.len() == 1 { return sides.first() }
      let k = i * w + j
      let middle = (
        values.at(k)
          + values.at(k + 1)
          + values.at(k + w)
          + values.at(k + w + 1)
      )
      let joined = (middle / 4 >= level) == up(k)
      // Corners: (i, j) between sides 3, 0; then 1, 2 opposite.
      if joined { (1, 0, 3, 2).at(e) } else { (3, 2, 1, 0).at(e) }
    }
    // The crossings met from side e of cell (i, j) on, until the curve
    // leaves the chart or comes back to side `stop`.
    let walk(i, j, e, stop) = {
      let points = ((..side-nodes(i, j, e), side-id(i, j, e)),)
      let closed = false
      while true {
        let out = exit(i, j, e)
        let id = side-id(i, j, out)
        points.push((..side-nodes(i, j, out), id))
        if id == stop {
          closed = true
          break
        }
        let next = across(i, j, out)
        if next == none { break }
        (i, j, e) = next
      }
      (points, closed)
    }
    let seen = (:)
    let curves = ()
    for (i, j) in cells.at(n) {
      for e in range(4) {
        if not crossed(i, j, e) { continue }
        let id = side-id(i, j, e)
        if str(id) in seen { continue }
        let (points, closed) = walk(i, j, e, id)
        if not closed {
          let back = across(i, j, e)
          if back != none {
            let (before, _) = walk(..back, -1)
            points = before.slice(1).rev() + points
          }
        }
        for p in points { seen.insert(str(p.at(2)), true) }
        curves.push(points.map(((k1, k2, _)) => {
          let (v1, v2) = (values.at(k1), values.at(k2))
          (k1, k2, (level - v1) / (v2 - v1))
        }))
      }
    }
    result.push(curves)
  }
  result
}

// The picture of a surface sampled on a chart, seen along its third axis:
// from above (`from: 1`) or below (`from: -1`), the picture turned by
// `turn`; `unit` millimetres to the unit of length. Drawn are its level
// curves and its outline, the curves where it turns away from the eye,
// without the parts that the surface hides. The levels crowd towards the
// lowest point, as in the book: they are those of the square root of the
// height above it, at the middles of `levels` equal steps. The part above
// `cap` is taken away, its edge drawn.
#let level-picture(
  sampled,
  from: 1,
  turn: 0deg,
  unit: 20,
  levels: 22,
  cap: none,
) = {
  let (nt, nf, us, ps) = sampled
  let w = nf + 1
  // Seen from below, the plane of the picture is seen from its other side.
  let (cos, sin) = (calc.cos(turn), calc.sin(turn))
  let xs = ps.map(p => unit * (cos * from * p.at(0) - sin * p.at(1)))
  let ys = ps.map(p => unit * (sin * from * p.at(0) + cos * p.at(1)))
  let heights = ps.map(p => p.at(2))
  let depths = heights.map(z => from * z)
  let kept = heights.map(z => cap == none or z <= cap)
  // The cells over each square bin of the picture, by the box of their
  // corners.
  let bin = 0.4
  let (x0, y0) = (calc.min(..xs), calc.min(..ys))
  let nx = calc.floor((calc.max(..xs) - x0) / bin) + 1
  let ny = calc.floor((calc.max(..ys) - y0) / bin) + 1
  let cells = ((),) * (nx * ny)
  for i in range(nt) {
    for j in range(nf) {
      let k = i * w + j
      let (k1, k2, k3) = (k + 1, k + w, k + w + 1)
      if not (kept.at(k) and kept.at(k1) and kept.at(k2) and kept.at(k3)) {
        continue
      }
      let (a, b, c, d) = (xs.at(k), xs.at(k1), xs.at(k2), xs.at(k3))
      let bx0 = calc.floor((calc.min(a, b, c, d) - x0) / bin)
      let bx1 = calc.floor((calc.max(a, b, c, d) - x0) / bin)
      let (a, b, c, d) = (ys.at(k), ys.at(k1), ys.at(k2), ys.at(k3))
      let by0 = calc.floor((calc.min(a, b, c, d) - y0) / bin)
      let by1 = calc.floor((calc.max(a, b, c, d) - y0) / bin)
      for bx in range(bx0, bx1 + 1) {
        for by in range(by0, by1 + 1) { cells.at(by * nx + bx).push(k) }
      }
    }
  }
  // Whether the point at the fraction r from node k1 to node k2 is hidden:
  // a cell over it, its two triangles flat, is nearer the eye there. The
  // cells near the point on the sphere are its own sheet and do not count,
  // so that a line keeps to the edge where the surface folds away.
  let own = calc.cos(2.5 * calc.pi / 2 / nt)
  let hidden(k1, k2, r) = {
    let x = xs.at(k1) + r * (xs.at(k2) - xs.at(k1))
    let y = ys.at(k1) + r * (ys.at(k2) - ys.at(k1))
    let depth = depths.at(k1) + r * (depths.at(k2) - depths.at(k1)) + 0.002
    let u = us.at(k1)
    let b = calc.floor((y - y0) / bin) * nx + calc.floor((x - x0) / bin)
    for k in cells.at(b) {
      let v = us.at(k)
      let cosine = u.at(0) * v.at(0) + u.at(1) * v.at(1) + u.at(2) * v.at(2)
      if calc.abs(cosine) > own { continue }
      let (ax, ay, ad) = (xs.at(k), ys.at(k), depths.at(k))
      for (q1, q2) in ((k + 1, k + w + 1), (k + w + 1, k + w)) {
        let (bx, by) = (xs.at(q1) - ax, ys.at(q1) - ay)
        let (cx, cy) = (xs.at(q2) - ax, ys.at(q2) - ay)
        let det = bx * cy - by * cx
        if det == 0 { continue }
        let (px, py) = (x - ax, y - ay)
        let beta = (px * cy - py * cx) / det
        let gamma = (bx * py - by * px) / det
        if beta >= 0 and gamma >= 0 and beta + gamma <= 1 {
          let near = (
            ad + beta * (depths.at(q1) - ad) + gamma * (depths.at(q2) - ad)
          )
          if near > depth { return true }
        }
      }
    }
    false
  }
  // The seen runs of the polylines.
  let runs(curves) = {
    let result = ()
    for curve in curves {
      let run = ()
      for (k1, k2, r) in curve {
        let z = heights.at(k1) + r * (heights.at(k2) - heights.at(k1))
        if (cap == none or z <= cap + 1e-9) and not hidden(k1, k2, r) {
          run.push((
            xs.at(k1) + r * (xs.at(k2) - xs.at(k1)),
            ys.at(k1) + r * (ys.at(k2) - ys.at(k1)),
          ))
        } else {
          if run.len() > 1 { result.push(run) }
          run = ()
        }
      }
      if run.len() > 1 { result.push(run) }
    }
    result
  }
  // The outline: where the Jacobian of the map to the page changes sign.
  let jacobian = ()
  for i in range(nt + 1) {
    let (i0, i1, row) = (calc.max(i - 1, 0), calc.min(i + 1, nt), i)
    if i == nt { (i0, i1, row) = (nt - 2, nt, nt - 1) }
    for j in range(nf + 1) {
      let (j0, j1) = (calc.rem(j + nf - 1, nf), calc.rem(j + 1, nf))
      let (a, b) = (i0 * w + j, i1 * w + j)
      let (l, r) = (row * w + j0, row * w + j1)
      jacobian.push(
        (xs.at(b) - xs.at(a)) * (ys.at(r) - ys.at(l))
          - (xs.at(r) - xs.at(l)) * (ys.at(b) - ys.at(a)),
      )
    }
  }
  let (low, high) = (calc.min(..heights), calc.max(..heights))
  let steps = range(levels).map(n => (n + 1 / 2) / levels)
  let lines = level-curves(
    heights,
    nt,
    nf,
    steps.map(t => low + (high - low) * t * t),
  ).join()
  if cap != none { lines += level-curves(heights, nt, nf, (cap,)).first() }
  lines += level-curves(jacobian, nt, nf, (0,)).first()
  drawing({
    import cetz.draw: line
    for run in runs(lines) { line(..run, stroke: mesh) }
  })
}

// The surface of the pictures: Apéry's polynomial immersion reflected in
// the plane of its second and third axes, sampled on the hemisphere about
// its highest point (1, 1, 1)/√3 of the sphere.
#let boy-sampled() = {
  let (r2, r3, r6) = (calc.sqrt(2), calc.sqrt(3), calc.sqrt(6))
  chart(
    (u, t, f) => {
      let (x, y, z) = boy-polynomial(u)
      (-x, y, z)
    },
    (1 / r3, 1 / r3, 1 / r3),
    (1 / r2, -1 / r2, 0),
    (1 / r6, 1 / r6, -2 / r6),
    80,
    320,
  )
}

// The size of the pictures: millimetres to the unit of length.
#let boy-unit = 19.2

// Рис. 90. Boy's surface (`boy-sampled`) seen from above, its level curves
// without the hidden parts; turned as printed.
#let boy-surface() = level-picture(
  boy-sampled(),
  from: 1,
  turn: 30deg,
  unit: boy-unit,
)

// Рис. 91. The "transparent" Boy's surface (`boy-sampled`): the mesh of
// its chart, the circles of latitude and the meridians of the hemisphere,
// all drawn, the hidden ones too. The orthographic view (the azimuth
// 292.7°, the elevation 64.9°, the picture turned by −29.8°) is the one
// whose outline fits the printed outline best.
#let boy-surface-transparent() = {
  let (nt, nf, us, ps) = boy-sampled()
  let w = nf + 1
  let view = cap-view(292.7deg, 64.9deg, 1, 27.8, (0, 0), roll: -29.8deg)
  let points = ps.map(view.at)
  drawing({
    import cetz.draw: line, set-style
    set-style(stroke: (thickness: 0.35pt))
    for i in range(nt + 1) { line(..points.slice(i * w, i * w + w)) }
    for j in range(nf) { line(..range(nt + 1).map(i => points.at(i * w + j))) }
  })
}

// Рис. 92. Top row: two bands of the surface, a free drawing: its vector
// image, its corner and width in mm from the corner of the figure. Bottom
// row: the horizontal sections z = const of the surface of Apéry's
// parametrisation (b = √2/2) at increasing heights: below the triple point
// (at z = 2/3, whatever b), through it, between it and the saddles, through
// the three saddle points (z = 1, where the section takes in the whole
// circle of the equator; the points marked), and round the three highest
// points. Each section is set in the box of its printed picture (mm from
// the corner of the figure: left, right, top, bottom), turned as printed,
// in the lines of the top row.
#let boy-construction-start() = {
  let b = calc.sqrt(2) / 2
  let (nt, nf) = (90, 360)
  let ps = chart(
    (u, t, f) => boy-ellipses(t, f, b),
    (0, 0, 1),
    (1, 0, 0),
    (0, 1, 0),
    nt,
    nf,
  ).ps
  let levels = (0.4, 2 / 3, 0.85, 0.95, 1, 1.7)
  let boxes = (
    (0, 18.1, 33.3, 51),
    (20.2, 37.8, 32.7, 51.6),
    (39.4, 55.8, 33, 50.2),
    (56.8, 73.3, 33.5, 50.7),
    (75.5, 91.1, 34.2, 49.6),
    (94.7, 109.8, 34.5, 49.7),
  )
  let (c, s) = (calc.cos(105deg), calc.sin(105deg))
  let turned((x, y, ..)) = (c * x - s * y, s * x + c * y)
  let sections = level-curves(ps.map(p => p.at(2)), nt, nf, levels)
  drawing({
    import cetz.draw: circle, line
    book-picture(
      "/assets/figures/boy-construction-bands.svg",
      64.01,
      corner: (20.79, 0.34),
      anchor: "north-west",
    )
    for (n, curves) in sections.enumerate() {
      let curves = curves.map(curve => curve.map(((k1, k2, r)) => turned(
        ps.at(k1).zip(ps.at(k2)).map(((p, q)) => p + r * (q - p)),
      )))
      let xs = curves.join().map(p => p.at(0))
      let ys = curves.join().map(p => p.at(1))
      let (middle-x, middle-y) = (
        (calc.min(..xs) + calc.max(..xs)) / 2,
        (calc.min(..ys) + calc.max(..ys)) / 2,
      )
      let (x0, x1, y0, y1) = boxes.at(n)
      // The printed lines take up 0.3 mm of the box.
      let scale = (x1 - x0 - 0.3) / (calc.max(..xs) - calc.min(..xs))
      let put((x, y)) = (
        (x0 + x1) / 2 + scale * (x - middle-x),
        -(y0 + y1) / 2 + scale * (y - middle-y),
      )
      for curve in curves.filter(curve => curve.len() > 1) {
        line(..curve.map(put), stroke: figure-line)
      }
      if levels.at(n) == 1 {
        for phi in (0, calc.pi / 3, 2 * calc.pi / 3) {
          let saddle = turned(boy-ellipses(0, phi, b))
          circle(put(saddle), radius: 0.3, fill: black, stroke: none)
        }
      }
    }
  })
}

// Рис. 93. Boy's surface (`boy-sampled`) seen from above without its part
// above z = 0.7 (a disc: what is left is a Möbius band), and the whole
// surface seen from below; turned as printed.
#let boy-construction-end() = {
  let sampled = boy-sampled()
  grid(
    columns: 2,
    column-gutter: 9mm,
    level-picture(sampled, from: 1, turn: 30deg, unit: boy-unit, cap: 0.7),
    level-picture(sampled, from: -1, turn: 90deg, unit: boy-unit),
  )
}
