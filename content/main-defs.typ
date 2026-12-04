#import "numbering.typ": (
  family-counter, numbered-record, printed-number, record, record-number,
)

// `#source(n)`: the place where printed page n of the book begins; the page of
// the file is the printed page.
#let source(n) = [#metadata((
  kind: "source",
  file-page: n,
  printed-page: str(n),
))]

// Numbers are semibold in references, but never lighter than a bold heading
// around them, and never letterspaced with their head.
#let number-text(body) = context {
  let weight = text.weight
  let heavy = (
    weight in ("bold", "extrabold", "black")
      or (type(weight) == int and weight > 600)
  )
  text(
    weight: if heavy { weight } else { "semibold" },
    style: "normal",
    tracking: 0pt,
    body,
  )
}

// Keep a reference's invisible position with its first visible word.
// Descriptive references may wrap over several lines.
#let caption-link(body, destination) = {
  if type(body) == str { body = text(body) }
  if body.func() in ([ ].func(), linebreak, parbreak, h, v, metadata) {
    return body
  }
  if body.func() == text and body.has("text") {
    let visible = body.text.match(regex("\\S(?:[\\s\\S]*\\S)?"))
    if visible == none { return body }
    return [#body.text.slice(0, visible.start)#link(
        destination,
        body.text.slice(visible.start, visible.end),
      )#body.text.slice(visible.end)]
  }
  if body.func() == [].func() {
    return body.children.map(it => caption-link(it, destination)).join()
  }
  if body.func() in (emph, strong) {
    let fields = body.fields()
    let inner = fields.remove("body")
    return body.func()(caption-link(inner, destination), ..fields)
  }
  if body.func() == link { body } else { link(destination, body) }
}
#let anchor-caption(body, marker, destination) = {
  if body.func() in ([ ].func(), linebreak, parbreak, h, v, metadata) {
    return (false, body)
  }
  if body.func() == text and body.has("text") {
    let word = body.text.match(regex("\\S+"))
    if word == none { return (false, body) }
    return (
      true,
      [#body.text.slice(0, word.start)#box[
          #marker#link(destination, body.text.slice(word.start, word.end))
        ]#caption-link(body.text.slice(word.end), destination)],
    )
  }
  if body.func() == [].func() {
    let done = false
    let parts = ()
    for child in body.children {
      if done { parts.push(caption-link(child, destination)) } else {
        let (found, content) = anchor-caption(child, marker, destination)
        done = found
        parts.push(content)
      }
    }
    return (done, parts.join())
  }
  if body.func() in (emph, strong, link) {
    let fields = body.fields()
    let (found, content) = anchor-caption(
      fields.remove("body"),
      marker,
      destination,
    )
    return (found, body.func()(content, ..fields))
  }
  (true, box[#marker#link(destination, body)])
}

// A reference prints the own number of its target (numbering.typ): «7» for a
// theorem, a section or a figure, «(3)» for a formula, «[E1]» for a work of
// the editorial bibliography.
#let reference-body(
  it,
  caption,
  trace: true,
  bibliographic-mention: true,
) = context {
  let target = str(it.target)
  let prefix = target.split(":").first()
  // A citation takes its supplement as a place in the work, «[E1, гл. 2]»;
  // `[-]` prints the label alone.
  let locator = if prefix == "bib" and caption { it.supplement }
  let caption = caption and prefix != "bib"
  let record = if it.element != none { numbered-record(it.target) }
  let number = if prefix == "pg" and it.element != none {
    (counter(page).at(it.element.location()).first(),)
  } else if record != none { record-number(record) }
  // A descriptive reference may name an unnumbered statement.
  let pending = number == none and not (caption and record != none)
  let printed = if number == none { "?" } else { printed-number(number) }
  let symbol = if record != none { record.value.at("symbol", default: none) }
  let body = if caption { it.supplement } else if (
    prefix == "eq" and symbol != none
  ) {
    text(style: "normal", tracking: 0pt)[(#number-text(symbol))]
  } else if prefix == "eq" {
    text(style: "normal", tracking: 0pt)[(#number-text(printed))]
  } else if prefix == "bib" and locator == [-] {
    text(style: "normal", tracking: 0pt, number-text(printed))
  } else if prefix == "bib" {
    text(style: "normal", tracking: 0pt)[\[#number-text(printed)#if (
        locator != none
      ) [, #locator]\]]
  } else { number-text(printed) }
  if not trace { return body }
  let destination = if pending { none } else if (
    prefix == "pg" or it.element.func() == math.equation
  ) { it.element.location() } else { record.location() }
  let marker = {
    metadata((
      kind: "cross-reference",
      target: target,
      resolved: not pending,
      printed: printed,
      target-location: destination,
    ))
    if prefix == "bib" {
      [#metadata((
        kind: "bibliography-mention",
        target: target,
        bibliographic-mention: bibliographic-mention,
      ))<bibliography-mention>]
    }
  }
  if caption and not pending {
    return anchor-caption(body, marker, destination).last()
  }
  let anchored = [#marker#body]
  if pending { anchored } else { link(destination, anchored) }
}

#let reference-rules(body, trace: true, bibliographic-mention: true) = {
  show ref: it => {
    let caption = it.supplement not in (auto, none, [], [°], [′])
    let shown = reference-body(
      it,
      caption,
      trace: trace,
      bibliographic-mention: bibliographic-mention,
    )
    // A descriptive reference may wrap; a number, also a citation with its
    // place, stays whole with its marker and with what follows it without a
    // space (a letter of a part «рис. 174в», a comma).
    let citation = str(it.target).starts-with("bib:")
    if caption and not citation and it.supplement != [-] { shown } else {
      [#sym.wj#box(shown)#sym.wj]
    }
  }
  body
}

// A place that the text calls by its page («см. с. 94»): `#page-mark <pg:…>`
// at the place, `с.~@pg:…` in the text.
#let page-mark = metadata((kind: "page-mark"))

#let editorial-note-counter = counter("editorial-note")
#let ed-note(body) = {
  editorial-note-counter.step()
  [#metadata("editorial-note")]
  context {
    // «*1)» in the text and in the note, a space before the note's text.
    let mark = "*" + str(editorial-note-counter.get().first()) + ")"
    footnote(numbering: _ => mark)[#body~— _Прим.~ред._]
    counter(footnote).update(n => n - 1)
  }
}

// `short`: the title in the running head, where the book shortens it. It is
// kept in the supplement of the heading, which prints nowhere else.
#let running(title, short) = if short == none { title } else { short }
// A footnote of a title belongs to the printed title only: the heading, read
// by the bookmarks and the contents, takes the title without it.
#let without-notes(body) = {
  if type(body) != content { body } else if body.func() == footnote {
    []
  } else if body.func() == [].func() {
    body.children.map(without-notes).join()
  } else { body }
}

// «Часть 1» at the head of a new page over a rule (book-style.typ). The
// parts number on the first level of counter(heading), the sections on its
// second through the book: after the heading of a part the counter takes
// back the number of the last section, so that § 16 follows § 15.
#let part(short: none) = {
  pagebreak(weak: true)
  context {
    let before = counter(heading).get()
    let last-section = before.at(1, default: 0)
    // The heading of a part has no words of its own: the bookmark, the
    // contents and the running head print «Часть 1» from its number.
    heading(level: 1, supplement: short, [])
    counter(heading).update((before.first() + 1, last-section))
  }
}
// «§ 1. Системы координат», bold and centred; `short`: the title in the
// running head, where the book shortens it.
#let section(title, short: none) = heading(
  level: 2,
  supplement: running(title, short),
  title,
)

// «ОТВЕТЫ И РЕШЕНИЯ» on a new page; in it «Часть 1», «Часть 2» centred,
// `#answers-part(1)`. The answers to the problems of a section begin with
// `#answers-section(<sec:…>)`, a bookmark «§ 1. Системы координат» that
// prints nothing, as the book prints no heading there; a short rule parts
// the answers of a section from those of the section before it in the same
// part, the baselines about 22 pt above and below it (pp. 250, 255).
#let answer-sections = state("answer-sections", 0)
#let answers(title) = {
  pagebreak(weak: true)
  // The title 58 pt below the baseline of a running head (p. 241).
  v(11mm)
  answer-sections.update(0)
  heading(level: 1, numbering: none, supplement: title, title)
}
#let answers-part(number) = {
  answer-sections.update(0)
  heading(
    level: 2,
    numbering: none,
    outlined: false,
    [Часть~#number],
  )
}
// Floats that each fill a page, two or more in a row (the tables Рис. 110–112,
// Рис. 130 and 131 of the answers to § 7), hold back the next problem, answer
// or answers of a section until they are placed, as printed (pp. 229–233,
// 292–297): the text does not begin at the foot of the page before them and
// go on after them. A single such float lets the text run on, as any other.
// The floats count themselves (statements.typ).
#let page-floats = state("page-floats", 0)
#let after-page-floats = {
  context if page-floats.get() >= 2 { place.flush() }
  page-floats.update(0)
}
#let answers-section(target) = context {
  after-page-floats
  let found = query(target)
  assert(found.len() == 1, message: "answers-section(<sec:…>): no section")
  let it = found.first()
  let number = counter(heading).at(it.location()).at(1)
  let mark = place(hide(heading(
    level: 3,
    numbering: none,
    outlined: false,
    bookmarked: true,
    [§~#number. #it.body],
  )))
  if answer-sections.get() > 0 {
    block(width: 100%, above: 21pt, below: 22pt - 0.658em, sticky: true, {
      mark
      align(center, line(length: 50pt, stroke: 0.8pt))
    })
  } else { mark }
  answer-sections.update(n => n + 1)
}

// An empty paragraph keeps the chain of paragraphs: the next one is indented
// after a display, a list or a heading, too. It takes no room of its own. The
// style puts it at each blank line of the source (book-style.typ), so that a
// blank line after a display opens a new paragraph and text without one goes
// on with the sentence from the margin. The empty paragraph keeps the usual
// spacing, so that several of them in a row, around a figure or a mark that
// stands between paragraphs, still take no room.
#let new-paragraph = context {
  par(sym.zws)
  v(-par.spacing - measure(sym.zws).height)
}

