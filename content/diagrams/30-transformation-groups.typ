// The figures of § 30. The two aircraft are free drawings: vector images of
// them with their labels set over them. The Euler angles are built from
// their data: the frame Oxyz, the frame Ox'y'z' turned from it by the
// angles, the quarter discs of the planes Oxy and Ox'y' and the arcs of
// the angles, in an oblique parallel projection.
#import "common.typ": (
  book-picture, cetz, cutout, label-lines, lettered-drawing, sample, vec-add,
  vec-cross, vec-dot, vec-scale,
)
#import "a14-topology.typ": scatter

// Рис. 104. A fighter with the frame O'x'y'z' fixed to it and the fixed
// frame Oxyz: a free drawing.
#let fighter-frames() = lettered-drawing(book-picture(
  "/assets/figures/fighter-frames.svg",
  57.91,
  labels: (
    ((33.24, 35.57), $z'$),
    ((29.78, 24.84), $O'$),
    ((20.11, 23.76), $x'$),
    ((38.35, 15.19), $y'$),
    ((14.11, 17.78), $z$),
    ((15.93, 8.21), $O$),
    ((25.03, 7.66), $y$),
    ((11.99, 4.35), $x$),
  ),
))

// The rotation of the vector v about the unit vector a by the angle t.
#let turn-about(v, a, t) = vec-add(
  vec-scale(calc.cos(t), v),
  vec-scale(calc.sin(t), vec-cross(a, v)),
  vec-scale(vec-dot(a, v) * (1 - calc.cos(t)), a),
)

// The crossing of the ray from the origin along d with the polyline
// `points`, all in the page: the index of the segment crossed and the point.
#let ray-crossing(d, points) = {
  let side(p) = d.at(0) * p.at(1) - d.at(1) * p.at(0)
  for (i, (p, q)) in points.windows(2).enumerate() {
    let (a, b) = (side(p), side(q))
    if a * b <= 0 and a != b {
      let s = a / (a - b)
      let c = p.zip(q).map(((x, y)) => x + s * (y - x))
      if vec-dot(c, d) > 0 { return (i, c) }
    }
  }
  none
}

