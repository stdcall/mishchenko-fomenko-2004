// Statements, proofs, problems and figures of the book. Formulas are
// numbered by the style (book-style.typ) through numbered-display below.
#import "numbering.typ": (
  family-counter, label-prime, numbered-record, object-number, printed-number,
  record, record-number,
)
#import "main-defs.typ": (
  after-page-floats, multline, new-paragraph, page-floats, paragraph-indent,
  petit, spaced,
)
#let sequence = [].func()
// The record of a display broken over lines (multline, main-defs.typ) that
// opens `body`, followed by the display itself; none if `body` opens
// otherwise.
#let multline-record(body) = {
  let parts = if body.func() == sequence { body.children } else { (body,) }
  let lead = parts.find(it => it.func() not in ([ ].func(), parbreak))
  if lead == none { return none }
  if lead.func() == sequence { return multline-record(lead) }
  if (
    lead.func() == metadata
      and type(lead.value) == dictionary
      and lead.value.at("kind", default: none) == "multline"
  ) { lead.value }
}
// The display broken over lines with `head` before its own head, in its
// first line.
#let headed-multline(record, head) = multline(
  record.body,
  head: if record.head == none { head } else { head + record.head },
)
#let join-pieces(pieces) = sequence(
  pieces
    .map(it => if it.func() == sequence and not it.has("label") {
      it.children
    } else { (it,) })
    .flatten(),
)
#let keep-label(original, rebuilt) = {
  if original.has("label") [#rebuilt#original.label] else { rebuilt }
}

// A statement that opens with a list keeps its first item on the line of the
// head, «Теорема 3. 1) … », the other items below it: the first item becomes
// the opening paragraph and the list goes on from the second.
#let lift-first-item(body) = {
  let parts = if body.func() == sequence { body.children } else { (body,) }
  let skip = (it => it.func() in ([ ].func(), parbreak))
  let first = parts.position(it => not skip(it))
  if first == none { return body }
  let lead = parts.at(first)
  let (pattern, items, after, fields) = if lead.func() == enum.item {
    let end = first
    while (
      end < parts.len()
        and (parts.at(end).func() == enum.item or skip(parts.at(end)))
    ) { end += 1 }
    (
      auto,
      parts.slice(first, end).filter(it => it.func() == enum.item),
      parts.slice(end),
      (:),
    )
  } else if lead.func() == enum {
    let fields = lead.fields()
    let children = fields.remove("children")
    (
      fields.at("numbering", default: auto),
      children,
      parts.slice(first + 1),
      fields,
    )
  } else { return body }
  if items.len() == 0 { return body }
  let start = fields.at("start", default: 1)
  let label = context {
    let shown = if pattern == auto { enum.numbering } else { pattern }
    if type(shown) == str {
      text(style: "normal", numbering(shown, start))
    } else { numbering(shown, start) }
  }
  let rest = items.slice(1).map(it => it.body)
  let list = if rest.len() > 0 {
    let options = fields
    let _ = options.remove("start", default: none)
    enum(..options, start: start + 1, ..rest)
  }
  let opening = items.first().body
  let record = multline-record(opening)
  join-pieces((
    ..parts.slice(0, first),
    if record != none { headed-multline(record, [#label ]) } else {
      [#label #opening]
    },
    ..if list != none { (list,) } else { () },
    ..after,
  ))
}

// The opening paragraph of a problem, an answer, a statement or an item that
// leads in one line to a display or a list, «8.2. Пусть», «22.10. Доказать
// следующие утверждения:», stays with them, as a heading does: it does not
// stand alone at the foot of a page with its display on the next one. A
// longer opening keeps its lines by the rules against orphans and widows;
// its last line may end a page, as other paragraphs do.
#let leads-on(it) = (
  it.func() in (enum, list, terms, table, grid, block)
    or (it.func() == math.equation and it.block)
    or (
      it.func() == metadata
        and type(it.value) == dictionary
        and it.value.at("kind", default: none) == "multline"
    )
)
// Whether the display after it follows a kept opening: then the opening
// needs only the first line of a breakable display on its page, not the
// first two (book-style.typ).
#let after-opening = state("after-opening", false)
// A new paragraph, a line break or a float ends the opening before it.
#let ends-opening(it) = (
  it.func() in (parbreak, linebreak)
    or leads-on(it)
    or (
      it.has("label")
        and (str(it.label).starts-with("fig:") or it.label == <float-group>)
    )
)
// The opening `body` is `words` after its head, a number or a letter at the
// indent: the words are measured without it, as the head records its place.
#let kept-opening(body, words) = context {
  let line = page.width - page.margin.left - page.margin.right
  let room = line - paragraph-indent - 4em.to-absolute()
  if measure(words).width > room { return body }
  block(
    width: 100%,
    sticky: true,
    breakable: false,
    above: par.spacing,
    below: par.spacing,
    body,
  )
}

