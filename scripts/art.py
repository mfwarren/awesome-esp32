"""Small original vector illustrations. Coordinates use a 360 × 174 canvas."""

INK = "#152038"
WHITE = "#fffef8"
BLUE = "#3466ef"
YELLOW = "#ffcb43"
PINK = "#ff8369"
MINT = "#48d8bd"
SKY = "#a0ddff"


def rect(x, y, w, h, c, r=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'


def dot(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def path(d, c="none"):
    return f'<path d="{d}" fill="{c}"/>'


def group(s, t):
    return f'<g transform="{t}">{s}</g>'


def repeat(n, fn):
    return "".join(fn(i) for i in range(n))


def rays(x, y):
    a = repeat(
        3,
        lambda i: path(
            f"M{11 + 9 * i} -{12 + 8 * i}Q{21 + 15 * i} 0 {11 + 9 * i} {12 + 8 * i}"
        ),
    )
    return group(a + group(a, "scale(-1 1)"), f"translate({x} {y})")


def face(x, y):
    return group(
        dot(-12, -2, 3, INK) + dot(12, -2, 3, INK) + path("M-5 5q5 7 10 0"),
        f"translate({x} {y})",
    )


def draw(a):
    bg, accent = {
        "sense": ("#d4e5ff", BLUE),
        "tower": ("#ffe0c7", "#fb7338"),
        "pet": ("#dbd3ff", "#9173fb"),
        "water": ("#baf3ec", BLUE),
        "rover": ("#ffedb7", YELLOW),
        "radar": ("#d3f1cb", MINT),
        "camera": ("#c9e4ff", BLUE),
        "bot": ("#eadbff", "#ad81ff"),
        "poem": ("#fbebbe", YELLOW),
        "led": ("#ffdadf", PINK),
        "drone": ("#cee3ff", BLUE),
        "radio": ("#c7f1dd", MINT),
        "home": ("#d7efff", BLUE),
        "code": ("#dee1ff", BLUE),
        "mic": ("#ffdcd4", PINK),
        "game": ("#dbd3ff", "#a48af9"),
        "tv": ("#fff0ba", YELLOW),
        "keys": ("#ffdaca", PINK),
        "scope": ("#c8f4ef", MINT),
    }[a]
    s = ""
    if a == "sense":
        s = (
            rect(92, 80, 5, 43, WHITE)
            + rect(124, 80, 5, 43, WHITE)
            + rect(82, 112, 60, 23, BLUE, 6)
            + rect(82, 108, 60, 19, WHITE, 6)
        )
        s += dot(93, 117, 2, MINT) + path("M103 118h4m6 0h4")
        for i in range(3):
            s += path(
                f"M{95 - 10 * i} {80 - 9 * i}q{17 + i * 10} {-15 - i * 8} {34 + 20 * i} 0"
            )
        s += dot(112, 88, 4, BLUE)
        s += (
            path("M175 38l12 -6v100l-12 6z", INK)
            + rect(163, 38, 13, 100, WHITE, 1)
            + path("M163 54h12m-12 17h12m-12 17h12m-12 17h12m-12 17h12")
        )
        s += (
            '<g stroke="#3466ef">'
            + path(
                "M143 84q10 12 0 24M151 77q16 18 0 37M195 69q20 23 0 50M203 61q26 30 0 63"
            )
            + "</g>"
        )
        s += dot(245, 51, 12, WHITE) + path(
            "M238 69Q245 63 252 69L267 89Q271 97 264 98L251 87L251 99L269 125Q273 135 261 135L243 112L231 133Q218 139 221 126L234 99L234 86L225 99Q214 101 219 90Z",
            BLUE,
        )
        s += (
            '<g stroke="#3466ef">'
            + path("M217 53V36h14m30 0h15v17m-59 74v14h14m30 0h15v-14")
            + "</g>"
        )
    elif a == "tower":
        s = path("M150 137L176 51H184L210 137H199L180 76L161 137Z", WHITE) + path(
            "M159 108L200 135M161 135L196 108L170 87H190L164 108Z"
        )
        s += (
            rect(158, 81, 44, 7, accent)
            + rect(151, 105, 58, 7, WHITE)
            + path("M180 38v25")
            + rays(180, 45)
            + dot(180, 45, 7, accent)
        )
        s += path("M100 136h162M114 136v-15h19v15m93 0v-22h13v22", WHITE)
        s += (
            rect(230, 82, 43, 28, INK, 5)
            + rect(227, 79, 43, 28, WHITE, 5)
            + '<text x="248" y="100" stroke="none" text-anchor="middle" font-family="monospace" font-size="20" font-weight="bold" fill="#152038">4G</text>'
        )
        s += (
            rect(97, 87, 6, 11, accent, 1)
            + rect(108, 80, 6, 18, accent, 1)
            + rect(119, 71, 6, 27, accent, 1)
            + rect(130, 62, 6, 36, accent, 1)
        )
    elif a == "pet":
        s = (
            rect(153, 13, 54, 150, accent, 10)
            + rect(159, 13, 42, 150, "none", 9)
            + rect(173, 145, 14, 5, INK)
        )
        s += (
            rect(216, 72, 14, 24, YELLOW, 5)
            + rect(137, 43, 86, 96, INK, 22)
            + rect(134, 38, 86, 96, WHITE, 22)
            + rect(143, 47, 68, 76, "#b1f2e2", 15)
        )
        s += path(
            "M154 95V75H160V66H167V72H186V66H193V75H199V95H193V102H160V95Z", accent
        )
        s += face(177, 86) + path("M160 113h11m5 0h4m6 0h8")
        s = (
            group(s, "rotate(12 180 87)")
            + path("M98 54C77 36 102 27 105 41C113 24 130 40 105 61Z", PINK)
            + path("M255 105C240 91 256 84 261 94C267 82 280 94 261 111Z", PINK)
        )
    elif a == "rover":
        s = (
            rect(107, 102, 148, 38, INK, 19)
            + rect(111, 103, 139, 31, WHITE, 15)
            + repeat(
                5,
                lambda i: (
                    dot(127 + 27 * i, 119, 10, accent) + dot(127 + 27 * i, 119, 3, INK)
                ),
            )
        )
        s += (
            path("M123 102V81L143 71H216L238 90V102Z", accent)
            + path("M139 70L121 41M145 91h12m7 0h12m7 0h12")
            + rect(155, 41, 59, 40, WHITE, 8)
            + dot(195, 61, 13, BLUE)
            + dot(198, 58, 4, WHITE)
            + dot(165, 52, 3, PINK)
            + path("M224 46l14 -9m-12 19h20m-22 9l14 7")
        )
    elif a == "radar":
        s = (
            dot(180, 91, 57, INK)
            + dot(180, 86, 57, WHITE)
            + dot(180, 86, 49, "#12786f")
            + path("M180 86V37A49 49 0 0 1 223 63Z", MINT)
        )
        s += (
            '<g stroke="#82efd5" stroke-width="1.3">'
            + dot(180, 86, 32, "none")
            + dot(180, 86, 16, "none")
            + path("M180 39v94m-47 -47h94")
            + "</g>"
        )
        s += dot(158, 110, 4, YELLOW) + path(
            "M189 67l13 -8 -1 -16 5 -3 7 14 12 -5q9 1 0 7l-12 6 -2 15 -5 2 -4 -13 -10 5Z",
            WHITE,
        )
    elif a == "drone":
        s = (
            path("M120 45L240 127M240 45L120 127")
            + rect(156, 62, 48, 48, accent, 12)
            + dot(180, 86, 11, INK)
        )
        for x in (120, 240):
            for y in (45, 127):
                s += (
                    dot(x, y, 24, WHITE)
                    + group(rect(x - 18, y - 4, 36, 8, accent), f"rotate(33 {x} {y})")
                    + dot(x, y, 5, INK)
                )
    elif a == "camera":
        s = (
            rect(119, 56, 122, 84, INK, 14)
            + rect(116, 51, 122, 84, WHITE, 14)
            + rect(116, 75, 122, 41, accent, 1)
            + rect(132, 42, 21, 9, PINK)
            + rect(166, 37, 42, 14, WHITE)
            + dot(184, 94, 35, INK)
            + dot(184, 94, 27, SKY)
            + dot(184, 94, 17, BLUE)
            + dot(191, 85, 7, WHITE)
        )
    elif a == "radio":
        s = (
            rect(155, 17, 8, 49, INK)
            + rect(193, 38, 15, 19, WHITE)
            + rect(146, 50, 75, 101, INK, 9)
            + rect(142, 46, 75, 100, accent, 9)
            + rect(152, 59, 55, 30, WHITE)
            + path("M158 77h8l4 -10 7 14 6 -8h17")
            + repeat(4, lambda i: rect(157, 100 + i * 9, 44, 3, INK))
            + group(rays(0, 0), "translate(180 77) scale(1.9 1.15)")
        )
    elif a == "mic":
        s = (
            rect(156, 26, 48, 86, accent, 24)
            + repeat(4, lambda i: path(f"M156 {51 + i * 11}h13m22 0h13"))
            + path("M141 84a39 39 0 0 0 78 0M180 123v17")
            + rect(152, 138, 56, 8, WHITE)
        )
    elif a == "game":
        s = (
            rect(108, 54, 148, 84, INK, 12)
            + rect(105, 49, 148, 84, accent, 12)
            + rect(143, 62, 71, 56, WHITE)
            + path("M115 86h8v-8h7v8h8v8h-8v8h-7v-8h-8Z", INK)
            + dot(227, 96, 6, YELLOW)
            + dot(241, 83, 6, PINK)
            + face(178, 88)
        )
    elif a == "keys":
        s = (
            rect(104, 46, 152, 88, INK, 8)
            + rect(102, 41, 152, 88, accent, 8)
            + repeat(9, lambda i: rect(111 + i * 15, 74, 15, 45, WHITE, 1))
            + "".join(rect(122 + 15 * i, 74, 8, 26, INK, 1) for i in (0, 1, 3, 4, 5, 7))
            + repeat(3, lambda i: dot(120 + i * 17, 58, 5, WHITE))
            + rect(193, 52, 50, 12, INK)
        )
    elif a == "home":
        s = (
            path("M129 79L180 40L231 79V137H129Z", WHITE)
            + path("M112 76L180 24L248 76L239 87L180 42L121 87Z", accent)
            + rect(163, 98, 34, 39, YELLOW)
            + path("M158 79q22 -23 44 0m-35 7q13 -14 26 0")
            + dot(180, 90, 2, INK)
        )
    elif a == "bot":
        s = (
            path("M180 50V27")
            + dot(180, 24, 7, YELLOW)
            + rect(110, 67, 140, 36, accent, 8)
            + rect(124, 44, 112, 87, WHITE, 22)
            + rect(136, 59, 88, 49, INK, 15)
            + rect(153, 71, 9, 21, MINT)
            + rect(198, 71, 9, 21, MINT)
            + path("M166 119h28")
        )
    else:
        s = (
            rect(114, 43, 139, 95, INK, 10)
            + rect(109, 38, 139, 95, WHITE, 10)
            + rect(
                119, 48, 119, 75, INK if a not in ("water", "poem") else "#d7efff", 5
            )
        )
        if a == "led":
            s += repeat(
                10,
                lambda i: repeat(
                    [3, 4, 2, 5, 6, 4, 3, 2, 4, 3][i],
                    lambda j: rect(
                        126 + 11 * i,
                        107 - j * 11,
                        9,
                        9,
                        [MINT, SKY, BLUE, YELLOW, PINK, PINK][j],
                        1,
                    ),
                ),
            )
        if a == "poem":
            s += (
                dot(207, 69, 10, YELLOW)
                + path("M120 98l29 -29 27 27 12 -13 47 23v15H120Z", MINT)
                + path("M127 111h37m9 0h15")
            )
        if a == "scope":
            s += (
                '<g stroke="#48d8bd">'
                + path("M124 89h13l9 -24 10 38 10 -24 8 9h9l7 -30 11 51 10 -32 6 12h14")
                + "</g>"
            )
        if a == "water":
            s += path("M120 93q28 14 66 -10t51 -10v48H120Z", BLUE) + repeat(
                9, lambda i: dot(130 + 12 * i, 69 + (i * 23) % 43, 4, SKY)
            )
            s = group(s, "rotate(-15 180 87)")
        if a == "code":
            s += (
                '<g stroke="#91f1d6" stroke-width="6">'
                + path("M155 72l-15 13 15 13m47 -26l15 13 -15 13m-15 -34l-16 42")
                + "</g>"
            )
        if a == "tv":
            s += path("M177 38l-25 -19m27 19l23 -19") + path(
                "M167 66l31 19 -31 19Z", YELLOW
            )
    star = path("M0 -9Q1 -1 8 0Q1 1 0 9Q-1 1 -8 0Q-1 -1 0 -9Z", WHITE)
    return (
        f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 174">
    <g stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round">
    <ellipse cx="180" cy="144" rx="84" ry="6" fill="{INK}" opacity=".11" stroke="none"/>
    {group(star, "translate(62 78) scale(.85)")}{group(star, "translate(296 53)")}{group(star, "translate(293 115) scale(.6)")}
    {s}</g></svg>''',
        bg,
    )