// The indent of a paragraph, as printed: 6.2 mm.
#let paragraph-indent = 6.2mm

// The small type of the answers and of the notes: 9 pt on a 10 pt baseline
// (Libertinus Serif has a cap height of 0.658 em).
#let petit-size = 9pt
#let petit-leading = 10pt - 0.658 * petit-size
#let petit(body) = {
  set text(size: petit-size)
  set par(leading: petit-leading, spacing: petit-leading)
  body
}

// The theory before the problems of a section or between them, «Кривая …
// называется асимптотической, …», in the small type, as printed, its first
// paragraph indented: `#theory[…]`. Space parts it from the problems around
// it: the baselines step about 18.5 pt from the theory to a problem, 21.5 pt
// from the title of a section (pp. 9, 95, 137, 187), instead of 11 pt in the
// text; 16.5 pt from a problem to the theory as printed, 18.5 pt here with
// the space after a problem (statements.typ). A note to a group of
// problems, «В задачах 1.1–1.5: …», is in the type of the problems. The
// theory stays in the flow of the page, not in a block: Typst 0.15.1 fails
// to tag the PDF when the empty paragraph of a blank line falls at a page
// break inside a block.
#let theory(body) = {
  v(10pt, weak: true)
  petit[#new-paragraph#body]
  v(12pt, weak: true)
}