// Put `head` at the start of the first paragraph of `body`.
#let prepend-heading(body, head) = {
  if (
    body.func() in (table, grid, figure, list, enum, terms)
      or (
        body.func() == math.equation and body.block
      )
  ) {
    // The head stays with the formula, table or list that follows it.
    block(sticky: true, par(head)) + body
  } else if body.func() == block {
    let fields = body.fields()
    let inner = fields.remove("body")
    block(prepend-heading(inner, head), ..fields)
  } else if body.func() == sequence and body.children.len() > 0 {
    let children = body.children
    let first = children.position(it => (
      it.func()
        not in (
          [ ].func(),
          parbreak,
        )
    ))
    let record = if first != none { multline-record(children.at(first)) }
    if first == none { join-pieces((head, body)) } else if (
      record != none and children.at(first).func() == metadata
    ) {
      // The record and the display after it give way to the display with
      // the head in its first line.
      keep-label(body, join-pieces((
        ..children.slice(0, first),
        headed-multline(record, head),
        ..children.slice(first + 2),
      )))
    } else {
      let opening = children.at(first)
      let rest = children.slice(first + 1)
      let end = rest.position(ends-opening)
      if (
        end != none
          and leads-on(rest.at(end))
          and not leads-on(opening)
          and opening.func() != sequence
      ) {
        keep-label(body, join-pieces((
          ..children.slice(0, first),
          kept-opening(
            join-pieces((prepend-heading(opening, head), ..rest.slice(0, end))),
            join-pieces((opening, ..rest.slice(0, end))),
          ),
          after-opening.update(true),
          rest.at(end),
          after-opening.update(false),
          ..rest.slice(end + 1),
        )))
      } else {
        keep-label(body, join-pieces((
          ..children.slice(0, first),
          prepend-heading(opening, head),
          ..rest,
        )))
      }
    }
  } else { head + body }
}

// The end of a proof, «□», at the end of its last line, a space at least after
// the last word; on a line of its own at the right if the line is full.
#let qed-sign = $square.stroked$
#let qed-mark = [ #box(width: 0pt)#h(1fr)#sym.wj#box(qed-sign)]

// Put `ending` after the last word or formula of `body`.
#let append-ending(body, ending) = {
  if body.func() == math.equation and body.block {
    // The mark stands at the right margin, on the line of the display, as
    // printed; the display keeps its label and its number.
    block(width: 100%, {
      pad(right: 1.5em, body)
      place(bottom + right, qed-sign)
    })
  } else if body.func() in (block, box) {
    let fields = body.fields()
    let inner = fields.remove("body")
    body.func()(append-ending(inner, ending), ..fields)
  } else if body.func() == sequence and body.children.len() > 0 {
    let children = body.children
    let last = children
      .rev()
      .position(it => it.func() not in ([ ].func(), parbreak))
    if last == none { join-pieces((body, ending)) } else {
      let index = children.len() - last - 1
      keep-label(body, join-pieces((
        ..children.slice(0, index),
        append-ending(children.at(index), ending),
        ..children.slice(index + 1),
      )))
    }
  } else { body + ending }
}

