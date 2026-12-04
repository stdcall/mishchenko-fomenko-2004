// The figures of § 19: the sketch of Рис. 81 as printed; the pseudosphere,
// the Poincaré disc, the stereographic projection and the sphere of the
// Mercator map from their equations; the silhouettes of Рис. 84, a free
// drawing, traced.
#import "common.typ": (
  book-picture, cetz, drawing, lettered-drawing, orthographic, runs-where,
  sample, spot, thick-line, thin-line, vec-add, vec-dot, vec-scale,
)
#import "05-riemannian-metric.typ": (
  contour, fine-surface, outlined, over, scene, space-curve, steps, tag, turn,
)

// Рис. 81, a sketch, as printed (its points in millimetres): on the left
// the circle arcs of the sphere and the Lobachevsky plane through the
// printed points and midpoints, on the right the Euclidean lines.
#let sketch-arc(p, q, r, before: 0, after: 0) = {
  let (ax, ay) = p
  let (bx, by) = q
  let (cx, cy) = r
  let d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
  let (sa, sb, sc) = (ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy)
  let ux = (sa * (by - cy) + sb * (cy - ay) + sc * (ay - by)) / d
  let uy = (sa * (cx - bx) + sb * (ax - cx) + sc * (bx - ax)) / d
  let radius = calc.sqrt((ax - ux) * (ax - ux) + (ay - uy) * (ay - uy))
  let angle((x, y)) = calc.atan2(x - ux, y - uy).rad()
  let tau = 2 * calc.pi
  let ahead(t) = calc.rem(calc.rem(t, tau) + tau, tau)
  let sweep = ahead(angle(r) - angle(p))
  let through = ahead(angle(q) - angle(p))
  let (sweep, sense) = if through < sweep { (sweep, 1) } else {
    (sweep - tau, -1)
  }
  let start = angle(p) - sense * before / radius
  let end = angle(p) + sweep + sense * after / radius
  cetz.draw.line(..sample(
    t => (ux + radius * calc.cos(t), uy + radius * calc.sin(t)),
    start,
    end,
    n: 90,
  ))
}

#let sketch-segment(p, q, before: 0, after: 0) = {
  let way = vec-add(q, vec-scale(-1, p))
  let length = calc.sqrt(vec-dot(way, way))
  let along(t) = vec-add(p, vec-scale(t / length, way))
  cetz.draw.line(along(-before), along(length + after))
}

#let midpoints-three-geometries() = lettered-drawing({
  import cetz.draw: content
  // Printed positions, in pixels of the page at 11,75 per millimetre.
  let at(x, y) = ((x - 340) / 11.75, (1490 - y) / 11.75)
  let dot(p) = spot(p, radius: 0.4mm)
  let mm(px) = px / 11.75
  // On the sphere and the Lobachevsky plane.
  let (a, b, c, d) = (
    at(393, 1127),
    at(431, 1226),
    at(397, 1405),
    at(
      750,
      1237,
    ),
  )
  let (ma, mb, mc) = (at(571, 1102), at(597, 1231), at(558, 1367))
  sketch-arc(a, b, c, before: mm(36), after: mm(26))
  sketch-arc(a, ma, d, before: mm(38), after: mm(50))
  sketch-arc(c, mc, d, before: mm(30), after: mm(48))
  sketch-segment(b, d, before: mm(33), after: mm(37))
  for p in (a, b, c, d, ma, mb, mc) { dot(p) }
  content(at(387, 1157), $A$)
  content(at(411, 1252), $B$)
  content(at(389, 1385), $C$)
  content(at(751, 1206), $D$)
  // On the Euclidean plane: the midpoints of DA, DB, DC on one line.
  let (a, c, d) = (at(896, 1342), at(1159, 1423), at(1172, 1126))
  let b = vec-add(a, vec-scale(0.327, vec-add(c, vec-scale(-1, a))))
  let middle(p) = vec-scale(0.5, vec-add(p, d))
  sketch-segment(a, c, before: mm(40), after: mm(63))
  sketch-segment(d, a, after: mm(43))
  sketch-segment(d, b, after: mm(35))
  sketch-segment(d, c, after: mm(42))
  cetz.draw.set-style(stroke: (dash: (array: (1.8mm, 0.8mm))))
  sketch-segment(middle(a), middle(c), before: mm(45), after: mm(62))
  for p in (a, b, c, d, middle(a), middle(b), middle(c)) { dot(p) }
  content(at(889, 1372), $A$)
  content(at(984, 1398), $B$)
  content(at(1142, 1440), $C$)
  content(at(1164, 1105), $D$)
  content(at(586, 1490), text(size: 9pt)[На $S^2$ и $L^2$])
  content(at(1005, 1490), text(size: 9pt)[На $RR^2$])
})

