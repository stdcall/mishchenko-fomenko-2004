// The figure of § 6: a surface S and the surface S* parallel to it,
// drawn from the profile of S.
#import "common.typ": (
  cetz, drawing, spline-through, thin-line, vec-add, vec-scale,
)

// Where the segments p–q and r–s cross: the point, or none.
#let crossing(p, q, r, s) = {
  let (a, b) = (
    q.zip(p).map(((x, y)) => x - y),
    s
      .zip(r)
      .map(((x, y)) => (
        x - y
      )),
  )
  let det = a.at(0) * b.at(1) - a.at(1) * b.at(0)
  if det == 0 { return none }
  let (dx, dy) = (r.at(0) - p.at(0), r.at(1) - p.at(1))
  let t = (dx * b.at(1) - dy * b.at(0)) / det
  let u = (dx * a.at(1) - dy * a.at(0)) / det
  if t > 0 and t < 1 and u > 0 and u < 1 { vec-add(p, vec-scale(t, a)) } else {
    none
  }
}

// The loops of the polyline `points`: for each place where it crosses
// itself, the indices `from`–`to` of the points between the two passes
// through the crossing and the crossing point `at`.
#let loops(points) = {
  let found = ()
  let i = 0
  let count = points.len()
  while i < count - 1 {
    let cut = none
    for j in range(count - 2, i + 1, step: -1) {
      let x = crossing(
        points.at(i),
        points.at(i + 1),
        points.at(j),
        points.at(j + 1),
      )
      if x != none {
        cut = (j, x)
        break
      }
    }
    if cut != none {
      found.push((from: i + 1, to: cut.at(0), at: cut.at(1)))
      i = cut.at(0) + 1
    } else { i += 1 }
  }
  found
}

// The polyline `points` with its loops cut off: the points between the two
// passes through a crossing give way to the crossing point.
#let without-loops(points) = {
  let kept = ()
  let start = 0
  for loop in loops(points) {
    kept += points.slice(start, loop.from)
    kept.push(loop.at)
    start = loop.to + 1
  }
  kept + points.slice(start)
}

// Рис. 46. A cylindrical surface S, its profile a free smooth curve through
// the points `profile` (mm) in the plane of the page and its generators
// along the depth `depth`, with the parallel surface S* at the distance
// `apart` along the normals. Where the normals of S meet closer than
// `apart`, the curve of their ends forms a loop; S* is the part of it that
// lies at the distance `apart` from S, the loop cut off. The normals stand
// on the front face and on the right one; they are spaced evenly in the
// length of S together with their turn, so that they crowd where S bends.
// The normals whose ends fall in the loop stop short of the normal at the
// sharpest bend, so that they converge without crossing, as printed, and
// without arrowheads.
#let parallel-surfaces() = {
  set text(size: 8.5pt)
  drawing({
    import cetz.draw: *
    let profile = (
      (0, 0),
      (8, -0.4),
      (15.6, -5.8),
      (20.7, -8.6),
      (26.6, -5.7),
      (36.7, 3.2),
      (45.1, 7.6),
      (53, 7.2),
    )
    let apart = 8
    let margin = 0.5
    let depth = (7.6, 16)
    let step = 2.9
    let tip = (end: "stealth", length: 1.7mm, width: 0.75mm, inset: 0.4mm)
    let outline = (thickness: 1.4 * thin-line)
    let surface = spline-through(profile, n: 24)
    let last = surface.len() - 1
    // The unit normals of S, upwards, by central differences.
    let normals = range(surface.len()).map(i => {
      let (p, q) = (
        surface.at(calc.max(i - 1, 0)),
        surface.at(calc.min(
          i + 1,
          last,
        )),
      )
      let (dx, dy) = (q.at(0) - p.at(0), q.at(1) - p.at(1))
      let length = calc.sqrt(dx * dx + dy * dy)
      (-dy / length, dx / length)
    })
    let ends = range(surface.len()).map(i => vec-add(
      surface.at(i),
      vec-scale(apart, normals.at(i)),
    ))
    let parallel = without-loops(ends)
    // How far along the normal at i it meets the normal at j.
    let meet = (i, j) => {
      let (u, v) = (normals.at(i), normals.at(j))
      let (dx, dy) = (
        surface.at(j).at(0) - surface.at(i).at(0),
        surface.at(j).at(1) - surface.at(i).at(1),
      )
      (dx * v.at(1) - dy * v.at(0)) / (u.at(0) * v.at(1) - u.at(1) * v.at(0))
    }
    // In a loop, a normal stops where it meets the normal at the sharpest
    // bend of S, the one that meets its neighbour first, and that one where
    // it meets its neighbour.
    let reach = (:)
    for loop in loops(ends) {
      let middle = range(loop.from, loop.to + 1)
        .filter(i => meet(i, i + 1) > 0)
        .sorted(key: i => meet(i, i + 1))
        .first()
      for i in range(loop.from, loop.to + 1) {
        let t = meet(i, if i == middle { i + 1 } else { middle })
        if t > margin and t < apart { reach.insert(str(i), t - margin) }
      }
    }
    let reach-end = i => if str(i) in reach {
      vec-add(surface.at(i), vec-scale(reach.at(str(i)), normals.at(i)))
    } else { ends.at(i) }
    let back = points => points.map(p => vec-add(p, depth))
    // The front face: S, S* and the normals between them.
    line(..surface, stroke: outline)
    line(..parallel, stroke: outline)
    let measure = 0
    let next = 0
    for i in range(surface.len()) {
      if i > 0 {
        let (p, q) = (surface.at(i - 1), surface.at(i))
        let turn = calc.abs(
          calc.atan2(..normals.at(i - 1)) - calc.atan2(..normals.at(i)),
        )
        measure += (
          calc.sqrt(
            calc.pow(q.at(0) - p.at(0), 2) + calc.pow(q.at(1) - p.at(1), 2),
          )
            + apart * turn.rad()
        )
      }
      // The normals stopped short carry no arrowhead: their heads would
      // merge into one black wedge where they meet.
      if measure >= next or i == last {
        let head = if str(i) in reach { none } else { tip }
        line(surface.at(i), reach-end(i), mark: head)
        next += step
      }
    }
    // The top face, S* drawn back along the generators.
    line(parallel.first(), vec-add(parallel.first(), depth), stroke: outline)
    line(..back(parallel), stroke: outline)
    // The right face with its normals.
    let (corner, top) = (surface.last(), ends.last())
    line(corner, vec-add(corner, depth), stroke: outline)
    line(top, vec-add(top, depth), stroke: outline)
    for k in range(1, 5) {
      let shift = vec-scale(k / 4, depth)
      line(vec-add(corner, shift), vec-add(top, shift), mark: tip)
    }
    // The names of the surfaces, over S* and under S.
    let named = int(last * 0.83)
    content(ends.at(named), $S^*$, anchor: "south", padding: 1.6)
    content(surface.at(named), $S$, anchor: "north", padding: 1.6)
  })
}
