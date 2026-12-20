"""Geometrical Applications of Integration (II) — questions and solutions from the worksheet."""

from __future__ import annotations


def p(text: str) -> str:
    return f"<p>{text}</p>"


def eq(latex: str) -> str:
    return f'<p class="display-math">$${latex}$$</p>'


def question_box(*parts: str) -> str:
    return f'<aside class="question-box">{"".join(parts)}</aside>'


def figure(src: str, alt: str) -> str:
    from html import escape

    return (
        f'<figure class="figure"><img src="{escape(src)}" alt="{escape(alt)}" '
        'loading="lazy" /></figure>'
    )


def geom_apps_integration_2_blocks() -> list[str]:
    region = "/year12/media/geom2_ex1_q1.png"
    sketch = "/year12/media/geom2_ex2_q1.png"
    square = "/year12/media/geom2_ex3_q1.png"
    frustum = "/year12/media/geom2_ex3_q2.png"
    return [
        '<h1 class="section">Geometrical Applications of Integration (II)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"Find the coordinates of a point $P$ on the parabola $y=x^2$ such that the volume of "
                r"the solid generated when the area bounded by the curve and the $x$-axis for "
                r"$0\le x\le x_P$ is rotated about the $x$-axis is equal to the volume of the solid "
                r"when the same region is rotated about the $y$-axis."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let $P=(a,a^2)$ with $a=x_P>0$. The region is bounded by $y=x^2$, the $x$-axis and "
            r"the line $x=a$."
        ),
        figure(region, "Region under y = x^2 from x = 0 to x = x_P"),
        p(r"Rotation about the $x$-axis uses disks of radius $x^2$:"),
        eq(r"V_x=\pi\int_0^a (x^2)^2\,dx=\pi\int_0^a x^4\,dx=\pi\left[\dfrac{x^5}{5}\right]_0^a=\dfrac{\pi a^5}{5}"),
        p(
            r"Rotation about the $y$-axis: solve $y=x^2$ as $x=\sqrt{y}$. For $0\le y\le a^2$ a "
            r"horizontal slice of the region runs from $x=\sqrt{y}$ to $x=a$, so washers give"
        ),
        eq(
            r"V_y=\pi\int_0^{a^2}\bigl(a^2-y\bigr)\,dy"
            r"=\pi\left[a^2 y-\dfrac{y^2}{2}\right]_0^{a^2}"
            r"=\pi\left(a^4-\dfrac{a^4}{2}\right)"
            r"=\dfrac{\pi a^4}{2}"
        ),
        p(r"Set $V_x=V_y$ and cancel $\pi a^4$ (since $a>0$):"),
        eq(r"\dfrac{a}{5}=\dfrac{1}{2}\quad\Rightarrow\quad a=\dfrac{5}{2}"),
        eq(r"P=\left(\dfrac{5}{2},\dfrac{25}{4}\right)"),
        p(r"The condition $0\le x\le x_P$ forces $x_P>0$, so this is the only such point."),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"(a) Sketch the curve $y=x^2(1-x^2)$, showing the coordinates of any $x$-intercepts "
                r"and stationary points."
            ),
            p(
                r"(b) If $A_1$ is the region bounded by the curve and the $x$-axis and $A_2$ is the "
                r"region between the curve and the tangent at the maximum points, prove that their "
                r"areas are in the ratio $A_1:A_2=\sqrt{2}:1$."
            ),
            p(
                r"(c) The region $A_1$ is rotated about the $x$-axis and the region $A_2$ is rotated "
                r"about the $y$-axis. Find the ratio of the volumes of the two solids."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(r"y=x^2-x^4=x^2(1-x)(1+x)"),
        p(r"The $x$-intercepts are $x=-1$, $x=0$ and $x=1$. The curve meets the axis at the origin and does not cross below it on $[-1,1]$."),
        eq(r"y'=2x-4x^3=2x(1-2x^2)"),
        p(r"Stationary points occur at $x=0$ and $x=\pm\dfrac{1}{\sqrt{2}}$."),
        eq(r"y(0)=0,\qquad y\!\left(\pm\dfrac{1}{\sqrt{2}}\right)=\dfrac{1}{2}\left(1-\dfrac{1}{2}\right)=\dfrac{1}{4}"),
        p(
            r"For $0<x<\dfrac{1}{\sqrt{2}}$, $y'>0$; for $x>\dfrac{1}{\sqrt{2}}$, $y'<0$. "
            r"By symmetry, $\left(-\dfrac{1}{\sqrt{2}},\dfrac{1}{4}\right)$ and "
            r"$\left(\dfrac{1}{\sqrt{2}},\dfrac{1}{4}\right)$ are local maxima, and $(0,0)$ is a local minimum. "
            r"Both maxima have horizontal tangent $y=\dfrac{1}{4}$."
        ),
        figure(
            sketch,
            "Sketch of y = x^2(1-x^2) with intercepts, turning points and the tangent y = 1/4",
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"$A_1$ is the area between the curve and the $x$-axis on $[-1,1]$. "
            r"$A_2$ is the area between the curve and the common tangent $y=\dfrac{1}{4}$ "
            r"from $x=-\dfrac{1}{\sqrt{2}}$ to $x=\dfrac{1}{\sqrt{2}}$."
        ),
        eq(
            r"A_1=\int_{-1}^{1}(x^2-x^4)\,dx"
            r"=2\left[\dfrac{x^3}{3}-\dfrac{x^5}{5}\right]_0^{1}"
            r"=2\left(\dfrac{1}{3}-\dfrac{1}{5}\right)"
            r"=\dfrac{4}{15}"
        ),
        eq(
            r"A_2=2\int_0^{1/\sqrt{2}}\left(\dfrac{1}{4}-x^2+x^4\right)\,dx"
            r"=2\left[\dfrac{x}{4}-\dfrac{x^3}{3}+\dfrac{x^5}{5}\right]_0^{1/\sqrt{2}}"
        ),
        p(r"At $x=\dfrac{1}{\sqrt{2}}$, $x^2=\dfrac{1}{2}$, $x^3=\dfrac{1}{2\sqrt{2}}$ and $x^5=\dfrac{1}{4\sqrt{2}}$, so"),
        eq(
            r"\dfrac{1}{4\sqrt{2}}-\dfrac{1}{6\sqrt{2}}+\dfrac{1}{20\sqrt{2}}"
            r"=\dfrac{15-10+3}{60\sqrt{2}}"
            r"=\dfrac{2}{15\sqrt{2}}"
        ),
        eq(r"A_2=2\cdot\dfrac{2}{15\sqrt{2}}=\dfrac{4}{15\sqrt{2}}"),
        eq(r"A_1:A_2=\dfrac{4}{15}:\dfrac{4}{15\sqrt{2}}=1:\dfrac{1}{\sqrt{2}}=\sqrt{2}:1"),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Volume from rotating $A_1$ about the $x$-axis:"),
        eq(
            r"V_1=\pi\int_{-1}^{1}(x^2-x^4)^2\,dx"
            r"=2\pi\int_0^{1}(x^4-2x^6+x^8)\,dx"
            r"=2\pi\left[\dfrac{1}{5}-\dfrac{2}{7}+\dfrac{1}{9}\right]"
        ),
        eq(r"=2\pi\cdot\dfrac{63-90+35}{315}=2\pi\cdot\dfrac{8}{315}=\dfrac{16\pi}{315}"),
        p(
            r"For $A_2$, solve $y=x^2-x^4$ by putting $u=x^2$: $u^2-u+y=0$, so "
            r"$u=\dfrac{1\pm\sqrt{1-4y}}{2}$. Between the maxima, $x^2\le\dfrac{1}{2}$, and the "
            r"relevant root is the smaller one. A horizontal slice of $A_2$ at height $y\in(0,\tfrac14)$ "
            r"runs from $x=-\sqrt{u}$ to $x=\sqrt{u}$ with $u=\dfrac{1-\sqrt{1-4y}}{2}$. "
            r"Rotation about the $y$-axis produces a disk of radius $\sqrt{u}$:"
        ),
        eq(
            r"V_2=\pi\int_0^{1/4}\dfrac{1-\sqrt{1-4y}}{2}\,dy"
        ),
        p(r"Put $w=1-4y$, so $dy=-\dfrac{1}{4}\,dw$. Then $y=0$ gives $w=1$ and $y=\dfrac{1}{4}$ gives $w=0$."),
        eq(
            r"\int_0^{1/4}\dfrac{1-\sqrt{1-4y}}{2}\,dy"
            r"=\dfrac{1}{8}\int_0^{1}(1-\sqrt{w})\,dw"
            r"=\dfrac{1}{8}\left[w-\dfrac{2}{3}w^{3/2}\right]_0^{1}"
            r"=\dfrac{1}{8}\cdot\dfrac{1}{3}"
            r"=\dfrac{1}{24}"
        ),
        eq(r"V_2=\dfrac{\pi}{24}"),
        eq(
            r"V_1:V_2=\dfrac{16\pi}{315}:\dfrac{\pi}{24}"
            r"=\dfrac{16}{315}\times 24"
            r"=\dfrac{384}{315}"
            r"=\dfrac{128}{105}"
        ),
        p(r"<strong>Answer:</strong> $128:105$."),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            figure(square, "Square OABC with a curve y = f(x) meeting OC at M and AB at N"),
            p(
                r"$OABC$ is a square of side $a$ units where $O$ is $(0,0)$ and $A$ is $(a,0)$. "
                r"A curve $y=f(x)$, $0<f(x)<a$, meets $AB$ and $OC$ in $N$ and $M$ respectively. "
                r"The region $MNAO$ is rotated about $OA$ while the region $MNBC$ is rotated about "
                r"$BC$ to form two solids."
            ),
            p(
                r"(a) Let $V_1$ and $V_2$ be the volumes generated by $MNAO$ and $MNBC$ respectively. "
                r"Express $V_1$ and $V_2$ as indefinite integrals."
            ),
            p(
                r"(b) If the two solids have the same volume, find the ratio of the areas of the two regions."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"Take $B=(a,a)$ and $C=(0,a)$. Then $M=(0,f(0))$ lies on $OC$ and $N=(a,f(a))$ lies on $AB$. "
            r"$MNAO$ is the region under the curve, and $MNBC$ is the region between the curve and the top "
            r"of the square $y=a$."
        ),
        p(r"Rotation of $MNAO$ about $OA$, the $x$-axis, gives disks of radius $f(x)$:"),
        eq(r"V_1=\pi\int_0^a \bigl[f(x)\bigr]^2\,dx"),
        p(r"Rotation of $MNBC$ about $BC$, the line $y=a$, gives disks of radius $a-f(x)$:"),
        eq(r"V_2=\pi\int_0^a \bigl[a-f(x)\bigr]^2\,dx"),
        p(
            r"These are the integrals over the square. Their integrands are determined once $f$ is given; "
            r"the limits are $0$ and $a$."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"If $V_1=V_2$, then"),
        eq(r"\int_0^a\bigl[f(x)\bigr]^2\,dx=\int_0^a\bigl[a-f(x)\bigr]^2\,dx"),
        eq(
            r"\int_0^a\Bigl(f(x)^2-\bigl(a^2-2af(x)+f(x)^2\bigr)\Bigr)\,dx=0"
        ),
        eq(r"\int_0^a\bigl(2af(x)-a^2\bigr)\,dx=0"),
        eq(r"2a\int_0^a f(x)\,dx=a^2\cdot a=a^3"),
        eq(r"\int_0^a f(x)\,dx=\dfrac{a^2}{2}"),
        p(r"The area of $MNAO$ is $\displaystyle\int_0^a f(x)\,dx=\dfrac{a^2}{2}$."),
        p(
            r"The area of $MNBC$ is "
            r"$\displaystyle\int_0^a\bigl(a-f(x)\bigr)\,dx=a^2-\dfrac{a^2}{2}=\dfrac{a^2}{2}$."
        ),
        p(r"<strong>Answer:</strong> the areas are in the ratio $1:1$."),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"(a) Given a right conical frustum of height $a$ with the radii of the circular bases "
                r"$r$ and $R$, where $r<R$. Find its surface area without the circular bases."
            ),
            p(
                r"(b) Hence, prove that the surface area $A$ of a curve $y=f(x)$ from $x=a$ to $x=b$ "
                r"is given by "
                r"$A=2\pi\displaystyle\int_a^b f(x)\sqrt{1+\bigl[f'(x)\bigr]^2}\,dx$."
            ),
            p(
                r"(c) Using the surface area formula, show that the surface area of a sphere with "
                r"radius $r$ is $4\pi r^2$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        figure(frustum, "Cross-section of a right conical frustum of height a and base radii r and R"),
        p(
            r"Place the axis along the $x$-axis from $0$ to $a$, with radius decreasing linearly from $R$ to $r$:"
        ),
        eq(r"\rho(x)=R+\dfrac{r-R}{a}x,\qquad \rho'(x)=\dfrac{r-R}{a}"),
        p(r"The lateral surface is the surface of revolution of $y=\rho(x)$:"),
        eq(
            r"S=2\pi\int_0^a \rho(x)\sqrt{1+\bigl[\rho'(x)\bigr]^2}\,dx"
            r"=2\pi\sqrt{1+\left(\dfrac{r-R}{a}\right)^2}\int_0^a\left(R+\dfrac{r-R}{a}x\right)\,dx"
        ),
        eq(
            r"=\dfrac{2\pi}{a}\sqrt{a^2+(R-r)^2}\left[Rx+\dfrac{(r-R)x^2}{2a}\right]_0^a"
        ),
        eq(
            r"=\dfrac{2\pi}{a}\sqrt{a^2+(R-r)^2}\left(Ra+\dfrac{(r-R)a}{2}\right)"
            r"=\pi(R+r)\sqrt{a^2+(R-r)^2}"
        ),
        p(
            r"The same result is the product of the slant height "
            r"$\ell=\sqrt{a^2+(R-r)^2}$ and the average circumference $\pi(R+r)$."
        ),
        p(r"<strong>Answer:</strong> $\pi(R+r)\sqrt{a^2+(R-r)^2}$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"Partition $[a,b]$ into small pieces of width $\Delta x$. On a typical piece the curve is "
            r"approximately a straight generator. Rotating that piece about the $x$-axis produces a "
            r"thin frustum whose base radii are $f(x)$ and $f(x+\Delta x)$ and whose slant height is "
            r"$\sqrt{(\Delta x)^2+(\Delta y)^2}=\sqrt{1+\bigl(f'(x)\bigr)^2}\,\Delta x$."
        ),
        p(r"By part (a), its lateral area is approximately"),
        eq(
            r"\pi\bigl(f(x)+f(x+\Delta x)\bigr)\sqrt{1+\bigl(f'(x)\bigr)^2}\,\Delta x"
            r"\approx 2\pi f(x)\sqrt{1+\bigl(f'(x)\bigr)^2}\,\Delta x"
        ),
        p(r"Summing and taking the limit gives"),
        eq(r"A=2\pi\int_a^b f(x)\sqrt{1+\bigl[f'(x)\bigr]^2}\,dx"),
        '<h3 class="solution">Solution (c)</h3>',
        p(
            r"The sphere $x^2+y^2=r^2$ is obtained by rotating the upper semicircle "
            r"$y=\sqrt{r^2-x^2}$, $-r\le x\le r$, about the $x$-axis."
        ),
        eq(r"y'=\dfrac{-x}{\sqrt{r^2-x^2}}"),
        eq(
            r"1+(y')^2=1+\dfrac{x^2}{r^2-x^2}=\dfrac{r^2}{r^2-x^2}"
        ),
        eq(r"\sqrt{1+(y')^2}=\dfrac{r}{\sqrt{r^2-x^2}}"),
        eq(
            r"A=2\pi\int_{-r}^{r}\sqrt{r^2-x^2}\cdot\dfrac{r}{\sqrt{r^2-x^2}}\,dx"
            r"=2\pi\int_{-r}^{r} r\,dx"
            r"=2\pi r\cdot 2r"
            r"=4\pi r^2"
        ),
    ]
