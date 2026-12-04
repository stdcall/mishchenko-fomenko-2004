// The figures of § 20: the surfaces of revolution of constant negative
// curvature of problem 20.23, built from their meridians. With K = −1
// (a = 1) and s the length along a meridian, its radius ρ(s) satisfies
// ρ'' = ρ and its height grows by √(1 − ρ'²) ds. The spool of Minding,
// ρ = k ch s, lies between two cuspidal edges, where ρ' = ±1; the top of
// Minding, ρ = k sh s, meets the axis at an angle and ends at such an edge;
// the pseudosphere of Beltrami, ρ = e^(−s), the surface of the tractrix, has
// the axis for its asymptote.
#import "common.typ": (
  cetz, cutout, fine-dash, inside-polygon, label-lines, lettered-drawing,
  orthographic, sample, spot, thin-line,
)
#import "05-riemannian-metric.typ": outlined, scene, steps, turn

// A meridian of the curvature −1 by its length s from s0 to s1: the radius
// `radius(s)`, its derivative `slope(s)` and the height z, the integral of
// √(1 − ρ'²) from s0, tabulated in n steps by the midpoint rule. Returns
// `at`, the map s ↦ (ρ, z), and the ends `from` and `to`.
#let meridian(radius, slope, s0, s1, n: 400) = {
  let h = (s1 - s0) / n
  let heights = (0,)
  for i in range(n) {
    let p = slope(s0 + (i + 0.5) * h)
    heights.push(heights.last() + h * calc.sqrt(calc.max(0, 1 - p * p)))
  }
  (
    at: s => {
      let x = calc.clamp((s - s0) / h, 0, n)
      let i = calc.min(int(x), n - 1)
      let (z0, z1) = (heights.at(i), heights.at(i + 1))
      (radius(s), z0 + (z1 - z0) * (x - i))
    },
    from: s0,
    to: s1,
  )
}

// The meridian of the spool, ρ = k ch s, between its edges s = ±arsh(1/k);
// the edge radius is √(1 + k²).
#let spool-meridian(k) = {
  let edge = calc.ln((1 + calc.sqrt(1 + k * k)) / k)
  meridian(s => k * calc.cosh(s), s => k * calc.sinh(s), -edge, edge)
}

// The meridian of the top, ρ = k sh s, from the axis, s = 0, to its edge
// s = arch(1/k); the edge radius is √(1 − k²).
#let top-meridian(k) = meridian(
  s => k * calc.sinh(s),
  s => k * calc.cosh(s),
  0,
  calc.ln((1 + calc.sqrt(1 - k * k)) / k),
)

// The tractrix ρ = e^(−s) from its edge, s = 0, to s = `length`.
#let tractrix-meridian(length) = meridian(
  s => calc.exp(-s),
  s => -calc.exp(-s),
  0,
  length,
)

// The length s at which the meridian `m` reaches the height z (its height
// grows with s), by bisection.
#let at-height(m, z) = {
  let (a, b) = (m.from, m.to)
  for _ in range(40) {
    let c = (a + b) / 2
    if (m.at)(c).at(1) < z { a = c } else { b = c }
  }
  (a + b) / 2
}

// The lines of the sketches: the meridians and the edges a little heavier
// than the straight lines; the dashed lines thin, in short dashes.
#let outline-line = 1.4 * thin-line
#let dashed-line = (
  stroke: (
    thickness: 0.5pt,
    dash: fine-dash.stroke.dash,
  ),
)

// The polyline `points` of the page, solid (with `style`) where `seen`
// holds at the middle of a piece, dashed elsewhere.
#let seen-dashed(points, seen, ..style) = {
  let runs = ()
  for (p, q) in points.windows(2) {
    let s = seen(p.zip(q).map(((a, b)) => (a + b) / 2))
    if runs.len() == 0 or runs.last().at(0) != s {
      runs.push((s, (p,)))
    }
    runs.last().at(1).push(q)
  }
  for (s, run) in runs {
    if s { cetz.draw.line(..run, ..style) } else {
      cetz.draw.line(..run, ..dashed-line)
    }
  }
}

// The view of the sketches of Рис. 85: the axis of the surface along z, the
// eye 11° above the planes of the edges; y runs away from the viewer.
#let sketch-view = orthographic(0deg, 11deg)

