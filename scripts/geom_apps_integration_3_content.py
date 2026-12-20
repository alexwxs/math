"""Geometrical Applications of Integration (III) — questions and solutions from the worksheet."""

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


def geom_apps_integration_3_blocks() -> list[str]:
    logs = "/year12/media/geom3_ex2_q1.png"
    sine = "/year12/media/geom3_ex2_q2.png"
    return [
        '<h1 class="section">Geometrical Applications of Integration (III)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(r"(a) Show that the function $y=\sqrt{x}$ is increasing for all $x>0$."),
            p(
                r"(b) By dividing the area under the curve $y=\sqrt{x}$ into $n$ equal subintervals, "
                r"show that "
                r"$\sqrt{1}+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}\ge\displaystyle\int_0^n\sqrt{x}\,dx=\dfrac{2n\sqrt{n}}{3}$."
            ),
            p(
                r"(c) Use mathematical induction to prove that for all integers $n\ge 1$, "
                r"$\sqrt{1}+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{n}\le\dfrac{\sqrt{n}(4n+3)}{6}$."
            ),
            p(r"(d) Give an alternative proof to the previous part by applying the trapezoidal rule."),
            p(
                r"(e) Hence, estimate $\sqrt{1}+\sqrt{2}+\sqrt{3}+\cdots+\sqrt{12000}$, "
                r"correct to the nearest hundred."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(r"\dfrac{dy}{dx}=\dfrac{1}{2\sqrt{x}}>0\quad\text{for all }x>0"),
        p(r"A function with positive derivative on $(0,\infty)$ is increasing there."),
        '<h3 class="solution">Solution (b)</h3>',
        eq(r"\int_0^n\sqrt{x}\,dx=\left[\dfrac{2}{3}x^{3/2}\right]_0^n=\dfrac{2}{3}n^{3/2}=\dfrac{2n\sqrt{n}}{3}"),
        p(
            r"Divide $[0,n]$ into $n$ subintervals $[k-1,k]$ of width $1$, for $k=1,2,\ldots,n$. "
            r"On $[k-1,k]$ the increasing function $\sqrt{x}$ has maximum $\sqrt{k}$, so the upper rectangles give"
        ),
        eq(
            r"\sum_{k=1}^{n}\sqrt{k}\cdot 1\ge\int_0^n\sqrt{x}\,dx=\dfrac{2n\sqrt{n}}{3}"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Let $S_n=\sqrt{1}+\sqrt{2}+\cdots+\sqrt{n}$. The claim is $S_n\le\dfrac{\sqrt{n}(4n+3)}{6}$ for every integer $n\ge 1$."),
        p(r"<strong>Base case.</strong> For $n=1$, $S_1=1$ and $\dfrac{\sqrt{1}(4+3)}{6}=\dfrac{7}{6}>1$."),
        p(r"<strong>Inductive step.</strong> Assume the result holds for $n=k\ge 1$: $S_k\le\dfrac{\sqrt{k}(4k+3)}{6}$. Then"),
        eq(r"S_{k+1}=S_k+\sqrt{k+1}\le\dfrac{\sqrt{k}(4k+3)}{6}+\sqrt{k+1}"),
        p(r"It is enough to show that the right-hand side is at most $\dfrac{\sqrt{k+1}(4k+7)}{6}$, i.e."),
        eq(r"\sqrt{k}(4k+3)\le\sqrt{k+1}(4k+1)"),
        p(r"Both sides are positive. Squaring gives the equivalent inequality"),
        eq(r"k(4k+3)^2\le(k+1)(4k+1)^2"),
        eq(r"k(16k^2+24k+9)=16k^3+24k^2+9k"),
        eq(r"(k+1)(16k^2+8k+1)=16k^3+24k^2+9k+1"),
        p(r"The right-hand side exceeds the left-hand side by $1$, so the inequality is strict. Therefore"),
        eq(r"S_{k+1}\le\dfrac{\sqrt{k+1}\,(4(k+1)+3)}{6}"),
        p(r"By induction the result holds for every integer $n\ge 1$."),
        '<h3 class="solution">Solution (d)</h3>',
        p(
            r"The second derivative $\dfrac{d^2}{dx^2}x^{1/2}=-\dfrac{1}{4}x^{-3/2}<0$ for $x>0$, so $y=\sqrt{x}$ is concave down. "
            r"Chords then lie below the curve, and the trapezoidal rule underestimates the integral."
        ),
        p(r"With $n$ strips of width $1$ on $[0,n]$,"),
        eq(
            r"T=\dfrac{1}{2}\bigl(\sqrt{0}+\sqrt{n}\bigr)+\sum_{k=1}^{n-1}\sqrt{k}"
            r"=S_n-\dfrac{\sqrt{n}}{2}"
        ),
        eq(r"S_n-\dfrac{\sqrt{n}}{2}\le\int_0^n\sqrt{x}\,dx=\dfrac{2n\sqrt{n}}{3}"),
        eq(
            r"S_n\le\dfrac{2n\sqrt{n}}{3}+\dfrac{\sqrt{n}}{2}"
            r"=\sqrt{n}\left(\dfrac{4n}{6}+\dfrac{3}{6}\right)"
            r"=\dfrac{\sqrt{n}(4n+3)}{6}"
        ),
        '<h3 class="solution">Solution (e)</h3>',
        p(r"Take $n=12000$. From (b) and (c), and $\sqrt{12000}=20\sqrt{30}$,"),
        eq(r"\dfrac{2n\sqrt{n}}{3}=8000\sqrt{12000}=160000\sqrt{30}"),
        eq(
            r"\dfrac{\sqrt{n}(4n+3)}{6}"
            r"=20\sqrt{30}\cdot\dfrac{48003}{6}"
            r"=160010\sqrt{30}"
        ),
        p(r"Since $\sqrt{30}\approx 5.477225575$,"),
        eq(r"160000\sqrt{30}\approx 876356.09,\qquad 160010\sqrt{30}\approx 876410.86"),
        p(
            r"The sum lies in $[876356.09,\,876410.86]$. Every number in that interval is closer to "
            r"$876400$ than to $876300$ or to $876500$."
        ),
        p(r"<strong>Answer:</strong> $876400$."),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            figure(logs, "Area between y = log_e(x+1) and y = (1-x)/x from x = 1 to x = 3"),
            p(
                r"The diagram shows the graph of $y=\log_e(x+1)$ and $y=\dfrac{1-x}{x}$. "
                r"Use Simpson’s rule with three function values to find the approximate area between "
                r"the graphs of $y=\log_e(x+1)$ and $y=\dfrac{1-x}{x}$ from $x=1$ to $x=3$. "
                r"Give your answer correct to two decimal places."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Here $\log_e$ is the natural logarithm. The shaded area is"),
        eq(r"A=\int_1^3\left(\log_e(x+1)-\dfrac{1-x}{x}\right)\,dx=\int_1^3 f(x)\,dx"),
        p(r"with $f(x)=\ln(x+1)-\dfrac{1}{x}+1$. Three function values on $[1,3]$ means $h=1$, at $x=1,2,3$."),
        eq(r"f(1)=\ln 2"),
        eq(r"f(2)=\ln 3-\dfrac{1-2}{2}=\ln 3+\dfrac{1}{2}"),
        eq(r"f(3)=\ln 4-\dfrac{1-3}{3}=2\ln 2+\dfrac{2}{3}"),
        eq(
            r"A\approx\dfrac{h}{3}\bigl[f(1)+4f(2)+f(3)\bigr]"
            r"=\dfrac{1}{3}\left(3\ln 2+4\ln 3+\dfrac{8}{3}\right)"
            r"=\ln 2+\dfrac{4}{3}\ln 3+\dfrac{8}{9}"
        ),
        eq(
            r"\approx 0.693147+1.464816+0.888889=3.04685"
        ),
        p(r"<strong>Answer:</strong> $3.05$ square units."),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            figure(sine, "Shaded region bounded by y = sin(pi x / 2), y = x^2 and the x-axis"),
            p(
                r"The graphs of $y=\sin\dfrac{\pi}{2}x$ and $y=x^2$ are shown in the diagram. "
                r"The region bounded by these curves and the $x$-axis is shaded."
            ),
            p(r"(a) Show that the two curves meet at $x=1$."),
            p(
                r"(b) Write the definite integral(s) which will give the volume of the solid of "
                r"revolution when this region is rotated about the $x$-axis. Do not evaluate these integral(s)."
            ),
            p(
                r"(c) Use Simpson’s rule with five function values to approximate this volume, "
                r"leaving your answer in terms of $\pi$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(r"\sin\dfrac{\pi}{2}=1=1^2"),
        p(r"Both curves pass through $(1,1)$, so they meet at $x=1$. They also meet at the origin."),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"On $[0,1]$, $\sin\dfrac{\pi x}{2}\ge x^2$, and the shaded region lies between the curves. "
            r"On $[1,2]$ the shaded region lies under the sine curve and above the $x$-axis. "
            r"Rotation about the $x$-axis therefore uses a washer on $[0,1]$ and a disk on $[1,2]$:"
        ),
        eq(
            r"V=\pi\int_0^1\left(\sin^2\dfrac{\pi x}{2}-x^4\right)\,dx"
            r"+\pi\int_1^2\sin^2\dfrac{\pi x}{2}\,dx"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(
            r"Five function values on $[0,2]$ means four strips of width $h=\dfrac{1}{2}$, with abscissae "
            r"$x=0,\dfrac{1}{2},1,\dfrac{3}{2},2$. Apply Simpson’s rule separately to each integrand, "
            r"using $h=\dfrac{1}{2}$ on each half of the interval."
        ),
        p(r"On $[0,1]$, let $g(x)=\sin^2\dfrac{\pi x}{2}-x^4$."),
        eq(r"g(0)=0,\qquad g\!\left(\dfrac{1}{2}\right)=\sin^2\dfrac{\pi}{4}-\left(\dfrac{1}{2}\right)^4=\dfrac{1}{2}-\dfrac{1}{16}=\dfrac{7}{16},\qquad g(1)=0"),
        eq(
            r"\int_0^1 g(x)\,dx\approx\dfrac{1/2}{3}\left(0+4\cdot\dfrac{7}{16}+0\right)=\dfrac{7}{24}"
        ),
        p(r"On $[1,2]$, let $q(x)=\sin^2\dfrac{\pi x}{2}$."),
        eq(
            r"q(1)=1,\qquad q\!\left(\dfrac{3}{2}\right)=\sin^2\dfrac{3\pi}{4}=\dfrac{1}{2},\qquad q(2)=0"
        ),
        eq(
            r"\int_1^2 q(x)\,dx\approx\dfrac{1/2}{3}\left(1+4\cdot\dfrac{1}{2}+0\right)=\dfrac{1}{2}"
        ),
        eq(r"V\approx\pi\left(\dfrac{7}{24}+\dfrac{1}{2}\right)=\pi\cdot\dfrac{19}{24}=\dfrac{19\pi}{24}"),
        p(r"<strong>Answer:</strong> $\dfrac{19\pi}{24}$."),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Consider the identity "
                r"$(1+x)^n=1+{}^nC_1 x+{}^nC_2 x^2+{}^nC_3 x^3+\cdots+{}^nC_n x^n$, "
                r"where $n$ is a positive integer."
            ),
            p(
                r"(a) Use the formula for the sum of a GP to simplify "
                r"$1+(1+x)+(1+x)^2+(1+x)^3+\cdots+(1+x)^{n-1}$."
            ),
            p(
                r"(b) Use part (a) to show that "
                r"$1+(1+x)+(1+x)^2+(1+x)^3+\cdots+(1+x)^{n-1}"
                r"={}^nC_1+{}^nC_2 x+{}^nC_3 x^2+\cdots+{}^nC_n x^{n-1}$."
            ),
            p(
                r"(c) Find "
                r"$\displaystyle\int_{-1}^{0}\bigl({}^nC_1+{}^nC_2 x+{}^nC_3 x^2+\cdots+{}^nC_n x^{n-1}\bigr)\,dx$."
            ),
            p(
                r"(d) Hence show that "
                r"$\displaystyle\sum_{r=1}^{n}\dfrac{(-1)^{r+1}}{r}\,{}^nC_r=\sum_{r=1}^{n}\dfrac{1}{r}$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"This is a geometric series with first term $1$ and ratio $1+x$. For $x\neq 0$,"),
        eq(
            r"1+(1+x)+\cdots+(1+x)^{n-1}"
            r"=\dfrac{(1+x)^n-1}{(1+x)-1}"
            r"=\dfrac{(1+x)^n-1}{x}"
        ),
        p(r"At $x=0$ both the series and the limit of this expression equal $n$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Expand the numerator with the given identity:"),
        eq(
            r"(1+x)^n-1"
            r"={}^nC_1 x+{}^nC_2 x^2+\cdots+{}^nC_n x^n"
        ),
        eq(
            r"\dfrac{(1+x)^n-1}{x}"
            r"={}^nC_1+{}^nC_2 x+\cdots+{}^nC_n x^{n-1}"
        ),
        p(r"Part (a) then gives the required identity. Both sides are polynomials, so it holds for every $x$."),
        '<h3 class="solution">Solution (c)</h3>',
        eq(
            r"\int_{-1}^{0}\sum_{r=1}^{n}{}^nC_r\, x^{r-1}\,dx"
            r"=\sum_{r=1}^{n}{}^nC_r\left[\dfrac{x^r}{r}\right]_{-1}^{0}"
        ),
        eq(
            r"=\sum_{r=1}^{n}{}^nC_r\left(0-\dfrac{(-1)^r}{r}\right)"
            r"=\sum_{r=1}^{n}{}^nC_r\dfrac{(-1)^{r+1}}{r}"
        ),
        '<h3 class="solution">Solution (d)</h3>',
        p(r"By (b), the integrand of (c) equals $\dfrac{(1+x)^n-1}{x}$ for $x\neq 0$, and the singularity at $x=0$ is removable. Substitute $u=1+x$. Then $x=u-1$, and $x=-1$ gives $u=0$ while $x=0$ gives $u=1$."),
        eq(
            r"\int_{-1}^{0}\dfrac{(1+x)^n-1}{x}\,dx"
            r"=\int_0^{1}\dfrac{u^n-1}{u-1}\,du"
        ),
        p(r"For $u\neq 1$,"),
        eq(r"\dfrac{u^n-1}{u-1}=u^{n-1}+u^{n-2}+\cdots+u+1"),
        eq(
            r"\int_0^{1}\sum_{k=0}^{n-1}u^k\,du"
            r"=\left[\sum_{k=0}^{n-1}\dfrac{u^{k+1}}{k+1}\right]_0^{1}"
            r"=\sum_{r=1}^{n}\dfrac{1}{r}"
        ),
        p(r"The value of the integral in (c) is therefore $\displaystyle\sum_{r=1}^{n}\dfrac{1}{r}$. Comparing the two evaluations,"),
        eq(
            r"\sum_{r=1}^{n}\dfrac{(-1)^{r+1}}{r}\,{}^nC_r=\sum_{r=1}^{n}\dfrac{1}{r}"
        ),
    ]
