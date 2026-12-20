"""Geometrical Applications of Integration (I) — questions and solutions from the worksheet."""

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


def geom_apps_integration_1_blocks() -> list[str]:
    rects = "/year12/media/geom1_ex1_q1.png"
    enclosed = "/year12/media/geom1_ex2_q1.png"
    segment = "/year12/media/geom1_ex2_q2.png"
    inverse = "/year12/media/geom1_ex3_q2.png"
    return [
        '<h1 class="section">Geometrical Applications of Integration (I)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            figure(rects, "Rectangles sitting under y = sqrt(x) from x = 1 to x = n"),
            p(
                r"(a) Given the graph of $y=\sqrt{x}$, find an expression for the sum of the areas of "
                r"rectangles “below” $y=\sqrt{x}$, above the $x$-axis and for the domain "
                r"$1\le x\le n$ ($n$ is a positive integer)."
            ),
            p(
                r"(b) Find the exact area below $y=\sqrt{x}$, above the $x$-axis and for the domain "
                r"$1\le x\le n$ ($n$ is a positive integer)."
            ),
            p(
                r"(c) Given the above graph of $y=\sqrt{x}$, find an expression for the sum of the areas "
                r"of the rectangles “above” $y=\sqrt{x}$, above the $x$-axis and for the domain "
                r"$1\le x\le n$ ($n$ is a positive integer)."
            ),
            p(r"(d) By considering the previous parts, prove that"),
            p(r"(i) $3\bigl(1+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}\bigr)\le (2n+3)\sqrt{n}-2$."),
            p(r"(ii) $2n\sqrt{n}+1\le 3\bigl(1+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}\bigr)$."),
            p(
                r"(iii) Hence, "
                r"$2n\sqrt{n}+1\le 3\bigl(1+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}\bigr)\le (2n+3)\sqrt{n}-2$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"The curve $y=\sqrt{x}$ is increasing. On each unit interval $[k,k+1]$, for "
            r"$k=1,2,\ldots,n-1$, the rectangle of height $\sqrt{k}$ has its top-left corner on the "
            r"curve and lies under the curve. There are $n-1$ such rectangles, each of width $1$."
        ),
        eq(r"\text{Lower sum}=\sum_{k=1}^{n-1}\sqrt{k}"),
        p(r"For $n=1$ the interval has length $0$ and the sum is empty, equal to $0$."),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\int_1^{n}\sqrt{x}\,dx"
            r"=\int_1^{n}x^{1/2}\,dx"
            r"=\left[\dfrac{2}{3}x^{3/2}\right]_1^{n}"
            r"=\dfrac{2}{3}\bigl(n^{3/2}-1\bigr)"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(
            r"On $[k,k+1]$ the rectangle of height $\sqrt{k+1}$ has its top-right corner on the curve "
            r"and lies above the curve. These heights are $\sqrt{2},\sqrt{3},\ldots,\sqrt{n}$."
        ),
        eq(r"\text{Upper sum}=\sum_{k=2}^{n}\sqrt{k}"),
        '<h3 class="solution">Solution (d)</h3>',
        p(r"Let $S=1+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}$. Because $\sqrt{x}$ is increasing on $[1,n]$,"),
        eq(r"\sum_{k=1}^{n-1}\sqrt{k}\le\int_1^{n}\sqrt{x}\,dx\le\sum_{k=2}^{n}\sqrt{k}"),
        p(r"that is"),
        eq(r"S-\sqrt{n}\le\dfrac{2}{3}\bigl(n^{3/2}-1\bigr)\le S-1"),
        p(r"<strong>(i)</strong> From the left-hand inequality,"),
        eq(r"S\le\dfrac{2}{3}n^{3/2}-\dfrac{2}{3}+\sqrt{n}"),
        eq(r"3S\le 2n^{3/2}+3\sqrt{n}-2=(2n+3)\sqrt{n}-2"),
        p(r"<strong>(ii)</strong> From the right-hand inequality,"),
        eq(r"S\ge\dfrac{2}{3}n^{3/2}-\dfrac{2}{3}+1=\dfrac{2}{3}n^{3/2}+\dfrac{1}{3}"),
        eq(r"3S\ge 2n^{3/2}+1=2n\sqrt{n}+1"),
        p(r"<strong>(iii)</strong> Combining (i) and (ii),"),
        eq(r"2n\sqrt{n}+1\le 3S\le(2n+3)\sqrt{n}-2"),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"Find the area of the region enclosed by the curves "
                r"$y=x(x-2)(x+2)$ and $y=4-x^2$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Expand $y=x(x-2)(x+2)=x(x^2-4)=x^3-4x$. The curves meet when"),
        eq(r"x^3-4x=4-x^2"),
        eq(r"x^3+x^2-4x-4=0"),
        eq(r"(x+1)(x^2-4)=0"),
        eq(r"(x+1)(x-2)(x+2)=0"),
        p(r"so $x=-2$, $x=-1$ and $x=2$. The difference of the curves is"),
        eq(
            r"(4-x^2)-(x^3-4x)"
            r"=-(x+2)(x+1)(x-2)"
        ),
        p(
            r"On $(-2,-1)$ this difference is negative, so the cubic is above the parabola. "
            r"On $(-1,2)$ the difference is positive, so the parabola is above the cubic. "
            r"Outside $[-2,2]$ the curves do not close a finite region."
        ),
        figure(enclosed, "Regions enclosed by y = x(x-2)(x+2) and y = 4 - x^2"),
        eq(
            r"A=\int_{-2}^{-1}\bigl[(x^3-4x)-(4-x^2)\bigr]\,dx"
            r"+\int_{-1}^{2}\bigl[(4-x^2)-(x^3-4x)\bigr]\,dx"
        ),
        p(r"Let $d(x)=-(x^3+x^2-4x-4)$, so $A=-\displaystyle\int_{-2}^{-1}d(x)\,dx+\displaystyle\int_{-1}^{2}d(x)\,dx$."),
        eq(r"D(x)=\int d(x)\,dx=-\dfrac{x^4}{4}-\dfrac{x^3}{3}+2x^2+4x"),
        eq(
            r"A=D(2)+D(-2)-2D(-1)"
        ),
        eq(r"D(2)=-\,4-\dfrac{8}{3}+8+8=\dfrac{28}{3}"),
        eq(r"D(-2)=-4+\dfrac{8}{3}+8-8=-\dfrac{4}{3}"),
        eq(r"D(-1)=-\dfrac{1}{4}+\dfrac{1}{3}+2-4=-\dfrac{23}{12}"),
        eq(r"A=\dfrac{28}{3}-\dfrac{4}{3}+2\cdot\dfrac{23}{12}=8+\dfrac{23}{6}=\dfrac{71}{6}"),
        p(r"<strong>Answer:</strong> $\dfrac{71}{6}$ square units."),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            figure(segment, "Parabola y = x^2, chord AB, and point P on the parabola"),
            p(
                r"In the diagram, $A(-1,1)$ and $B(2,4)$ are the points of intersection of the "
                r"parabola $y=x^2$ with the line $y=x+2$. The point $P(t,t^2)$ is a variable point "
                r"on the parabola below the line."
            ),
            p(
                r"(a) Find the area of the parabolic segment $APB$, i.e. the area bound by the line "
                r"and the parabola."
            ),
            p(
                r"(b) Show that the maximum area of triangle $APB$ is three-quarters the area of the "
                r"parabolic segment $APB$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"The segment bounded by the chord $AB$ and the parabola does not depend on $P$. "
            r"Its area is"
        ),
        eq(
            r"A=\int_{-1}^{2}\bigl[(x+2)-x^2\bigr]\,dx"
            r"=\left[\dfrac{x^2}{2}+2x-\dfrac{x^3}{3}\right]_{-1}^{2}"
        ),
        eq(r"=\left(2+4-\dfrac{8}{3}\right)-\left(\dfrac{1}{2}-2+\dfrac{1}{3}\right)=\dfrac{10}{3}-\left(-\dfrac{7}{6}\right)=\dfrac{9}{2}"),
        p(r"<strong>Answer:</strong> $\dfrac{9}{2}$ square units."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"For $-1<t<2$, the area of $\triangle APB$ with vertices $A(-1,1)$, $P(t,t^2)$ and $B(2,4)$ is"),
        eq(
            r"\Delta=\dfrac{1}{2}\left|(-1)(t^2-4)+t(4-1)+2(1-t^2)\right|"
            r"=\dfrac{1}{2}\left|-3t^2+3t+6\right|"
            r"=\dfrac{3}{2}\left|-t^2+t+2\right|"
        ),
        p(r"On $(-1,2)$, $-t^2+t+2=(2-t)(t+1)>0$, so"),
        eq(r"\Delta(t)=\dfrac{3}{2}(2-t)(t+1)=\dfrac{3}{2}(-t^2+t+2)"),
        eq(r"\Delta'(t)=\dfrac{3}{2}(1-2t)"),
        p(r"Thus $\Delta'(t)=0$ at $t=\dfrac{1}{2}$. Since $\Delta'(t)>0$ on $\bigl(-1,\tfrac12\bigr)$ and $\Delta'(t)<0$ on $\bigl(\tfrac12,2\bigr)$, this critical point is a maximum. The area is $0$ at the endpoints $t=-1$ and $t=2$."),
        eq(r"\Delta\!\left(\dfrac{1}{2}\right)=\dfrac{3}{2}\left(2-\dfrac{1}{2}\right)\left(\dfrac{1}{2}+1\right)=\dfrac{3}{2}\cdot\dfrac{3}{2}\cdot\dfrac{3}{2}=\dfrac{27}{8}"),
        eq(r"\dfrac{3}{4}\times\dfrac{9}{2}=\dfrac{27}{8}"),
        p(r"So the maximum area of $\triangle APB$ is three-quarters the area of the parabolic segment."),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"(a) Prove that the length of a curve $y=f(x)$ from $x=a$ to $x=b$ is "
                r"$L=\displaystyle\int_a^b\sqrt{1+\left(\dfrac{dy}{dx}\right)^2}\,dx$."
            ),
            p(r"(b) Hence, find the length of the arc on $y=x^{3/2}$ between $x=0$ and $x=4$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"Partition $[a,b]$ by $a=x_0<x_1<\cdots<x_n=b$, and let $y_i=f(x_i)$. "
            r"The chord from $(x_{i-1},y_{i-1})$ to $(x_i,y_i)$ has length"
        ),
        eq(
            r"\sqrt{(x_i-x_{i-1})^2+(y_i-y_{i-1})^2}"
            r"=\sqrt{1+\left(\dfrac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i"
        ),
        p(
            r"The polygonal length is $\displaystyle\sum_{i=1}^{n}\sqrt{1+\left(\dfrac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i$. "
            r"As the mesh tends to $0$, $\dfrac{\Delta y_i}{\Delta x_i}\to f'(x)$ and the sum tends to"
        ),
        eq(r"L=\int_a^b\sqrt{1+\bigl(f'(x)\bigr)^2}\,dx"),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"For $y=x^{3/2}$, $\dfrac{dy}{dx}=\dfrac{3}{2}x^{1/2}$, so"),
        eq(r"1+\left(\dfrac{dy}{dx}\right)^2=1+\dfrac{9}{4}x"),
        eq(r"L=\int_0^4\sqrt{1+\dfrac{9x}{4}}\,dx"),
        p(r"Put $u=1+\dfrac{9x}{4}$, so $du=\dfrac{9}{4}\,dx$. The limits change from $u=1$ to $u=10$."),
        eq(
            r"L=\dfrac{4}{9}\int_1^{10}u^{1/2}\,du"
            r"=\dfrac{4}{9}\cdot\dfrac{2}{3}\left[u^{3/2}\right]_1^{10}"
            r"=\dfrac{8}{27}\bigl(10\sqrt{10}-1\bigr)"
        ),
        p(r"<strong>Answer:</strong> $\dfrac{8}{27}\bigl(10\sqrt{10}-1\bigr)$."),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            figure(inverse, "Graphs of y = f(x), its inverse, and the line y = x, meeting at the origin and at P"),
            p(
                r"The diagram shows that the graphs of $y=f(x)$ and its inverse $y=f^{-1}(x)$ and the "
                r"line $y=x$. The graphs intersect at $(0,0)$ and at the point $P$ with $x$ coordinate $a$."
            ),
            p(
                r"(a) Use the substitution $t=f^{-1}(x)$ to prove that "
                r"$\displaystyle\int_0^a f^{-1}(x)\,dx=\int_0^a t\cdot f'(t)\,dt$."
            ),
            p(
                r"(b) Hence, prove that the area bounded by $y=f(x)$ and $y=f^{-1}(x)$ is given by "
                r"$A=\displaystyle\int_0^a\bigl[x\cdot f'(x)-f(x)\bigr]\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"The graphs meet on $y=x$, so $P=(a,a)$, $f(a)=a$ and $f(0)=0$. "
            r"Put $t=f^{-1}(x)$, hence $x=f(t)$ and $dx=f'(t)\,dt$. "
            r"When $x=0$, $t=0$; when $x=a$, $t=a$."
        ),
        eq(
            r"\int_0^a f^{-1}(x)\,dx"
            r"=\int_0^a t\,f'(t)\,dt"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"On the diagram, $f^{-1}(x)\ge f(x)$ for $0\le x\le a$, so the area between the graphs is"
        ),
        eq(
            r"A=\int_0^a\bigl(f^{-1}(x)-f(x)\bigr)\,dx"
            r"=\int_0^a t\,f'(t)\,dt-\int_0^a f(x)\,dx"
        ),
        p(r"Renaming the dummy variable $t$ as $x$,"),
        eq(r"A=\int_0^a\bigl[x\,f'(x)-f(x)\bigr]\,dx"),
    ]