// A statement and a proof stand apart from the text with half a line above
// and below them, as printed; the space is weak and collapses with that of a
// neighbour. The head opens the first line at the margin, the next paragraphs
// of the statement are indented. The text after it without a blank line goes
// on from the margin, as after a display.
#let statement-space = 0.5em
#let statement-block(body, space: statement-space, after: auto) = context {
  let after = if after == auto { space } else { after }
  let source = repr(body)
  if source.contains("footnote") or source.contains("editorial-note") {
    // A line with a note mark goes to the next page together with its note
    // only in the flow of the page.
    block(width: 100%, above: par.spacing + space, below: 0pt)
    body
    block(width: 100%, above: par.spacing + after, below: 0pt)
  } else {
    block(
      width: 100%,
      breakable: true,
      above: par.spacing + space,
      below: par.spacing + after,
      body,
    )
  }
}

// An italic statement: also the words inside its formulas («где», «и») are
// italic, as printed; they take the text face.
#let italic-body(body) = {
  show math.equation: it => {
    show regex("\p{Cyrillic}+"): t => context if text.style == "italic" {
      text(font: "Libertinus Serif", style: "italic", t)
    } else { t }
    it
  }
  text(style: "italic", body)
}

// The label a reference names:  gives <def:name>. A variant
// names its base by a reference, so that the editor goes to the base.
#let reference-target(body) = {
  if body.func() == ref { return body.target }
  let found = body.children.find(it => it.func() == ref)
  assert(found != none, message: "prime: [@def:name] expected")
  found.target
}

// «Теорема 1.» in bold italic and the statement in italic, «Определение 2.»
// in bold italic and its text upright. `numbered: false` for the only
// statement of its kind in a section, «Лемма.»; `prime: [@def:name]` for a
// variant that carries the number of `name` with a prime, «Определение 2′»;
// `number:` a number given by the book where it breaks the series; `title`: a
// name after the number; `word`: the head in place of the kind.
#let statement(
  kind,
  family,
  body,
  numbered: true,
  number: none,
  prime: none,
  title: none,
  word: none,
  italic: true,
) = {
  let primed = if prime != none { (base: reference-target(prime), mark: "′") }
  let steps = numbered and number == none and primed == none
  if steps { family-counter(family).step() }
  let head = {
    if numbered {
      record(family, prime: primed, fixed: number)
    } else {
      [#metadata((kind: "numbered", family: family, number: none))<numbered>]
    }
    let shown = if word == none { kind } else { word }
    text(weight: "bold", style: "italic", {
      shown
      if numbered {
        [ ]
        context object-number(
          family,
          here(),
          prime: primed,
          fixed: number,
        ).last()
      }
      if title != none [ #text(weight: "regular", style: "normal")[(#title)]]
      [.]
    })
    [ ]
  }
  body = lift-first-item(body)
  if italic { body = italic-body(body) }
  statement-block(prepend-heading(body, head))
}
#let theorem(body, ..args) = statement("Теорема", "th", body, ..args)
#let lemma(body, ..args) = statement("Лемма", "lem", body, ..args)
#let proposition(body, ..args) = statement("Предложение", "prop", body, ..args)
#let assertion(body, ..args) = statement("Утверждение", "stmt", body, ..args)
#let corollary(body, ..args) = statement("Следствие", "cor", body, ..args)
#let definition(body, ..args) = statement(
  "Определение",
  "def",
  body,
  italic: false,
  ..args,
)

// A head in small capitals with a little letterspacing, «ПРИМЕР 7.»,
// «ЗАМЕЧАНИЕ.», «ЗАДАЧА.», and the text upright. The text face has no
// Cyrillic small capitals: the capitals after the first are set smaller.
#let caps-word(word) = {
  let letters = word.clusters()
  text(tracking: 0.05em)[#letters.first()#text(size: 0.8em, upper(
      letters.slice(1).join(),
    ))]
}
#let caps-statement(word, family, body, numbered: true, punct: ".") = {
  if numbered { family-counter(family).step() }
  let head = {
    if numbered { record(family) } else {
      [#metadata((kind: "numbered", family: family, number: none))<numbered>]
    }
    caps-word(word)
    if numbered {
      [ ]
      context family-counter(family).get().first()
    }
    [#punct ]
  }
  statement-block(prepend-heading(lift-first-item(body), head))
}
// «ПРИМЕР 7.», numbered in the section: `#example[…] <exm:name>`;
// `numbered: false` for the only example of a section.
#let example(body, numbered: true) = caps-statement(
  "Пример",
  "exm",
  body,
  numbered: numbered,
)
// «ЗАМЕЧАНИЕ.», unnumbered.
#let remark(body, numbered: false) = caps-statement(
  "Замечание",
  "rem",
  body,
  numbered: numbered,
)
// «ЗАДАЧА.» in the text of a section (not a problem of the list after it);
// `punct: ":"` where the book prints «ЗАДАЧА:».
#let task(body, numbered: false, punct: ".") = caps-statement(
  "Задача",
  "task",
  body,
  numbered: numbered,
  punct: punct,
)

