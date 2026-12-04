// The figures of the answers to § 1: the coordinate lines of the plane
// systems of answers 1.1–1.4, each drawn from the formulas of its answer.
#import "common.typ": arrowed, cetz, cutout, drawing, runs-where, sample

// The labels of these figures, smaller than the text of the answers.
#let grid-drawing(body) = {
  set text(size: 7.5pt)
  drawing(body)
}

// The names of the curves inside a grid, smaller still: they stand in the
// little room between two curves.
#let inner-name(body) = text(size: 6pt, body)

// The pieces of the curve through `points` that stay in the box
// |x| ⩽ `width`, |y| ⩽ `height`.
#let clipped(points, width, height) = {
  for run in runs-where(points, ((x, y)) => (
    calc.abs(x) <= width and calc.abs(y) <= height
  )) {
    cetz.draw.line(..run)
  }
}

#let scaled(unit, points) = points.map(p => p.map(c => c * unit))

// Рис. 113. The polar system: the circles r = 1, …, 4 and the rays
// φ = kπ/6; the rays φ = 0, π/2, π, −π/2 are the axes.
#let polar-grid() = grid-drawing({
  import cetz.draw: *
  let unit = 6.55
  let ray = 5
  for r in range(1, 5) { circle((0, 0), radius: r * unit) }
  let names = (
    "1": ($phi = pi\/6$, "south-west"),
    "2": ($phi = pi\/3$, "south-west"),
    "4": ($phi = 2 pi\/3$, "south-east"),
    "5": ($phi = 5 pi\/6$, "south-east"),
    "-1": ($phi = -pi\/6$, "north-west"),
    "-2": ($phi = -pi\/3$, "north-west"),
    "-4": ($phi = -2 pi\/3$, "north-east"),
    "-5": ($phi = -5 pi\/6$, "north-east"),
  )
  for (k, (name, side)) in names {
    let angle = int(k) * 30deg
    let end = (ray * unit * calc.cos(angle), ray * unit * calc.sin(angle))
    line((0, 0), end)
    content(end, name, anchor: side, padding: 0.4)
  }
  // The axis x reaches further than the rays, to leave room for r = 4.
  let (left, right) = (-4.9 * unit, 5.5 * unit)
  let (bottom, top) = (-5.3 * unit, 5.2 * unit)
  arrowed((left, 0), (right, 0))
  arrowed((0, bottom), (0, top))
  content((right, 0), $phi = 0$, anchor: "west", padding: 0.6)
  content((right, 0), $x$, anchor: "north-east", padding: (top: 1.2))
  content((0, top), $phi = pi\/2$, anchor: "south", padding: 1.2)
  content((0, top), $y$, anchor: "north-east", padding: (right: 1.2))
  content((left, 0), $phi = pi$, anchor: "east", padding: 0.4)
  content((0, bottom), $phi = -pi\/2$, anchor: "north", padding: 0.6)
  // The radii named above the axis, each in the middle of the room
  // outside its circle: up to the next circle or to the arrowhead, 3 mm.
  for r in range(1, 5) {
    let outer = if r < 4 { (r + 1) * unit } else { right - 3 }
    content(
      ((r * unit + outer) / 2, 0),
      inner-name($r = #r$),
      anchor: "south",
    )
  }
})