// The preface: a chapter-like opening without a number.
// An unnumbered piece on a new page, «ПРЕДИСЛОВИЕ», «СПИСОК ЛИТЕРАТУРЫ»:
// its title in bold capitals, `sink` below the top of the type area.
#let unnumbered-chapter(
  title,
  outlined: true,
  short: none,
  sink: 9mm,
) = {
  pagebreak(weak: true)
  v(sink)
  heading(
    level: 1,
    numbering: none,
    outlined: outlined,
    supplement: running(title, short),
    title,
  )
}

// Bold letters: upright `bf(N)`, italic `bi(x)`. A quoted string, `bf("II")`,
// is a row of letters close to the letter before it, «HII», as printed:
// Typst would set it apart as text.
#let bf(body) = {
  let letters = if type(body) == str { body } else {
    body.at("text", default: none)
  }
  if letters == none { return math.upright(math.bold(body)) }
  letters
    .clusters()
    .map(letter => math.upright(math.bold(symbol(letter))))
    .join()
}
#let bi(body) = math.italic(math.bold(body))
// The Russian names of functions and operators, upright as in the book:
// `tg x`, `arctg y`, `sh t`, `grad f`, `Int Y`.
#let tg = math.op("tg")
#let ctg = math.op("ctg")
#let arctg = math.op("arctg")
#let arcctg = math.op("arcctg")
#let sh = math.op("sh")
#let ch = math.op("ch")
#let th = math.op("th")
#let cth = math.op("cth")
#let grad = math.op("grad")
#let rot = math.op("rot")
#let rk = math.op("rk")
#let rank = math.op("rank")
#let Int = math.op("Int")
#let Im = math.op("Im")
#let Ker = math.op("Ker")
#let Re = math.op("Re")
#let Iso = math.upright("Iso")
#let sgrad = math.op("sgrad")
#let vol = math.op("vol")
#let spur = math.op("spur")
#let supp = math.op("supp")
#let col = math.op("col")
#let arcch = math.op("arcch")
#let div = math.op("div")
// The adjoint representations of a Lie group and of its Lie algebra.
#let Ad = math.op("Ad")
#let ad = math.op("ad")
// The Lusternik–Schnirelmann category.
#let Cat = math.op("Cat")
#let codim = math.op("codim")
#let diam = math.op("diam")
// The convex hull and the index of a singular point.
#let conv = math.op("conv")
#let ind = math.op("ind")
// The algebra of endomorphisms (matrices) `End(n, CC)`.
#let End = math.op("End")
// The names of the classical groups, italic as in the book (pp. 22, 97,
// 199): `GL(n, RR)`, `SO(3)`.
#let GL = math.italic("GL")
#let SL = math.italic("SL")
#let SO = math.italic("SO")
#let SU = math.italic("SU")
#let Sp = math.italic("Sp")
// Delimiters that grow with their contents, where the book prints them so
// (the style keeps delimiters at text size, as TeX does): `grow((1/n + x))`.
// A comma inside the delimiters needs no escape: `grow((a, b))`.
#let grow(..body) = math.lr(body.pos().join($,$), size: 100%)
// The bar of a substitution «F(x)|ₐᵇ», as tall as an integral, as printed
// (answers 3.19, 3.31): `ln|y| subst(y_1, y_2)`.
#let subst(lower, upper) = math.attach(
  math.lr(sym.bar.v, size: 2.1em),
  b: lower,
  t: upper,
)
// An empty atom: a sign at the start of a row of a broken display stays binary,
// `& nil + d`. It is hidden: a bare box would keep the space of the source
// beside it, as a word does.
#let empty-atom(class) = math.class(class, hide(box(width: 0pt)))
#let nil = empty-atom("normal")
// The differential d, italic as printed: `dd x`, `f(x) dd x`, `dd x dd y`,
// `(dd y)/(dd x)`, `dd^2 y`, `dd omega`, `dd (f dd x)`. As TeX's
// \mathop{}\!d: an empty large operator closed up to the letter by explicit
// spacing, so that a factor, a closing bracket, a number or another
// differential stands a thin space off the d, «f(x) dx», «dx dy», and the
// start of a formula, a numerator, an index or an opening bracket none; a
// sign, a relation, a comma and an integral keep their own space. The style
// keeps the d close to a sign that opens an expression, «−du dv», and puts an
// exponent on the letter, «d²y».
#let dd = empty-atom("large") + h(0pt) + $d$.body
// An ellipsis between factors stands a thin space off them, as printed and as
// TeX's \ldots between letters: «T_1 … T_p», «(z − z_1) … (z − z_n)»,
// `T_1 dotsm T_p`. The plain `dots` of a list stands close to its commas.
#let dotsm = [#math.thin#sym.dots.h#math.thin]