// A run-in head in letterspaced type, «У п р а ж н е н и е.», «П о я с н е н
// и е.»: the word and its period, then the text of the paragraph.
// `punct`: the sign after the word where the book prints another,
// «В о п р о с:».
#let run-in(word, punct: ".") = [#spaced(word)#punct ]
// «У п р а ж н е н и е.» in the text of a section.
#let exercise(body, numbered: false, punct: ".") = {
  if numbered { family-counter("ex").step() }
  let head = {
    if numbered { record("ex") } else {
      [#metadata((kind: "numbered", family: "ex", number: none))<numbered>]
    }
    spaced[Упражнение]
    if numbered { context [ #family-counter("ex").get().first()] }
    [#punct ]
  }
  statement-block(prepend-heading(body, head))
}

// «Д о к а з а т е л ь с т в о.» and the proof, closed by «□». `of` names what
// is proved: `#proof(of: [теоремы~@th:name])[…]`; `head: none` for a proof the
// book opens without a head; `qed: false` where the book prints no end mark.
// A proof without a head either opens with the word in its sentence,
// «#spaced[Доказательство] леммы следует …», and stands apart like any
// proof, or goes on with a proof interrupted by a lemma: then its text runs
// on as ordinary paragraphs, as printed.
#let opens-with-head(body) = {
  let parts = if body.func() == sequence { body.children } else { (body,) }
  let first = parts.find(it => (
    it.func() not in ([ ].func(), parbreak, metadata)
  ))
  first != none and repr(first).contains("Доказательство")
}
#let proof(body, of: none, head: [Доказательство], qed: true) = {
  if qed { body = append-ending(body, qed-mark) }
  if head == none and not opens-with-head(body) { return body }
  let start = if head == none { [] } else {
    // Only the word is letterspaced: «Д о к а з а т е л ь с т в о
    // теоремы 1.»
    spaced(head)
    if of != none [ #of]
    [. ]
  }
  statement-block(prepend-heading(body, start), after: if qed {
    statement-space
  } else { 0pt })
}

// The places that a problem and its answer link to, for the check of the
// PDF (scripts/check_links.py): the head of every problem, «1.1.», and every
// number of an answer.
#let hint-link(from, number, target) = metadata((
  kind: "hint-link",
  from: from,
  number: number,
  position: here().position(),
  target-position: if target != none { target.position() },
))

// The labels named by references in a piece of content.
#let references-in(body) = {
  if body.func() == ref { return (body.target,) }
  if body.has("children") { return body.children.map(references-in).flatten() }
  if body.has("body") { return references-in(body.body) }
  ()
}