// A sketch of a surface of revolution about the axis z seen in
// `sketch-view`. Its `sheets`, the smooth pieces between the cuspidal edges
// from the nearest to the eye on, are each given by the points (ρ, z) of
// its meridian from its near end (`near-edge` if it is an edge) to its far
// end (`far-edge`). Drawn are the meridians in the plane of the page, as
// the outlines, the edges and the axis between the heights `axis`; `page`
// maps the projection to the page. Hidden lines are dashed: the outlines of
// a sheet where they lie within the outline of the sheet before it, the far
// half of an edge where it lies within the outline of the sheet before the
// edge (an outline closed by the far half of the near edge of its sheet
// and the near half of its far edge), the axis inside the surface.
#let revolution-sketch(sheets, axis, page) = {
  import cetz.draw: line
  let pi = calc.pi
  let at(p) = page((sketch-view.project)(p))
  // The arc from the angle `from` to `to` of the circle of the radius rho
  // at the height z; its half from 0 to π is the far one.
  let arc((rho, z), from, to) = range(49).map(j => {
    let phi = from + (to - from) * j / 48
    at((rho * calc.cos(phi), rho * calc.sin(phi), z))
  })
  let side(points, sign) = points.map(((rho, z)) => at((sign * rho, 0, z)))
  let outlines = sheets.map(sheet => {
    let (near, far) = (sheet.points.first(), sheet.points.last())
    (
      side(sheet.points, -1)
        + if sheet.far-edge { arc(far, pi, 2 * pi) } else { () }
        + side(sheet.points.rev(), 1)
        + if sheet.near-edge { arc(near, 0, pi) } else { () }
    )
  })
  let seen-past(outline) = p => (
    outline == none or not inside-polygon(p, outline)
  )
  let style = (stroke: (thickness: outline-line, cap: "round", join: "round"))
  for (i, sheet) in sheets.enumerate() {
    let (near, far) = (sheet.points.first(), sheet.points.last())
    if i == 0 and sheet.near-edge { line(..arc(near, 0, 2 * pi), ..style) }
    if sheet.far-edge {
      line(..arc(far, pi, 2 * pi), ..style)
      seen-dashed(arc(far, 0, pi), seen-past(outlines.at(i)), ..style)
    }
    let before = if i > 0 { outlines.at(i - 1) }
    for sign in (-1, 1) {
      seen-dashed(side(sheet.points, sign), seen-past(before), ..style)
    }
  }
  // The axis, dashed between the ends of the surface on it.
  let (high, low) = (
    sheets.first().points.first().at(1),
    sheets.last().points.last().at(1),
  )
  for (a, b) in (axis.at(0), high, low, axis.at(1)).windows(2) {
    let piece = (at((0, 0, a)), at((0, 0, b)))
    let middle = (a + b) / 2
    if middle < high and middle > low { line(..piece, ..dashed-line) } else {
      line(..piece)
    }
  }
}

// The two sheets of a surface symmetric in the plane of its edge, z = 0:
// the upper one by the points (ρ, z) of its meridian from its end down to
// the edge, the lower one its mirror image.
#let mirrored(points) = (
  (points: points, near-edge: false, far-edge: true),
  (
    points: points.rev().map(((rho, z)) => (rho, -z)),
    near-edge: true,
    far-edge: false,
  ),
)

// The shading of the sketches of the top and the pseudosphere: short arcs of
// the parallels of the upper sheet (the points of its meridian from its end
// down to the edge) near the edge, on its front to either side, as printed.
#let edge-shading(points, page) = {
  let pi = calc.pi
  let at(p) = page((sketch-view.project)(p))
  let height = points.first().at(1)
  // The parallel at the height z between the angles `from` and `to`.
  let stroke(z, from, to) = {
    let rho = points.find(((rho, h)) => h <= z).at(0)
    cetz.draw.line(
      ..range(13).map(j => {
        let phi = from + (to - from) * j / 12
        at((rho * calc.cos(phi), rho * calc.sin(phi), z))
      }),
      stroke: 0.5pt,
    )
  }
  for j in range(6) {
    stroke(height * (0.08 + 0.05 * j), -0.2 * pi, -0.05 * pi)
  }
  for j in range(1, 4) {
    stroke(height * 0.012 * j, -0.42 * pi, -0.2 * pi)
    stroke(height * 0.012 * j, -0.8 * pi, -0.62 * pi)
  }
}