// A display broken over lines as the book breaks a long one, like TeX's
// \multline: the first line flush left, the last flush right, both at the
// margins, the lines between centred, as far apart as the rows of a display
// (8.30, answer 4.32): `#multline[$ … - \ - … $]`. A sign that starts a
// line, as the book repeats the sign that ends the line before, is spaced
// as a binary operator. The display stands as far from the text as the other
// displays (0.7 em, the style), and one of up to four lines stays whole.
// Brackets may span the line breaks, written plainly:
// `#multline[$ bf(r) = (… , \ … ) $]`. Typst makes such a pair one group
// around the break; the helper opens it, and a bracket left open at the end
// of a line or closed in a later line grows with the content of its own line
// only, as TeX's `\left( … \right.` and `\left. … \right)`; the style's rule
// for brackets decides the size.
// A head put before it, a number or a letter «а)» (prepend-heading,
// statements.typ), runs into its first line, as printed (answers 16.8, 19.17):
// the record ahead of the display carries the formula and the head.
#let multline(body, head: none) = [#metadata((
    kind: "multline",
    body: body,
    head: head,
  ))#context {
    let display = if body.func() == math.equation { body } else {
      body.children.find(it => it.func() == math.equation)
    }
    let breaks(it) = repr(it).contains("linebreak()")
    let parts(it) = if it.func() == [].func() { it.children } else { (it,) }
    // The formula as a flat list, opened up at every group that holds a
    // break; an index or exponent of such a group goes to its closing bracket.
    let flat(kids) = {
      let out = ()
      for kid in kids {
        if kid.func() == math.lr and breaks(kid.body) {
          out += flat(parts(kid.body))
        } else if (
          kid.func() == math.attach
            and kid.base.func() == math.lr
            and breaks(kid.base.body)
        ) {
          let inner = flat(parts(kid.base.body))
          let scripts = kid.fields()
          let _ = scripts.remove("base")
          out += inner.slice(0, -1)
          out.push(math.attach(inner.last(), ..scripts))
        } else {
          out.push(kid)
        }
      }
      out
    }
    let bracket(it) = {
      let it = if it.func() == math.attach { it.base } else { it }
      if not it.has("text") { none } else if it.text in ("(", "[", "{") {
        "open"
      } else if it.text in (")", "]", "}") { "close" } else { none }
    }
    // A row whose brackets are open at one end: the part from the start of
    // the row (after a continuing sign) to an unmatched closing bracket, and
    // the part from an unmatched opening bracket to the end, are groups of
    // their own, nested when several brackets are unmatched.
    let balance(row, from) = {
      let opened = ()
      let closed = ()
      for (j, kid) in row.enumerate() {
        let kind = bracket(kid)
        if kind == "open" { opened.push(j) } else if kind == "close" {
          if opened.len() > 0 { let _ = opened.pop() } else { closed.push(j) }
        }
      }
      let head = row.slice(0, from)
      let middle = row.slice(from)
      let shift = from
      if closed.len() > 0 {
        let group = []
        let done = from
        for c in closed {
          let closing = row.at(c)
          let scripts = (:)
          if closing.func() == math.attach {
            scripts = closing.fields()
            closing = scripts.remove("base")
          }
          group = math.lr(group + row.slice(done, c).sum(default: []) + closing)
          if scripts.len() > 0 { group = math.attach(group, ..scripts) }
          done = c + 1
        }
        head = head + (group,)
        middle = row.slice(done)
        shift = done
      }
      if opened.len() > 0 {
        let group = []
        let done = row.len()
        for o in opened.rev() {
          group = math.lr(row.slice(o, done).sum(default: []) + group)
          done = o
        }
        middle = row.slice(shift, done) + (group,)
      }
      head + middle
    }
    let rows = ((),)
    for kid in flat(parts(display.body)) {
      if kid.func() == linebreak { rows.push(()) } else if (
        kid.func() != $&$.body.func()
      ) {
        rows.at(-1).push(kid)
      }
    }
    let last = rows.len() - 1
    let gap = par.leading
    let sign(it) = (
      it.has("text") and it.text in ("+", "−", "±", "∓", "×", "⊗", "=")
    )
    block(width: 100%, above: 0.7em, below: 0.7em, breakable: last > 3, {
      for (i, row) in rows.enumerate() {
        let start = row.position(it => it.func() != [ ].func())
        let from = 0
        if i > 0 and start != none and sign(row.at(start)) {
          row.insert(start, nil)
          from = start + 2
        }
        row = balance(row, from)
        let where = if i == 0 { left } else if i == last { right } else {
          center
        }
        let line = math.equation(block: true, row.sum(default: []))
        block(width: 100%, above: gap, below: gap, if i == 0 and head != none {
          head + box(line)
        } else {
          show math.equation: set align(where)
          line
        })
      }
    })
  }]