// The text of a problem or an answer goes in a block that may break across
// pages, and a figure in it between blocks of the text: a float in a block
// floats within the block, and one that does not fit on the page breaks the
// block there and leaves the rest of the page empty (7.66; the `scope` of a
// float does not take it out). The blocks part as the paragraphs do.
#let is-float(it) = (
  it.has("label")
    and (str(it.label).starts-with("fig:") or it.label == <float-group>)
)
#let text-blocks(body, above: 0pt, below: 0pt) = {
  let parts = if body.func() == sequence { body.children } else { (body,) }
  if not parts.any(is-float) {
    return block(
      width: 100%,
      breakable: true,
      above: above,
      below: below,
      body,
    )
  }
  let blank(it) = it.func() in ([ ].func(), parbreak)
  // The text before, between and after the floats; a piece keeps the blank
  // line it opens with, so that its first paragraph is indented.
  let pieces = ((),)
  for part in parts {
    if is-float(part) {
      pieces.push(part)
      pieces.push(())
    } else { pieces.last().push(part) }
  }
  pieces = pieces.map(piece => if type(piece) != array { piece } else {
    while piece.len() > 0 and blank(piece.last()) {
      piece = piece.slice(0, -1)
    }
    if piece.len() > 0 { piece }
  })
  let texts = pieces
    .enumerate()
    .filter(((i, piece)) => type(piece) == array)
    .map(((i, piece)) => i)
  for (i, piece) in pieces.enumerate() {
    if type(piece) == array {
      block(
        width: 100%,
        breakable: true,
        above: if i == texts.first() { above } else { par.spacing },
        below: if i == texts.last() { below } else { par.spacing },
        sequence(piece),
      )
    } else if piece != none { piece }
  }
}

// A problem of a section: «1.1.» in bold at the indent of a paragraph, the
// text in the type of the book, its next paragraphs indented:
// `#problem[…] <pr:slug>`; `@pr:slug` prints «1.1». The number of a problem
// with an answer links to the answer. A little space after each problem sets
// the problems apart (the book has none: its baselines step 11 pt from one
// problem to the next). It goes below a problem, not above: a note «В задачах
// 1.6–1.12: …» stays with its problems, and a problem at the head of a page
// keeps its first line on the first line of the page (the empty paragraph of
// the blank line before it goes there too, and the space above would stay).
// The paragraphs of a problem keep the step of the text.
#let problem-space = 2.5pt
#let problem(body) = {
  family-counter("pr").step()
  // The indent goes before the context, so that `here()` is the place of
  // the number.
  let head = (
    h(paragraph-indent)
      + context {
        record("pr")
        let number = (
          counter(heading).get().at(1, default: 0),
          family-counter("pr").get().first(),
        )
        let found = query(metadata.where(value: (
          kind: "answer",
          number: number,
        )))
        let target = if found.len() > 0 { found.first().location() }
        hint-link("problem", number, target)
        let shown = strong[#printed-number(number).]
        if target == none { shown } else { link(target, shown) }
        [ ]
      }
  )
  after-page-floats
  context text-blocks(
    // A text that opens with a list keeps its first item on the line of the
    // number, as printed: «18.6. а) …».
    prepend-heading(lift-first-item(body), head),
    above: par.spacing,
    below: par.spacing + problem-space,
  )
}