// Рис. 85. Left, the meridians of the three surfaces in the plane of the
// axis, each scaled to end at the common point E of the edge line, 22,4 mm
// from the axis: the tractrix (up to 43 mm), the top, k = 0,47, which meets
// the axis, and the spool, k = 0,37, which touches the edge line at E and
// the line of its other edge; as printed, the heights are drawn at 0,55 of
// the scale of the radii. Right, sketches of the surfaces themselves in the
// same proportions, the eye 11° above the planes of the edges: a Chinese
// lantern of three spools, k = 0,57, with edges 9,83 mm in radius (its axis
// lying along the page), the top, k = 0,28, and the pseudosphere up to the
// height 2,6, both with edges 8,3 mm in radius and mirrored in the plane of
// the edge.
#let minding-profiles() = lettered-drawing({
  import cetz.draw: *
  let squeeze = 0.55
  let edge = 22.4
  let vertical(body) = std.rotate(-90deg, reflow: true, body)
  // The points of the meridian m from s0 to s1 scaled to the edge radius
  // `to` from rho-e, `height(z)` the height above the edge in its units.
  let scaled(m, s0, s1, to, rho-e, height: z => z) = sample(
    m.at,
    s0,
    s1,
    n: 300,
  ).map(((rho, z)) => (to * rho / rho-e, squeeze * to * height(z) / rho-e))
  let curve = (stroke: (thickness: outline-line, cap: "round"))
  // The tractrix.
  let tractrix = tractrix-meridian(5)
  let up-to = 43
  line(
    ..scaled(tractrix, 0, 5, edge, 1).filter(p => p.at(1) <= up-to),
    ..curve,
  )
  // The top, from the axis to E.
  let k = 0.47
  let top = top-meridian(k)
  let top-edge = (top.at)(top.to).at(1)
  let top-points = scaled(
    top,
    0,
    top.to,
    edge,
    calc.sqrt(1 - k * k),
    height: z => top-edge - z,
  )
  line(..top-points, ..curve)
  // The spool, from its lower edge at E.
  let k = 0.37
  let spool = spool-meridian(k)
  let spool-points = scaled(
    spool,
    spool.from,
    spool.to,
    edge,
    calc.sqrt(1 + k * k),
  )
  line(..spool-points, ..curve)
  let (e, t) = (spool-points.first(), spool-points.last())
  // The axis, the edge line, the lines through the edges of the spool.
  line((0, -18), (0, 44.85))
  line((-7.75, 0), (edge + 9.1, 0))
  line(e, (edge, 38.7), ..dashed-line)
  line((10.8, t.at(1)), (edge + 9.2, t.at(1)), ..dashed-line)
  for p in (e, t, top-points.first()) { spot(p) }
  // The arrow of the touching, broken by its label.
  let middle = (edge + 3.2, 14.9)
  arc-through(
    (rel: (1, -1.3), to: t),
    middle,
    (rel: (1.1, 0.85), to: e),
    stroke: thin-line,
    mark: (
      start: "stealth",
      end: "stealth",
      length: 2mm,
      width: 1mm,
      inset: 0.5mm,
    ),
  )
  content(middle, cutout(vertical[Касание]), padding: 0)
  // The labels along the axis.
  content((0, 37.1), vertical[Асимптота], anchor: "east")
  content(
    top-points.first(),
    vertical(label-lines[Точка][пересечения]),
    anchor: "east",
  )
  // The two lines of this label stand on either side of the axis, each the
  // common gap from it.
  content((0, -10.76), vertical[Ось], anchor: "east")
  content((0, -10.76), vertical[вращения], anchor: "west")
  // The Chinese lantern: its first ring centred at (46,86; 33,64) mm, the
  // axis along the page.
  let lean = calc.cos(11deg)
  let k = 0.57
  let lantern = spool-meridian(k)
  let ring = 9.83
  let rho-e = calc.sqrt(1 + k * k)
  let length = squeeze * ring * (lantern.at)(lantern.to).at(1) / rho-e
  let centre = (46.86, 33.64)
  let along((x, y)) = (centre.at(0) - y, centre.at(1) + x)
  let sheet(j) = (
    points: scaled(lantern, lantern.to, lantern.from, ring, rho-e).map((
      (rho, z),
    ) => (rho, z - (j + 1) * length)),
    near-edge: true,
    far-edge: true,
  )
  revolution-sketch(
    range(3).map(sheet),
    (4.26 / lean, -3 * length - 5.84 / lean),
    along,
  )
  for j in range(4) {
    spot(along((sketch-view.project)((0, 0, -j * length))))
  }
  // The label centred under the axis line.
  content(
    (centre.at(0) + (3 * length * lean + 5.84 - 4.26) / 2, 20.46),
    [Китайский фонарик],
    anchor: "north",
    padding: 0,
  )
  // The top and the pseudosphere, their edges centred 0,4 mm above the
  // edge line on the left.
  let radius = 8.3
  let shifted(x) = ((u, v)) => (x + u, 0.4 + v)
  let k = 0.28
  let top = top-meridian(k)
  let top-edge = (top.at)(top.to).at(1)
  let points = scaled(
    top,
    0,
    top.to,
    radius,
    calc.sqrt(1 - k * k),
    height: z => top-edge - z,
  )
  revolution-sketch(
    mirrored(points),
    (9.3 / lean, -9.3 / lean),
    shifted(49.98),
  )
  edge-shading(points, shifted(49.98))
  content((49.98, -15.2), [Волчок], anchor: "north", padding: 0)
  let tractrix = tractrix-meridian(5)
  let points = scaled(tractrix, at-height(tractrix, 2.6), 0, radius, 1)
  revolution-sketch(
    mirrored(points),
    (12.7 / lean, -12.7 / lean),
    shifted(76.57),
  )
  edge-shading(points, shifted(76.57))
  content((76.57, -15.2), [Псевдосфера], anchor: "north", padding: 0)
})