// The rest of a formula in the line, too long for it, flush right in the
// next line, as the book sets it (answer 5.1 б), в)): `$… +$#rest[$+ …;$]`.
// A sign that starts the rest, as the book repeats the sign that ends the
// line, is spaced as a binary operator.
#let rest(body) = {
  let formula = if body.func() == math.equation { body } else {
    body.children.find(it => it.func() == math.equation)
  }
  linebreak()
  h(1fr)
  math.equation(block: false, nil + formula.body)
}

// The letters of a list «а) … б) …»: `#enum(numbering: letter-item)[…][…]`.
#let letter-item(..n) = text(
  style: "normal",
  "абвгдежзиклмнопрстуфхцчшщэюя".clusters().at(n.pos().last() - 1) + ")",
)

// Items «а) … б) …» set row by row in a table of `columns` columns at the
// indent of a paragraph, as the book sets short formulas side by side
// (problems 3.22, 3.23): `#letter-columns[$…$][$…$]…`; the letters from
// `start`. The items of a row are centred on each other, so that a short
// one stands level with a taller neighbour (a fraction), as in the book.
// An item written on its own lines, `[⏎ … ⏎]`, starts and ends with the
// space of the line break: it is dropped, so that the item stands after
// its letter as an item written in one line.
#let trim-spaces(body) = {
  if body.func() != [].func() { return body }
  let children = body.children
  let space = [ ].func()
  while children.len() > 0 and children.first().func() == space {
    children = children.slice(1)
  }
  while children.len() > 0 and children.last().func() == space {
    children = children.slice(0, -1)
  }
  children.join()
}