// Рис. 82, left: the pseudosphere of radius a = 1 lying along the x-axis,
// its tractrix x = −(ln tg(u/2) + cos u), radius sin u, from the edge
// u = π/2 to x = 2, cut along the meridian φ = 261°: the parallels x = 0;
// 0,5; 1; 1,5; 2 and the meridians in steps of π/4, seen with the narrow
// end 13° towards the eye.
#let tractrix-x(u) = -(calc.ln(calc.tan(u / 2)) + calc.cos(u))
#let tractrix-u(x) = {
  let (low, high) = (1e-6, calc.pi / 2)
  for _ in range(60) {
    let middle = (low + high) / 2
    if tractrix-x(middle) > x { low = middle } else { high = middle }
  }
  (low + high) / 2
}

#let pseudosphere-lying() = {
  let view = orthographic(13deg, 0deg)
  let f(u, phi) = (
    tractrix-x(u),
    calc.sin(u) * calc.cos(phi),
    calc.sin(u) * calc.sin(phi),
  )
  let us = (2, 1.5, 1, 0.5, 0).map(tractrix-u)
  let phis = range(9).map(k => (-99deg + k * 45deg).rad())
  scene(
    view,
    17.8,
    outlined(f, us, phis, view, fine: 6, trace: 4, lift: 0.1),
  )
}

// Рис. 82, right: the Poincaré disc as the image of the upper half-plane
// under w = (z − i)/(z + i), which takes ∞ to the point 1. The lines
// x = 3k/14, |k| ⩽ 3, become the lines through 1, the horocycles y = c the
// circles touching the boundary at 1, for c = 0,45 e^(0,44 j), j ⩽ 4.
// Inside the horocycle y = 0,45 and between the outer two lines the
// curves are solid: the cut pseudosphere; outside they are dashed.
#let horocycle-disc() = drawing({
  import cetz.draw: circle, line
  let radius = 19.2
  let solid = (thickness: thin-line, cap: "round", join: "round")
  let dashed = (..solid, dash: (array: (1.5mm, 0.8mm)), cap: "butt")
  let w((x, y)) = {
    // (z − i)/(z + i) with z = x + iy.
    let (a, b) = (x, y - 1)
    let (c, d) = (x, y + 1)
    let n = c * c + d * d
    (radius * (a * c + b * d) / n, radius * (b * c - a * d) / n)
  }
  let step = 3 / 14
  let lowest = 0.45
  let heights = range(5).map(j => lowest * calc.exp(0.44 * j))
  circle((0, 0), radius: radius, stroke: solid)
  for k in range(-3, 4) {
    let x = k * step
    line(
      ..sample(t => w((x, calc.exp(t))), calc.ln(lowest), 9, n: 120),
      stroke: solid,
    )
    line(
      ..sample(t => w((x, calc.exp(t))), -9, calc.ln(lowest), n: 160),
      stroke: dashed,
    )
  }
  for c in heights {
    let edge = calc.atan(3 * step / c).rad()
    line(
      ..sample(s => w((c * calc.tan(s), c)), -edge, edge, n: 80),
      stroke: solid,
    )
    line(
      ..sample(s => w((c * calc.tan(s), c)), edge, 1.5695, n: 160),
      stroke: dashed,
    )
    line(
      ..sample(s => w((c * calc.tan(s), c)), -1.5695, -edge, n: 160),
      stroke: dashed,
    )
  }
})