// Рис. 86. The spool, k = 0,293, the top, k = 0,243, and the pseudosphere
// as meshes of their parallels and of 16 meridians, seen from above at
// 17,7°, 15,2° and 16,3°, a = 10,42, 11,87 and 12,95 mm. The parallels of
// the spool are 8 equal steps of the length of its meridian between the
// edges; those of the top divide its height into four. The pseudosphere is
// cut off at the radius 0,89 below and at the height 2 above, its parallels
// 0,52 apart in height from the lower cut. As printed, the heights of the
// spool and of the top are drawn at 0,7 and 0,75 of the scale of their
// radii.
#let minding-surfaces() = {
  // The surface of revolution of the meridian m with the height `height(z)`
  // drawn at `squeeze` of the scale of the radii.
  let revolved(m, height: z => z, squeeze: 1) = (s, phi) => {
    let (rho, z) = (m.at)(s)
    (rho * calc.cos(phi), rho * calc.sin(phi), squeeze * height(z))
  }
  let picture(elevation, unit, f, us) = {
    let view = orthographic(0deg, elevation)
    scene(view, unit, outlined(f, us, turn(16), view, fine: 2, trace: 3))
  }
  let spool = spool-meridian(0.293)
  let top = top-meridian(0.243)
  let top-edge = (top.at)(top.to).at(1)
  let tractrix = tractrix-meridian(3)
  let low = -calc.ln(0.89)
  let base = (tractrix.at)(low).at(1)
  grid(
    columns: 3,
    column-gutter: (10.8mm, 10.2mm),
    align: bottom,
    picture(
      17.7deg,
      10.42,
      revolved(spool, squeeze: 0.7),
      steps(spool.from, spool.to, 8),
    ),
    picture(
      15.2deg,
      11.87,
      revolved(top, height: z => top-edge - z, squeeze: 0.75),
      (0, ..(1, 2, 3).map(j => at-height(top, top-edge * j / 4)), top.to),
    ),
    picture(
      16.3deg,
      12.95,
      revolved(tractrix),
      (
        low,
        ..(1, 2, 3).map(j => at-height(tractrix, base + 0.52 * j)),
        at-height(tractrix, 2),
      ),
    ),
  )
}