#let letter-columns(columns: 2, start: 1, ..items) = context block(
  width: 100%,
  above: par.spacing,
  below: par.spacing,
  pad(left: paragraph-indent, grid(
    columns: columns,
    align: horizon,
    column-gutter: 2.5em,
    row-gutter: par.leading,
    ..items
      .pos()
      .enumerate()
      .map(((i, it)) => [#letter-item(
          start + i,
        )~#trim-spaces(it)]),
  )),
)

// An upright insert in an italic statement.
#let roman(body) = text(style: "normal", body)

// A letterspaced word: «Д о к а з а т е л ь с т в о», «П о я с н е н и е».
#let spaced(body) = text(
  tracking: 0.2em,
  ligatures: false,
  hyphenate: false,
  body,
)

// The author of a preface at the right.
// The signature of a preface: the names in italic at the right, the place
// and the date at the left of the last line.
#let signature(name, place: none) = block(above: 2em, width: 100%, grid(
  columns: (1fr, auto),
  align: (left + bottom, right + bottom),
  if place != none { place }, emph(name),
))

// The frontispiece on a page of its own, without running head and folio:
// the picture centred, its caption in small type under it. The next part
// begins a new page.
#let frontispiece(picture, caption) = {
  pagebreak(weak: true)
  [#metadata("bare-page")<bare-page>]
  set par(first-line-indent: 0pt)
  v(4mm)
  align(center, picture)
  v(6.5mm)
  petit(caption)
}

// A note at the foot of the page under a short rule, in small type, not
// tied to a mark in the text: the comment of A. T. Fomenko under the preface
// to the second edition. It floats to the foot of the page where it stands
// in the source, so it goes before the text of that page. As printed (p. 7):
// the rule 40 % of the line, the baseline of the first line 10.5 pt under
// it; 8 pt type on 9 pt, a paragraph 13 pt below the one before it; every
// paragraph indented, the first too, as the paragraphs of the text.
#let foot-comment(body) = place(bottom, float: true, clearance: 1.2em, {
  set text(size: 8pt)
  set par(leading: 9pt - 0.658 * 8pt, spacing: 1em)
  line(length: 40%, stroke: 0.5pt)
  block(above: 10.5pt - 0.658 * 8pt, below: 0pt, {
    new-paragraph
    body
  })
})