#let pseudosphere-horocycle() = stack(
  dir: ltr,
  spacing: 8mm,
  align(horizon, pseudosphere-lying()),
  align(horizon, horocycle-disc()),
)

// Рис. 83: the sphere of radius 1 standing on the plane z = 0 at its south
// pole S, its north pole N = (0, 0, 2); the stereographic projection from N
// takes the point of latitude λ and longitude φ to the point at the
// distance 2 tg((π/2 + λ)/2) from S in the direction φ. The plane is the
// square |x|, |y| ⩽ 2,32, seen from the azimuth 39,2° and the elevation
// 24,6°.
#let globe(lam, phi) = (
  calc.cos(lam) * calc.cos(phi),
  calc.cos(lam) * calc.sin(phi),
  1 + calc.sin(lam),
)
#let stereographic-image(lam, phi) = {
  let r = 2 * calc.tan((calc.pi / 2 + lam) / 2)
  (r * calc.cos(phi), r * calc.sin(phi), 0)
}
#let plane-side = 2.32
#let inside-plane((x, y, _)) = (
  calc.abs(x) <= plane-side + 1e-9 and calc.abs(y) <= plane-side + 1e-9
)
#let plane-lines(points, lift: 0.05) = (
  runs-where(points, inside-plane)
    .map(run => space-curve(run, lift: lift))
    .join()
)

#let stereographic-scene(view, ..items) = scene(
  view,
  13.4,
  ..items,
  // The square of the plane.
  {
    let s = plane-side
    let corners = ((s, s, 0), (-s, s, 0), (-s, -s, 0), (s, -s, 0), (s, s, 0))
    corners
      .windows(2)
      .map(((p, q)) => space-curve(sample(
        t => vec-add(p, vec-scale(t, vec-add(q, vec-scale(-1, p)))),
        0,
        1,
        n: 60,
      )))
      .join()
  },
  contour(
    globe,
    steps(-calc.pi / 2, calc.pi / 2, 72),
    turn(144),
    view,
    lift: 1.05,
  ),
)
#let marked-point = circle(radius: 0.4mm, fill: black, stroke: none)
#let marked-pole = circle(radius: 0.55mm, fill: white, stroke: thin-line)
#let projection-line(lam, phi) = {
  let n = (0, 0, 2)
  let p = globe(lam, phi)
  let q = stereographic-image(lam, phi)
  (
    over((n, p), stroke: (
      thickness: thin-line,
      dash: (array: (1.8mm, 0.8mm)),
    ))
      + over((p, q), stroke: (thickness: thick-line, cap: "round"))
      + tag(p, marked-point, padding: 0mm)
      + tag(q, marked-point, padding: 0mm)
  )
}

// Above: the southern hemisphere with its parallels and meridians in steps
// of 10°, the northern with the equator and the meridians φ = kπ/2; on the
// plane, as printed, the images of the meridians in steps of 7,5° and of the
// parallels λ = −15° k; the projections of the equator points φ = −115°,
// −6°, 30°.
#let stereographic-whole() = {
  let pi = calc.pi
  let view = orthographic(39.2deg, 24.6deg)
  let south = steps(-pi / 2, 0, 9)
  stereographic-scene(
    view,
    fine-surface(globe, south, turn(36), fine: 1),
    fine-surface(globe, steps(0, pi / 2, 1), turn(4), fine: 9),
    range(48)
      .map(k => {
        let phi = k * pi / 24
        space-curve(
          sample(
            lam => stereographic-image(lam, phi),
            -pi / 2 + 0.02,
            0,
            n: 40,
          ),
          lift: 0.05,
        )
      })
      .join(),
    range(6)
      .map(k => space-curve(
        sample(
          phi => stereographic-image(-k * pi / 12, phi),
          0,
          2 * pi,
          n: 240,
        ),
        lift: 0.05,
      ))
      .join(),
    projection-line(0, -115deg.rad()),
    projection-line(0, -6deg.rad()),
    projection-line(0, 30deg.rad()),
  )
}