// Рис. 114. The elliptic system x₁ = ch u₁ cos u₂, x₂ = sh u₁ sin u₂: the
// ellipses u₁ = 1,5; 2,0; 2,5 about the foci ±1 and the halves of the
// hyperbolas u₂ = ±π/6, ±π/3, ±2π/3, ±5π/6; the lines u₂ = 0, π/2, π,
// −π/2 lie on the axes.
#let elliptic-grid() = grid-drawing({
  import cetz.draw: *
  let unit = 4.26
  let point(u1, u2) = (
    unit * calc.cosh(u1) * calc.cos(u2),
    unit * calc.sinh(u1) * calc.sin(u2),
  )
  for u1 in (1.5, 2.0, 2.5) {
    line(..sample(u2 => point(u1, u2), 0, 2 * calc.pi, n: 160), close: true)
  }
  let reach = 2.85
  let names = (
    "1": ($u_2 = pi\/6$, "south-west"),
    "2": ($u_2 = pi\/3$, "south-west"),
    "4": ($u_2 = 2 pi\/3$, "south-east"),
    "5": ($u_2 = 5 pi\/6$, "south-east"),
    "-1": ($u_2 = -pi\/6$, "north-west"),
    "-2": ($u_2 = -pi\/3$, "north-west"),
    "-4": ($u_2 = -2 pi\/3$, "north-east"),
    "-5": ($u_2 = -5 pi\/6$, "north-east"),
  )
  for (k, (name, side)) in names {
    let u2 = int(k) * calc.pi / 6
    line(..sample(u1 => point(u1, u2), 0, reach, n: 60))
    content(point(reach, u2), name, anchor: side, padding: 0.4)
  }
  let (left, right) = (-7.6 * unit, 7.8 * unit)
  let (bottom, top) = (-8.2 * unit, 8.2 * unit)
  arrowed((left, 0), (right, 0))
  arrowed((0, bottom), (0, top))
  content((right, 0), $u_2 = 0$, anchor: "west", padding: 0.6)
  content((right, 0), $x_1$, anchor: "north-east", padding: (top: 1.2))
  content((0, top), $u_2 = pi\/2$, anchor: "south", padding: 1.2)
  content((0, top), $x_2$, anchor: "north-east", padding: (right: 1.2))
  content((left, 0), $u_2 = pi$, anchor: "east", padding: 0.6)
  content((0, bottom), $u_2 = -pi\/2$, anchor: "north", padding: 0.6)
  // The foci ±1 under the axis, inside the angle of the hyperbolas ±π/6
  // that meet the axis just short of them: 0,4 mm clear of both.
  let below = -1.47
  let clear(y) = (
    calc.cos(calc.pi / 6)
      * unit
      * calc.sqrt(
        1 + calc.pow(y / (calc.sin(calc.pi / 6) * unit), 2),
      )
  )
  content((-clear(below - 0.93) - 0.4, below), $-1$, anchor: "east")
  content((clear(below - 0.93) + 0.4, below), $1$, anchor: "west")
  // The ellipses named inside the grid: u₁ = 2,0 and 2,5
  // outside their ellipses, as printed. Outside u₁ = 1,5 there is no room
  // (6 mm to the next ellipse): its name stands on it, in a cut-out, in the
  // middle between the hyperbola π/6 and the ellipse u₁ = 2,0.
  let name(value) = inner-name($u_1 = #value$)
  let ellipse-x(u1, y) = (
    unit
      * calc.cosh(u1)
      * calc.sqrt(1 - calc.pow(y / (unit * calc.sinh(u1)), 2))
  )
  content((ellipse-x(2.0, 4.26), 4.26), name("2,0"), anchor: "west")
  content((7.22 * unit, 1.74 * unit), name("2,5"))
  // The cut-out, 1,8 + 2 × 0,45 mm high, 0,15 mm clear of the axis, and as
  // narrow at the sides as the room asks.
  let (low, high) = (0.3, 3.0)
  content(
    ((clear(high) + ellipse-x(2.0, low)) / 2, (low + high) / 2),
    cutout(name("1,5"), outset: (x: 0.15mm, y: 0.45mm)),
  )
})

// Рис. 115. The parabolic system x₁ = u₁² − u₂², x₂ = 2u₁u₂: the parabolas
// u₁ = 1, …, 4 (opening to the left) and u₂ = 1, …, 4 (to the right), the
// other coordinate up to 4,3 and the curves within |x₂| ⩽ 19,5.
#let parabolic-grid() = grid-drawing({
  import cetz.draw: *
  let unit = 1.83
  let reach = 4.3
  for c in range(1, 5) {
    for side in (1, -1) {
      clipped(
        scaled(unit, sample(
          t => (side * (c * c - t * t), 2 * c * t),
          -reach,
          reach,
          n: 120,
        )),
        30 * unit,
        19.5 * unit,
      )
    }
  }
  let (left, right) = (-19.7 * unit, 21 * unit)
  let (bottom, top) = (-19.9 * unit, 22.7 * unit)
  arrowed((left, 0), (right, 0))
  arrowed((0, bottom), (0, top))
  content((right, 0), $x_1$, anchor: "north-east", padding: (top: 1.2))
  content((0, top), $x_2$, anchor: "north-east", padding: (right: 1.2))
  // The labels at the ends of the curves or beside them.
  let end(u1, u2) = ((u1 * u1 - u2 * u2) * unit, 2 * u1 * u2 * unit)
  content(end(1, reach), $u_1 = 1$, anchor: "east", padding: 0.4)
  content(end(2, reach), $u_1 = 2$, anchor: "east", padding: 0.4)
  content(end(reach, 1), $u_2 = 1$, anchor: "west", padding: 0.4)
  content(end(reach, 2), $u_2 = 2$, anchor: "west", padding: 0.4)
  for (name, at) in (
    ($u_2 = 3$, (-5.3, 16)),
    ($u_1 = 3$, (5.3, 16)),
    ($u_2 = 4$, (-16, 12.4)),
    ($u_1 = 4$, (15.7, 12.4)),
  ) {
    content(at.map(c => c * unit), name)
  }
})

