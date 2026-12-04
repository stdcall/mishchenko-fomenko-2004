// The front cover: dark green cloth blocked in gold. The authors at the top,
// the title in three lines of condensed capitals in the middle, the mark of
// the publisher at the foot. Places are those of a 536 × 800 photograph of
// the cover; the board lies right of the hinge, so the lettering stands a
// little right of the middle of the page.
#import "../book-style.typ": page-height, page-width

#let cover-x(x) = x / 536 * page-width
#let cover-y(y) = y / 800 * page-height

#let cloth = rgb("0e3d33")
#let gold = rgb("c9a85a")

// The lettering of the blocking: a bold serif, narrowed to `narrow`, the
// lines `pitch` apart, letterspaced by `tracking`, the word spaces
// `spacing`.
#let blocked(
  size,
  pitch,
  body,
  narrow: 78%,
  tracking: 0em,
  spacing: 100%,
) = scale(x: narrow, reflow: true, box(align(center, {
  set par(leading: pitch - 0.66 * size)
  text(
    font: "Liberation Serif",
    weight: "bold",
    size: size,
    tracking: tracking,
    spacing: spacing,
    body,
  )
})))

// Lines centred on the vertical line x of the photograph, the first cap
// line at y.
#let centred-at(x, y, body) = place(
  top + left,
  dy: cover-y(y),
  block(width: 2 * cover-x(x), align(center, body)),
)

// The mark «ФМ» traced from the title page, in gold.
#let gold-mark(height) = image(
  bytes(
    read("/assets/publisher-mark.svg").replace(
      "fill=\"black\"",
      "fill=\"" + gold.to-hex() + "\"",
    ),
  ),
  format: "svg",
  height: height,
)

#let cover() = page(
  width: page-width,
  height: page-height,
  margin: 0pt,
  header: none,
  footer: none,
  numbering: none,
  fill: cloth,
  {
    set par(first-line-indent: 0pt, justify: false, leading: 0.32em)
    set text(fill: gold, top-edge: "cap-height", bottom-edge: "baseline")
    centred-at(296, 88, blocked(
      22pt,
      cover-y(32),
      narrow: 82%,
      spacing: 60%,
    )[А.~С.~Мищенко\
      Ю.~П.~Соловьев\
      А.~Т.~Фоменко])
    centred-at(287, 285, blocked(
      27pt,
      cover-y(43),
      narrow: 62%,
      tracking: 0.08em,
    )[СБОРНИК ЗАДАЧ\
      ПО ДИФФЕРЕНЦИАЛЬНОЙ\ ГЕОМЕТРИИ И ТОПОЛОГИИ])
    place(top + left, dx: cover-x(244), dy: cover-y(636), gold-mark(
      cover-y(54),
    ))
  },
)