// Рис. 105. The Euler angles. The axis y is drawn to the right, z up and x
// down to the left at 36° below the horizontal, shortened to 0.58; mm of the
// page. The line of nodes u makes the angle 41° with x in the plane Oxy; z'
// is z turned about u by 47°, x' is u turned about z' by −46°. The arcs of
// the planes Oxy (from x to y) and Ox'y' (from y' to x') have the radius
// 34 mm, the arc of the angle between z and z' 14.4 mm. The quarter disc of
// Oxy is white and covers what lies under it: the axis x' is dashed there.
// The quarter disc of Ox'y' is stippled where it is seen.
#let euler-angles() = lettered-drawing({
  import cetz.draw: *
  set-style(mark: (length: 2.8mm, width: 1.1mm, inset: 0.7mm))
  let lean = 36deg
  let short = 0.58
  let at((x, y, z)) = (
    y - short * calc.cos(lean) * x,
    z - short * calc.sin(lean) * x,
  )
  let (ex, ey, ez) = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
  let nodes = 41deg
  let u = (calc.cos(nodes), calc.sin(nodes), 0)
  let z1 = turn-about(ez, u, 47deg)
  let x1 = turn-about(u, z1, -46deg)
  let y1 = vec-cross(z1, x1)
  let radius = 34
  // The arcs in the planes Oxy and Ox'y', the parameter the angle from x and
  // from x'.
  let in-xy(t) = at(vec-scale(radius, vec-add(
    vec-scale(calc.cos(t), ex),
    vec-scale(calc.sin(t), ey),
  )))
  let in-x1y1(t) = at(vec-scale(radius, vec-add(
    vec-scale(calc.cos(t), x1),
    vec-scale(calc.sin(t), y1),
  )))
  let xy-arc = sample(in-xy, 0deg, 90deg, n: 90)
  // The point of u on the arcs, at the angle 46° from x' in Ox'y'.
  let node = at(vec-scale(radius, u))
  let to-node = sample(in-x1y1, 0deg, 46deg, n: 46)
  let to-y1 = sample(in-x1y1, 46deg, 90deg, n: 44)
  // Where the axis x' leaves the white quarter disc of Oxy.
  let (crossed, cut) = ray-crossing(at(x1), xy-arc)
  let stipple = scatter(size: 7.2, step: 1.2, radius: 0.26)
  // The stippled parts of the quarter disc of Ox'y': above the plane Oxy,
  // and below it outside the white quarter disc, up to the arc of Oxy.
  line((0, 0), ..to-y1, close: true, fill: stipple, stroke: none)
  line(
    cut,
    ..to-node,
    ..xy-arc.slice(crossed + 1, 41).rev(),
    close: true,
    fill: stipple,
    stroke: none,
  )
  // The axes.
  let tip(v, length) = at(vec-scale(length, v))
  line((0, 0), tip(ex, 49.6), mark: (end: "stealth"))
  line((0, 0), tip(ey, 38.4), mark: (end: "stealth"))
  line((0, 0), tip(ez, 30.1), mark: (end: "stealth"))
  line((0, 0), tip(z1, 29.5), mark: (end: "stealth"))
  line((0, 0), tip(y1, 41.4), mark: (end: "stealth"))
  line((0, 0), cut, stroke: (dash: (array: (1.8mm, 0.8mm))))
  line(cut, tip(x1, 42.4), mark: (end: "stealth"))
  line((0, 0), tip(u, 78))
  // The arcs of the angles.
  line(..xy-arc.slice(0, 41), node, mark: (end: "stealth"))
  line(node, ..xy-arc.slice(42))
  line(..to-y1.rev(), ..to-node.rev(), mark: (end: "stealth"))
  let small = 14.4
  let toward = vec-cross(vec-cross(ez, z1), ez)
  let toward = vec-scale(1 / calc.sqrt(vec-dot(toward, toward)), toward)
  line(
    ..sample(
      t => at(vec-scale(small, vec-add(
        vec-scale(calc.cos(t), ez),
        vec-scale(calc.sin(t), toward),
      ))),
      0deg,
      47deg,
      n: 47,
    ),
    mark: (end: "stealth"),
  )
  // The labels.
  content(tip(ex, 49.6), $x$, anchor: "north", padding: 1)
  content(tip(ey, 38.4), $y$, anchor: "north-east", padding: (top: 2.5))
  content(tip(ez, 30.1), $z$, anchor: "east", padding: (right: 1, top: 1.5))
  content(tip(z1, 29.5), $z'$, anchor: "north", padding: (top: 2.5))
  content(tip(y1, 41.4), $y'$, anchor: "north-east", padding: (top: 2.2))
  content(tip(x1, 42.4), $x'$, anchor: "west", padding: (left: 0.8))
  content(tip(u, 72), $u$, anchor: "north-east", padding: (right: 2))
  content((-7.0, 13.8), $theta$)
  content((-3.0, -12.9), cutout($psi$))
  content((3.1, -23.0), $phi$)
})

// Рис. 106. A fighter with the axes of roll, yaw and pitch: a free drawing.
#let navigation-angles() = lettered-drawing(book-picture(
  "/assets/figures/navigation-axes.svg",
  79.97,
  labels: (
    ((72.08, 55.79), std.rotate(-13deg, reflow: true)[Ось крена]),
    ((38.50, 16.55), std.rotate(-110deg, reflow: true)[Ось скольжения]),
    // The pitch axis named beside its arrow, no lower than its head: the
    // figure ends with the arrow, not with the lettering.
    (
      (18.63, 6.57),
      std.rotate(-66deg, reflow: true, align(
        left,
        label-lines[Ось][тангажа],
      )),
    ),
  ),
))
