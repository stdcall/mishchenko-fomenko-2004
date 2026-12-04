#import "../main-defs.typ": source, spaced

#let front-page(body) = page(header: none, footer: none, {
  set par(first-line-indent: 0pt, justify: false)
  body
})

#let at(dx, dy, body) = place(top + left, dx: dx, dy: dy, body)

// The mark of the publisher, «ФМ» in a rounded frame, traced from the
// printed title page; `height` its height.
#let publisher-mark(height) = image(
  "/assets/publisher-mark.svg",
  height: height,
)

// Page 1: the title page. The authors and the title in a bold humanist sans,
// centred; under them «Под общей редакцией академика А. Т. Фоменко»; at the
// foot the mark of the publisher with «Москва / Физматлит / 2004» beside it.
// Places are those of the printed page, in millimetres from the top of the
// page.
#let title-page() = page(
  header: none,
  footer: none,
  margin: (x: 15.8mm, y: 0pt),
  {
    set par(first-line-indent: 0pt, justify: false, leading: 0.42em)
    source(1)
    at(0mm, 14mm, block(width: 100%, align(center, text(
      font: "Cuprum",
      weight: "bold",
      size: 17pt,
    )[А.~С.~Мищенко\ Ю.~П.~Соловьев\ А.~Т.~Фоменко])))
    at(0mm, 66mm, block(width: 100%, align(center, text(
      font: "Cuprum",
      weight: "bold",
      size: 24pt,
      tracking: 0.04em,
    )[СБОРНИК ЗАДАЧ\ ПО ДИФФЕРЕНЦИАЛЬНОЙ\ ГЕОМЕТРИИ И ТОПОЛОГИИ])))
    at(0mm, 119mm, block(width: 100%, align(center, text(size: 12pt)[
      Под~~общей~~редакцией\ академика~~А.~Т.~Фоменко
    ])))
    at(36mm, 172mm, grid(
      columns: 2,
      column-gutter: 2.5mm,
      align: horizon,
      publisher-mark(15mm),
      text(size: 11pt)[#spaced[Москва]\ Физматлит\ #spaced[2004]],
    ))
  },
)

// The EAN-13 symbol of the ISBN, drawn from its digits: the first digit
// selects the parity pattern of the left half; guard bars run longer.
#let ean13(digits) = {
  let l-codes = (
    "0001101",
    "0011001",
    "0010011",
    "0111101",
    "0100011",
    "0110001",
    "0101111",
    "0111011",
    "0110111",
    "0001011",
  )
  // R codes are the complements of L codes, G codes the R codes reversed.
  let r-code(d) = l-codes
    .at(d)
    .clusters()
    .map(b => if b == "0" { "1" } else { "0" })
    .join()
  let g-code(d) = r-code(d).rev()
  let parity = (
    "LLLLLL",
    "LLGLGG",
    "LLGGLG",
    "LLGGGL",
    "LGLLGG",
    "LGGLLG",
    "LGGGLL",
    "LGLGLG",
    "LGLGGL",
    "LGGLGL",
  )
  let d = digits.clusters().map(int)
  let total = range(12)
    .map(i => d.at(i) * if calc.odd(i) { 3 } else { 1 })
    .sum()
  assert(
    calc.rem(10 - calc.rem(total, 10), 10) == d.at(12),
    message: "EAN-13 check digit",
  )
  // (pattern, guard) pieces from left to right.
  let pieces = (("101", true),)
  for i in range(6) {
    let side = parity.at(d.at(0)).at(i)
    let digit = d.at(i + 1)
    pieces.push((
      if side == "L" { l-codes.at(digit) } else { g-code(digit) },
      false,
    ))
  }
  pieces.push(("01010", true))
  for i in range(6) { pieces.push((r-code(d.at(i + 7)), false)) }
  pieces.push(("101", true))
  let module = 0.33mm
  let height = 18mm
  let x = 0
  let bars = ()
  for (pattern, guard) in pieces {
    for bit in pattern.clusters() {
      if bit == "1" {
        bars.push(place(left + top, dx: 11 * module + x * module, rect(
          width: module,
          height: if guard { height + 1.6mm } else { height },
          fill: black,
          stroke: none,
        )))
      }
      x += 1
    }
  }
  let label(body, dx, width) = place(
    left + top,
    dx: dx,
    dy: height + 0.2mm,
    box(width: width, align(center, text(size: 7.5pt, body))),
  )
  box(width: (x + 18) * module, height: height + 3.6mm, {
    bars.join()
    place(left + top, dy: height + 0.2mm, text(size: 7.5pt, str(d.at(0))))
    label(d.slice(1, 7).map(str).join(), 14 * module, 42 * module)
    label(d.slice(7, 13).map(str).join(), 61 * module, 42 * module)
  })
}