// The answer to a problem names it by a native reference,
// `#answer[@pr:slug][…] <ans:slug>`; a joint answer names several,
// `#answer([@pr:a], [@pr:b])[…]`. It prints the numbers of its problems in
// bold at the margin, each a link back to its problem: «1.1.», «4.3, 4.4.».
// The answers are set in the small type of the book.
#let answer(..arguments) = {
  let parts = arguments.pos()
  assert(
    parts.len() >= 2 and arguments.named().len() == 0,
    message: "#answer[@pr:slug][…]: the problem by reference, then the text",
  )
  let targets = parts.slice(0, -1).map(references-in).flatten()
  assert(
    targets.len() > 0 and targets.all(t => str(t).starts-with("pr:")),
    message: "An answer names its problems by references, #answer[@pr:…]",
  )
  let body = parts.last()
  // A place recorded at the very start of a paragraph is the top of the
  // paragraph; after an empty space it is the place of the number in its
  // line.
  let head = (
    h(0pt)
      + context {
        let found = targets.map(target => numbered-record(target))
        let numbers = found.map(it => if it == none { none } else {
          record-number(it)
        })
        [#metadata((
          kind: "numbered",
          family: "ans",
          number: numbers.first(),
        ))<numbered>]
        for number in numbers.filter(n => n != none) {
          metadata((kind: "answer", number: number))
        }
        let shown = found
          .zip(numbers)
          .map(((problem, number)) => {
            if problem == none { return [?] }
            let printed = printed-number(number)
            // Each number leads back to its problem.
            context {
              hint-link("answer", number, problem.location())
              link(problem.location(), strong(printed))
            }
          })
          .join(strong[, ])
        shown
        strong[. ]
      }
  )
  after-page-floats
  context text-blocks(
    // A text that opens with a list keeps its first item on the line of the
    // number, as printed: «18.6. а) …».
    prepend-heading(lift-first-item(body), head),
    above: par.spacing,
    below: par.spacing,
  )
}

// «У к а з а н и е.», «Р е ш е н и е.» letterspaced at the head of their
// text, as printed: `#run-in[Указание]`.