// Below: the half x ⩽ 0 of the sphere with its meridians in steps of 10°
// and parallels in steps of 10°, the other half with the equator and the
// meridians φ = 0, ±π/2; on the plane the images of its meridians and of
// the parallels λ = −75° + 15° k, the line x = 0, dashed from S as far as
// the sphere hides it (y = 1,405); the axis NS and the projection of the
// point λ = −15°, φ = −90°.
#let stereographic-half() = {
  let pi = calc.pi
  let view = orthographic(39.2deg, 24.6deg)
  let half = steps(pi / 2, 3 * pi / 2, 18)
  let s = plane-side
  stereographic-scene(
    view,
    fine-surface(globe, steps(-pi / 2, pi / 2, 18), half, fine: 1),
    fine-surface(
      globe,
      steps(-pi / 2, pi / 2, 2),
      steps(-pi / 2, pi / 2, 2),
      fine: 9,
    ),
    half
      .map(phi => plane-lines(sample(
        t => (t * calc.cos(phi), t * calc.sin(phi), 0),
        0.02,
        4,
        n: 120,
      )))
      .join(),
    range(1, 8)
      .map(k => plane-lines(sample(
        phi => stereographic-image(-pi / 2 + k * pi / 12, phi),
        pi / 2,
        3 * pi / 2,
        n: 200,
      )))
      .join(),
    plane-lines(sample(t => (0, t, 0), -s, s, n: 120)),
    over(((0, 0, 2), (0, 0, 0)), stroke: (
      thickness: thin-line,
      dash: (array: (1.8mm, 0.8mm)),
    )),
    over(((0, 0, 0), (0, 1.405, 0)), stroke: (
      thickness: thin-line,
      dash: (array: (1.8mm, 0.8mm)),
    )),
    projection-line(-15deg.rad(), -90deg.rad()),
    tag((0, 0, 2), marked-pole, padding: 0mm),
    tag((0, 0, 0), marked-pole, padding: 0mm),
  )
}

#let stereographic-projection() = stack(
  spacing: 4.7mm,
  stereographic-whole(),
  stereographic-half(),
)

// Рис. 84: the unit sphere (cos λ cos φ, cos λ sin φ, sin λ) seen from the
// elevation 25°, its visible parallels λ = kπ/8 and meridians φ = kπ/16, and
// the square grid of the map; the silhouette of a man on the map and its
// image on the sphere, a free drawing, traced.
#let mercator-map() = drawing({
  import cetz.draw: circle, line
  let pi = calc.pi
  let radius = 25.45
  let stroke = (thickness: thin-line, cap: "round", join: "round")
  let view = orthographic(0deg, 25deg)
  let at(p) = (view.project)(p).map(c => c * radius)
  let point(lam, phi) = (
    calc.cos(lam) * calc.cos(phi),
    calc.cos(lam) * calc.sin(phi),
    calc.sin(lam),
  )
  let seen(points) = {
    for run in runs-where(points, p => vec-dot(p, view.toward) >= 0) {
      line(..run.map(at), stroke: stroke)
    }
  }
  for k in range(1, 8) {
    let lam = -pi / 2 + k * pi / 8
    seen(sample(phi => point(lam, phi), 0, 2 * pi, n: 240))
  }
  for k in range(32) {
    let phi = k * pi / 16
    seen(sample(lam => point(lam, phi), -pi / 2, pi / 2, n: 120))
  }
  circle((0, 0), radius: radius, stroke: stroke)
  book-picture(
    "/assets/figures/mercator-sphere-man.svg",
    27.79,
    corner: (-16.41, 23.34),
    anchor: "north-west",
  )
  let (left, bottom, cell) = (28.47, -25.02, 5.6)
  for i in range(9) {
    line(
      (left + i * cell, bottom),
      (left + i * cell, bottom + 9 * cell),
      stroke: stroke,
    )
  }
  for j in range(10) {
    line(
      (left, bottom + j * cell),
      (left + 8 * cell, bottom + j * cell),
      stroke: stroke,
    )
  }
  book-picture(
    "/assets/figures/mercator-map-man.svg",
    25.23,
    corner: (35.91, 26.43),
    anchor: "north-west",
  )
})