// Рис. 116. The bipolar system x₁ + i x₂ = th((u₁ + i u₂)/2): the circles
// u₁ = ±0,2, ±0,5, ±1,0 about the foci ±1 (centre cth u₁, radius 1/sh u₁)
// and the circles through the foci made of the arcs u₂ = ±8π/10, ∓2π/10
// and u₂ = ±9π/10, ∓π/10 (centre (0, −ctg u₂), radius 1/|sin u₂|), within
// |x₁| ⩽ 7,3, |x₂| ⩽ 5,95; the line u₁ = 0 is the axis x₂.
#let bipolar-grid() = grid-drawing({
  import cetz.draw: *
  let unit = 5.1
  let (width, height) = (7.3, 5.95)
  let circle-points(centre, radius) = sample(
    t => (
      unit * (centre.at(0) + radius * calc.cos(t)),
      unit * (centre.at(1) + radius * calc.sin(t)),
    ),
    0,
    2 * calc.pi,
    n: 240,
  )
  for u1 in (0.2, 0.5, 1.0) {
    let centre = 1 / calc.tanh(u1)
    let radius = 1 / calc.sinh(u1)
    for side in (1, -1) {
      clipped(
        circle-points((side * centre, 0), radius),
        width * unit,
        height * unit,
      )
    }
  }
  for u2 in (0.8 * calc.pi, 0.9 * calc.pi) {
    let centre = -1 / calc.tan(u2)
    let radius = 1 / calc.sin(u2)
    for side in (1, -1) {
      clipped(
        circle-points((0, side * centre), radius),
        width * unit,
        height * unit,
      )
    }
  }
  let (left, right) = (-7.4 * unit, 7.5 * unit)
  let (bottom, top) = (-5.97 * unit, 6.6 * unit)
  arrowed((left, 0), (right, 0))
  arrowed((0, bottom), (0, top))
  content((right, 0), $x_1$, anchor: "north", padding: (top: 1.2))
  content((0, top), $x_2$, anchor: "north-east", padding: (right: 1.2))
  content((0.95 * unit, 4.6 * unit), std.rotate(
    -90deg,
    reflow: true,
  )[$u_1 = 0$])
  // The names at their curves, clear of the others where there is room.
  // In the dense middle u₂ = ±8π/10 lie across the circles u₂ = ±9π/10 and
  // u₁ = −1,0 across its own circle: in cut-outs, narrow at the sides. The
  // names u₁ = ±1,0 stand in the middle between their circles and the
  // circles u₁ = ±0,5.
  for (name, at) in (
    ($u_2 = 9 pi\/10$, (2.7, 6.5)),
    ($u_1 = -"0,2"$, (-5.1, 5.4)),
    ($u_1 = "0,2"$, (5.1, 5.4)),
    ($u_1 = -"0,5"$, (-5.07, 1.19)),
    ($u_1 = "0,5"$, (5.0, 1.12)),
    ($-1$, (-0.95, -0.39)),
    ($1$, (0.92, -0.4)),
    ($u_2 = -9 pi\/10$, (3.72, -5.82)),
  ) {
    content(at.map(c => c * unit), name)
  }
  let across(body) = cutout(inner-name(body), outset: (x: 0.15mm, y: 0.45mm))
  for (name, at) in (
    (across($u_2 = 8 pi\/10$), (2.87, 2.69)),
    (across($u_1 = -"1,0"$), (-3.0, 0.35)),
    (inner-name($u_1 = "1,0"$), (3.04, 0.35)),
    (across($u_2 = -8 pi\/10$), (2.87, -2.68)),
  ) {
    content(at.map(c => c * unit), name)
  }
})