// Page 2: the catalogue record, the reviewers, the annotation and the
// ISBN.
#let imprint-page() = front-page[
  #source(2)
  #set text(size: 10pt)
  #set par(leading: 0.42em, spacing: 0.5em)
  ББК~22.151\
  #h(1.2em)М~57\
  УДК~513
  #v(22mm)
  #spaced[Рецензенты]:\
  профессор _А.~Н.~Паршин_\
  профессор _И.~Х.~Сабитов_
  #v(10mm)
  #par(justify: true)[*МИЩЕНКО А.~С., СОЛОВЬЕВ Ю.~П., ФОМЕНКО А.~Т. Сборник
    задач по дифференциальной геометрии и топологии*: Учеб. пособие для вузов.~—
    2-е~изд., перераб. и доп.~— М.: Издательство физико-математической
    литературы, 2004.~— 412~с.~— ISBN 5-94052-078-2.]
  #v(1mm)
  #{
    set text(size: 9pt)
    set par(justify: true, first-line-indent: (amount: 6.2mm, all: true))
    [Сборник состоит из двух частей. Часть первая содержит задачи по
      дифференциальной геометрии. Во вторую часть включены задачи по топологии.
      Подавляющее большинство вошедших в сборник задач снабжены либо подробными
      решениями и указаниями, либо ответами. Многие задачи иллюстрированы.]
    parbreak()
    [Для студентов математических специальностей университетов. Сборник может
      быть использован преподавателями вузов.]
  }
  #v(1fr)
  #spaced[Ответственный редактор]#h(0.8em)Ф.~Ю.~ПОПЕЛЕНСКИЙ
  #v(1fr)
  #grid(
    columns: (1fr, auto),
    align: (left + bottom, left + bottom),
    [#ean13("9785940520788")\ ISBN 5-94052-078-2],
    [©~Физматлит, 2004\ ©~Коллектив авторов, 2004],
  )
  #v(4mm)
]

// The last page, 412: the imprint of the edition.
#let colophon-page() = page(
  header: none,
  footer: none,
  margin: (x: 15.8mm, y: 0pt),
  {
    set par(first-line-indent: 0pt, justify: false, leading: 0.42em)
    // The title runs a little beyond the type area, as printed.
    let centred(dy, size, body, spill: 0mm) = at(-spill, dy, block(
      width: 100% + 2 * spill,
      align(center, text(size: size, body)),
    ))
    source(412)
    centred(44mm, 9pt)[Учебное издание]
    centred(51mm, 14pt, emph[
      МИЩЕНКО Александр Сергеевич\
      СОЛОВЬЕВ Юрий Петрович\
      ФОМЕНКО Анатолий Тимофеевич
    ])
    centred(79mm, 13pt, spill: 9mm, strong[
      СБОРНИК ЗАДАЧ\
      ПО ДИФФЕРЕНЦИАЛЬНОЙ ГЕОМЕТРИИ И ТОПОЛОГИИ
    ])
    centred(115mm, 10pt)[
      Редактор _Л.~А.~Панюшкина_\
      Компьютерная графика _М.~В.~Ивановский_\
      Компьютерная верстка _Г.~М.~Красникова_
    ]
    centred(137mm, 10pt)[
      ИД №~01389 от 30.03.2000\
      Гигиеническое заключение №~77.99.10.953.Д.005466.07.03\
      от 25.07.2003
    ]
    centred(153mm, 10pt)[
      Подписано в печать 21.06.2004. Формат 60×90/16.\
      Бумага офсетная №~1. Печать офсетная.\
      Усл. печ. л. 25,75. Уч.-изд. л. 28,33.\
      Тираж 3000 экз. (1-й завод~— 1500 экз.)\
      Заказ №~149
    ]
    centred(177mm, 10pt)[
      Издательство Физико-математической литературы\
      119071 Москва В-71, Ленинский проспект, 15
    ]
    centred(190mm, 10pt)[
      Отпечатано с готовых диапозитивов\
      ГП «Облиздат»\
      248640 Калуга, пл. Старый торг, 5
    ]
  },
)