// A display with a label <eq:…> takes its number «(3)» at the right margin;
// <eq:name-prime> shares the number of <eq:name> with a prime.
#let numbered-display(it) = {
  let prime = label-prime(str(it.label))
  math.equation(
    block: true,
    numbering: _ => context {
      let own = if prime == none {
        str(family-counter("eq").get().first())
      } else {
        let base = query(selector(<numbered>).within(prime.base)).filter(
          it => it.value.family == "eq",
        )
        if base.len() == 1 {
          str(base.first().value.number.last()) + prime.mark
        } else { "?" }
      }
      text(style: "normal")[(#own)]
    },
    [#metadata((kind: "book-display"))#if prime == none {
        family-counter("eq").step()
      }#record("eq", prime: prime)#it.body],
  )
}

// A display with a symbolic number, «(A)», «(Г)»: a string or a formula;
// `@eq:…` prints the same: `#symbolic-display("A", $…$) <eq:euler>`.
#let symbolic-display(symbol, body) = math.equation(
  block: true,
  // The symbol of a system stands at the middle of its lines, as printed.
  number-align: end + horizon,
  numbering: _ => text(style: "normal")[(#symbol)],
  [#metadata((kind: "book-display"))#metadata((
      kind: "numbered",
      family: "eq",
      number: ("symbol",),
      symbol: symbol,
    ))<numbered>#body.body],
)

// Figures: `#fig(drawing) <fig:name>` with the caption «Рис. 3» under it, or
// `#fig(drawing, caption: [Сечение поверхности Бельтрами])` with words after
// the number. Figures float to the top or the bottom of a page near their
// place; `#figures[#fig(…) <fig:a> #fig(…) <fig:b>]` sets several side by
// side as one float. The number is recorded inside the figure, so references
// lead to the drawing itself. `number:` keeps a number the book prints out of
// its series.
#let figure-caption(number, caption) = {
  set par(first-line-indent: 0pt, justify: false)
  text(size: 8.5pt)[Рис.~#number#if caption != none [. #caption]]
}

// A float goes to the foot of the page that opens a chapter, never above the
// chapter's title or above a section heading on its page; in a row of figures
// (`#figures`) it does not float. `key`, the number of the (first) figure,
// finds where the float was put (a `float-placed` record in it).
#let float-placement(need: 0pt, key: none) = {
  let current = figure.placement
  // The place of the float in the text, not where it is put.
  let anchors = query(selector(<float-anchor>).before(here()))
  let at = if anchors.len() > 0 { anchors.last().location().position() } else {
    here().position()
  }
  let opening = query(heading.where(level: 1)).any(it => (
    it.location().page() == at.page
  ))
  // Never above the title of a part or of the answers: at the foot of the
  // page, or at the foot of the next one if it does not fit there.
  if opening and current != none { return bottom }
  let after-heading = query(heading.where(level: 2)).any(it => {
    let position = it.location().position()
    position.page == at.page and position.y < at.y
  })
  // A float that would not fit below its place goes to the top of the next
  // page, in order, rather than to its foot under the next section. The
  // floats placed before it on that page take their room first.
  let taken = anchors
    .slice(0, calc.max(anchors.len() - 1, 0))
    .filter(a => a.location().page() == at.page and a.value != none)
    .map(a => a.value)
    .sum(default: 0pt)
  let room = page.height - 19mm - at.y - taken
  // One that went to the next page all the same goes to its top, in order
  // with the floats after it, not to its foot below them (Рис. 15–18).
  let placed = query(metadata.where(value: (kind: "float-placed", key: key)))
  let away = placed.len() > 0 and placed.first().location().page() != at.page
  if current == none { none } else if (
    after-heading and not away and need.to-absolute() < room
  ) {
    bottom
  } else { current }
}
// A float that takes nine tenths of the type area or more fills a page; it
// counts towards a run of such floats (after-page-floats, main-defs.typ). In
// context.
#let count-page-float(need) = {
  let area = page.height - page.margin.top - page.margin.bottom
  if need > 0.9 * area { page-floats.update(n => n + 1) }
}
#let fig(body, caption: none, number: none) = context {
  // The room the float takes, recorded at its place in the text.
  let need = (measure(body).height + 3em).to-absolute()
  [#metadata(need)<float-anchor>]
  let key = if number == none { family-counter("fig").get().first() + 1 } else {
    number
  }
  // In a row of figures (no placement of its own) a figure keeps its width.
  let width = if figure.placement == none { auto } else { 100% }
  context figure(
    placement: float-placement(need: need, key: key),
    {
      [#metadata((kind: "float-placed", key: key))]
      if number == none { family-counter("fig").step() }
      record("fig", fixed: number)
      block(width: width, align(center, body))
      v(0.5em, weak: true)
      // In a block of its own: the caption is not a paragraph of the text.
      block(width: width, align(center, context figure-caption(
        if number == none { family-counter("fig").get().first() } else {
          number
        },
        caption,
      )))
    },
    kind: "book-figure",
    supplement: none,
    numbering: none,
    outlined: false,
  )
  // A figure of a row is counted with its row.
  if figure.placement != none { count-page-float(need) }
}
// `#figures(stack: true)[…]` sets them one above another, each centred, as
// one float: figures the book prints together under a paragraph (Рис. 83 and
// 84) that would otherwise float apart, with text between them. A gap of
// 1.5 em puts a figure as far below the caption above it as two floats are
// apart, and as printed.
#let figures(body, gap: 1.5em, stack: false) = {
  let items = (
    if body.func() == sequence { body.children } else { (body,) }
  ).filter(it => it.func() not in ([ ].func(), parbreak, linebreak))
  // The label marks the group as a float for text-blocks.
  let group = context {
    let need = (
      measure(grid(row-gutter: if stack { gap } else { 0pt }, ..items)).height
        + 1.2em
    ).to-absolute()
    [#metadata(need)<float-anchor>]
    count-page-float(need)
    // The first figure of the row records where the row was put.
    let key = family-counter("fig").get().first() + 1
    context place(
      float-placement(need: need, key: key),
      float: true,
      clearance: 1.2em,
      {
        set figure(placement: none)
        // Each figure at its own width, the row centred, as in the book.
        block(width: 100%, align(center, if stack {
          grid(row-gutter: gap, align: center, ..items)
        } else {
          grid(
            columns: (auto,) * items.len(),
            column-gutter: gap,
            align: center + bottom,
            ..items
          )
        }))
      },
    )
  }
  [#group<float-group>]
}
