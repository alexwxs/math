"""Integral Calculus (II) — questions and solutions from the Term 3 worksheet."""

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


def integral_calculus_2_blocks() -> list[str]:
    q1_fp = "/year12/media/int2_ex3_q1_fprime.png"
    q1_f = "/year12/media/int2_ex3_q1_fsketch.png"
    q2_fp = "/year12/media/int2_ex3_q2_fprime.png"
    q2_f = "/year12/media/int2_ex3_q2_fsketch.png"
    q3_fp = "/year12/media/int2_ex3_q3_fprime.png"
    q3_f = "/year12/media/int2_ex3_q3_fsketch.png"
    return [
        '<h1 class="section">Integral Calculus (II)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"Find $\displaystyle\int x^{n-1}(x^{n}+a)^{m}\,dx$, where $n,m\in J$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Here $J$ denotes the integers, and $a$ is a constant. The substitution needs $n\neq 0$."
        ),
        p(r"Let $u=x^{n}+a$. Then $\dfrac{du}{dx}=nx^{n-1}$, so $x^{n-1}\,dx=\dfrac{du}{n}$."),
        eq(
            r"\int x^{n-1}(x^{n}+a)^{m}\,dx"
            r"=\dfrac{1}{n}\int u^{m}\,du"
        ),
        p(r"<strong>If $m\neq -1$:</strong>"),
        eq(
            r"\dfrac{1}{n}\cdot\dfrac{u^{m+1}}{m+1}+C"
            r"=\dfrac{(x^{n}+a)^{m+1}}{n(m+1)}+C"
        ),
        p(r"<strong>If $m=-1$:</strong>"),
        eq(
            r"\dfrac{1}{n}\int\dfrac{1}{u}\,du"
            r"=\dfrac{1}{n}\ln|x^{n}+a|+C"
        ),
        p(
            r"<strong>Answer:</strong> $\dfrac{(x^{n}+a)^{m+1}}{n(m+1)}+C$ when $m\neq -1$, "
            r"and $\dfrac{1}{n}\ln|x^{n}+a|+C$ when $m=-1$ ($n\neq 0$)."
        ),
        '<h3 class="solution">Alternative (check by differentiation)</h3>',
        p(r"For $m\neq -1$ and $n\neq 0$,"),
        eq(
            r"\dfrac{d}{dx}\left(\dfrac{(x^{n}+a)^{m+1}}{n(m+1)}\right)"
            r"=\dfrac{(m+1)(x^{n}+a)^{m}\cdot nx^{n-1}}{n(m+1)}"
            r"=x^{n-1}(x^{n}+a)^{m}"
        ),
        p(r"which is the integrand."),
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"Find $\displaystyle\int \dfrac{x^{n-1}}{(x^{n}+a)^{m}}\,dx$, where $n,m\in J$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Again $n\neq 0$. Let $u=x^{n}+a$, so $x^{n-1}\,dx=\dfrac{du}{n}$."),
        eq(
            r"\int \dfrac{x^{n-1}}{(x^{n}+a)^{m}}\,dx"
            r"=\dfrac{1}{n}\int u^{-m}\,du"
        ),
        p(r"<strong>If $m\neq 1$:</strong>"),
        eq(
            r"\dfrac{1}{n}\cdot\dfrac{u^{1-m}}{1-m}+C"
            r"=\dfrac{(x^{n}+a)^{1-m}}{n(1-m)}+C"
        ),
        p(r"<strong>If $m=1$:</strong> the integral is the logarithmic case of Question 1,"),
        eq(r"\dfrac{1}{n}\ln|x^{n}+a|+C"),
        p(
            r"<strong>Answer:</strong> $\dfrac{(x^{n}+a)^{1-m}}{n(1-m)}+C$ when $m\neq 1$, "
            r"and $\dfrac{1}{n}\ln|x^{n}+a|+C$ when $m=1$ ($n\neq 0$)."
        ),
        '<h2 class="question">Exercise 1 — Question 3</h2>',
        question_box(
            p(
                r"Find $\displaystyle\int\left(1+\dfrac{1}{x^{2}}\right)\left(x-\dfrac{1}{x}\right)^{3}\,dx$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Let $u=x-\dfrac{1}{x}$. Then"),
        eq(r"\dfrac{du}{dx}=1+\dfrac{1}{x^{2}}"),
        p(r"so the integrand is exactly $u^{3}\,du$:"),
        eq(
            r"\int\left(1+\dfrac{1}{x^{2}}\right)\left(x-\dfrac{1}{x}\right)^{3}\,dx"
            r"=\int u^{3}\,du"
            r"=\dfrac{u^{4}}{4}+C"
            r"=\dfrac{1}{4}\left(x-\dfrac{1}{x}\right)^{4}+C"
        ),
        p(r"This is valid for $x\neq 0$."),
        p(
            r"<strong>Answer:</strong> $\dfrac{1}{4}\left(x-\dfrac{1}{x}\right)^{4}+C$."
        ),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(r"Find $\displaystyle\int\sqrt{x^{2}-2x^{4}}\,dx$.")
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"The integrand is defined when $x^{2}-2x^{4}\ge 0$, that is $x^{2}(1-2x^{2})\ge 0$, so $|x|\le\dfrac{1}{\sqrt{2}}$."),
        eq(
            r"\sqrt{x^{2}-2x^{4}}"
            r"=\sqrt{x^{2}(1-2x^{2})}"
            r"=|x|\sqrt{1-2x^{2}}"
        ),
        p(r"Let $u=1-2x^{2}$, so $du=-4x\,dx$."),
        p(r"<strong>On $0\le x\le\dfrac{1}{\sqrt{2}}$:</strong> $|x|=x$, and $x\,dx=-\dfrac{du}{4}$."),
        eq(
            r"\int x\sqrt{1-2x^{2}}\,dx"
            r"=-\dfrac{1}{4}\int u^{1/2}\,du"
            r"=-\dfrac{1}{4}\cdot\dfrac{u^{3/2}}{3/2}+C"
            r"=-\dfrac{1}{6}(1-2x^{2})^{3/2}+C"
        ),
        p(r"<strong>On $-\dfrac{1}{\sqrt{2}}\le x\lt 0$:</strong> $|x|=-x$, so the integrand is $-x\sqrt{1-2x^{2}}$. Differentiating the opposite sign gives"),
        eq(
            r"\dfrac{d}{dx}\left(\dfrac{1}{6}(1-2x^{2})^{3/2}\right)"
            r"=-x\sqrt{1-2x^{2}}"
            r"=|x|\sqrt{1-2x^{2}}"
        ),
        p(r"on this interval. The two sides combine as"),
        eq(
            r"\int\sqrt{x^{2}-2x^{4}}\,dx"
            r"=-\dfrac{x}{6|x|}(1-2x^{2})^{3/2}+C"
            r"\qquad(x\neq 0)"
        ),
        p(
            r"with the $x\ge 0$ formula $-\dfrac{1}{6}(1-2x^{2})^{3/2}+C$ also valid at $x=0$."
        ),
        p(
            r"<strong>Answer:</strong> $-\dfrac{1}{6}(1-2x^{2})^{3/2}+C$ for $x\ge 0$, "
            r"and $\dfrac{1}{6}(1-2x^{2})^{3/2}+C$ for $x\lt 0$."
        ),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"Find $\displaystyle\int \dfrac{x^{n-1}(x^{n}-1)}{\sqrt{x^{n}+1}}\,dx$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Assume $n\neq 0$ and $x^{n}+1>0$. Let $u=x^{n}+1$, so $x^{n}=u-1$ and $x^{n-1}\,dx=\dfrac{du}{n}$. Then $x^{n}-1=u-2$."),
        eq(
            r"\int \dfrac{x^{n-1}(x^{n}-1)}{\sqrt{x^{n}+1}}\,dx"
            r"=\dfrac{1}{n}\int (u-2)\,u^{-1/2}\,du"
            r"=\dfrac{1}{n}\int\left(u^{1/2}-2u^{-1/2}\right)\,du"
        ),
        eq(
            r"=\dfrac{1}{n}\left(\dfrac{2}{3}u^{3/2}-4u^{1/2}\right)+C"
            r"=\dfrac{2}{3n}(x^{n}+1)^{3/2}-\dfrac{4}{n}(x^{n}+1)^{1/2}+C"
        ),
        p(r"Factoring $\sqrt{x^{n}+1}$ gives the equivalent form"),
        eq(
            r"\dfrac{2}{3n}\sqrt{x^{n}+1}\,(x^{n}-5)+C"
        ),
        p(
            r"<strong>Answer:</strong> "
            r"$\dfrac{2}{3n}(x^{n}+1)^{3/2}-\dfrac{4}{n}\sqrt{x^{n}+1}+C$."
        ),
        '<h2 class="question">Exercise 2 — Question 3</h2>',
        question_box(
            p(
                r"Find $\displaystyle\int\dfrac{\sqrt{x}}{\sqrt{1+\sqrt{x^{3}}}}\,dx$ "
                r"using the substitution $x=u^{2}$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Take $x\ge 0$ and $u=\sqrt{x}\ge 0$, so $x=u^{2}$ and $dx=2u\,du$. Then $\sqrt{x}=u$ and $\sqrt{x^{3}}=u^{3}$."),
        eq(
            r"\int\dfrac{\sqrt{x}}{\sqrt{1+\sqrt{x^{3}}}}\,dx"
            r"=\int\dfrac{u}{\sqrt{1+u^{3}}}\cdot 2u\,du"
            r"=\int\dfrac{2u^{2}}{\sqrt{1+u^{3}}}\,du"
        ),
        p(r"Now let $y=1+u^{3}$, so $dy=3u^{2}\,du$ and $u^{2}\,du=\dfrac{dy}{3}$."),
        eq(
            r"\int\dfrac{2u^{2}}{\sqrt{1+u^{3}}}\,du"
            r"=\dfrac{2}{3}\int y^{-1/2}\,dy"
            r"=\dfrac{2}{3}\cdot 2y^{1/2}+C"
            r"=\dfrac{4}{3}\sqrt{1+u^{3}}+C"
        ),
        p(r"Returning to $x$, since $u^{3}=x^{3/2}=\sqrt{x^{3}}$,"),
        eq(
            r"\int\dfrac{\sqrt{x}}{\sqrt{1+\sqrt{x^{3}}}}\,dx"
            r"=\dfrac{4}{3}\sqrt{1+\sqrt{x^{3}}}+C"
        ),
        '<h3 class="solution">Alternative (check)</h3>',
        eq(
            r"\dfrac{d}{dx}\left(\dfrac{4}{3}(1+x^{3/2})^{1/2}\right)"
            r"=\dfrac{4}{3}\cdot\dfrac{1}{2}(1+x^{3/2})^{-1/2}\cdot\dfrac{3}{2}x^{1/2}"
            r"=\dfrac{\sqrt{x}}{\sqrt{1+\sqrt{x^{3}}}}"
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Given the graph of $y=f'(x)$, sketch the graph of $y=f(x)$ if $y=f(x)$ "
                r"is discontinuous at $x=3$."
            ),
            figure(q1_fp, "Graph of y = f'(x), touching the x-axis at x=-2, minimum -1 on the y-axis, crossing at x=2, vertical asymptote x=3"),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Read the sign and shape of $f'$ from the graph."),
        p(
            r"• For $x\lt 3$, $f'(x)\le 0$ on $(-\infty,2]$. The graph meets the $x$-axis at $x=-2$ "
            r"with a horizontal tangent and does <em>not</em> change sign, so $x=-2$ is not a turning point of $f$. "
            r"It is a horizontal point of inflexion: $f$ is still decreasing there."
        ),
        p(
            r"• $f'$ then falls to a minimum value $-1$ at the $y$-axis and rises, crossing the $x$-axis at $x=2$. "
            r"So $f'$ changes from negative to positive at $x=2$, and $f$ has a local minimum there."
        ),
        p(
            r"• On $(2,3)$, $f'>0$ and $f'\to +\infty$ as $x\to 3^{-}$. The spike at the dashed line $x=3$ "
            r"is drawn like a non-integrable pole, so $f$ itself becomes vertical: $f\to +\infty$ as $x\to 3^{-}$."
        ),
        p(
            r"• For $x>3$, $f'$ comes down from $+\infty$ and stays positive while decreasing toward the $x$-axis. "
            r"Thus $f$ is increasing and concave down. As $x\to 3^{+}$, $f\to -\infty$."
        ),
        p(
            r"No value of $f$ is given, so each branch may be shifted vertically. "
            r"The discontinuity at $x=3$ is a vertical asymptote separating the two branches. "
            r"One consistent sketch is shown below."
        ),
        figure(q1_f, "Sketch of y = f(x): decreasing with a horizontal inflexion at x=-2, minimum at x=2, vertical asymptote x=3, then increasing"),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"The following diagram shows a graph of the derivative function $f'(x)$. "
                r"Given that $f(0)=2$, sketch the graph of the function $f(x)$."
            ),
            figure(q2_fp, "Graph of f': a line of negative slope through (-1,0) for x<0, ending at a filled dot below the origin; for x>0 a parallel line from an open dot above the origin through (1,0)"),
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"The graph of $f'$ consists of two straight pieces of the same negative slope. "
            r"The left piece crosses the $x$-axis at $x=-1$ and meets $x=0$ at a negative value. "
            r"The right piece starts at a positive value on the $y$-axis (open circle) and crosses the $x$-axis at $x=1$. "
            r"The jumps are equal in size and opposite in sign, so a convenient reading, matching the equal slopes, is"
        ),
        eq(
            r"f'(x)=\begin{cases} -(x+1), & x\lt 0, \\ -(x-1), & x>0. \end{cases}"
        ),
        p(r"Then $f'(x)>0$ for $x\lt -1$, $f'(x)\lt 0$ for $-1\lt x\lt 0$, $f'(x)>0$ for $0\lt x\lt 1$, and $f'(x)\lt 0$ for $x>1$."),
        p(
            r"Also $f''$ is the constant $-1$ on each piece, so $f$ is concave down on $(-\infty,0]$ and on $[0,\infty)$. "
            r"A jump in $f'$ does not stop $f$ being continuous, and $f(0)=2$ fixes the constant on both sides:"
        ),
        eq(r"f(x)=- \dfrac{x^{2}}{2}-x+2 \quad (x\le 0)"),
        eq(r"f(x)=- \dfrac{x^{2}}{2}+x+2 \quad (x\ge 0)"),
        p(r"Stationary points:"),
        p(r"• local maximum at $x=-1$, where $f(-1)=-\dfrac{1}{2}+1+2=\dfrac{5}{2}$;"),
        p(r"• local minimum at $x=0$. The left derivative is $-1$ and the right derivative is $+1$, so the minimum is a corner at $(0,2)$;"),
        p(r"• local maximum at $x=1$, where $f(1)=\dfrac{5}{2}$."),
        p(r"As $x\to\pm\infty$, $f(x)\to-\infty$."),
        figure(q2_f, "Sketch of f: concave-down arcs, maxima at x=-1 and x=1 of height 5/2, corner minimum at (0,2)"),
        p(
            r"If the unlabelled intercepts of $f'$ are some other opposite pair $\pm c$ with $c>0$, "
            r"the shape is the same and the two maxima are both at height $2+\dfrac{c}{2}$."
        ),
        '<h2 class="question">Exercise 3 — Question 3</h2>',
        question_box(
            p(
                r"The derivative function $f'(x)$ of a function $f(x)$ is shown. "
                r"Sketch the curve $y=f(x)$, if $f(0)\lt 0$ and $y=f(x)$ is a continuous function."
            ),
            figure(q3_fp, "Graph of f': negative and decreasing to -1 as x approaches 0 from the left; for x>0, starts at 1, rises to a hump just right of x=1, then falls toward the x-axis from above"),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"From the graph of $f'$:"),
        p(r"• $f'(x)\lt 0$ for $x\lt 0$, and $f'(x)$ is decreasing on the left branch, so $f$ is decreasing and concave down for $x\lt 0$;"),
        p(r"• $f'$ jumps at $x=0$, from about $-1$ on the left to $1$ on the right;"),
        p(r"• $f'(x)>0$ for $x>0$, so $f$ is increasing for $x>0$;"),
        p(
            r"• on the right, $f'$ rises to a maximum a little to the right of $x=1$ and then falls toward $0$ from above. "
            r"So $f$ is concave up and then concave down, with a point of inflexion where $f'$ is greatest. "
            r"The flattening of $f'$ means $f$ increases toward a horizontal asymptote."
        ),
        p(
            r"Continuity and $f(0)\lt 0$ put a corner minimum on the negative $y$-axis: "
            r"$f$ arrives with negative slope and leaves with positive slope. "
            r"On the left, $f$ comes down from above the $x$-axis (so there is one negative $x$-intercept). "
            r"On the right, $f$ rises from that negative value, crosses the $x$-axis once, and flattens."
        ),
        p(
            r"The exact heights are not determined, only the sign of $f(0)$ and the shape of $f'$. "
            r"The sketch uses one vertical placement consistent with those conditions."
        ),
        figure(q3_f, "Sketch of continuous f with f(0)<0: decreasing into a corner minimum below the x-axis, then increasing and flattening"),
    ]
