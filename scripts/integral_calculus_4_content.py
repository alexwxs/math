"""Integral Calculus (IV) — Year 12 (A1) Optional Challenging Questions."""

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


def integral_calculus_4_blocks() -> list[str]:
    graph = "/year12/media/ic4_ex2_q2_f.png"
    reflect = "/year12/media/ic4_ex3_q1_reflect.png"
    areas = "/year12/media/ic4_ex3_q2_areas.png"
    return [
        '<h1 class="section">Integral Calculus (IV)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"(a) Show that "
                r"$\displaystyle\int_1^2 (2-x)\sqrt{(x-1)^3}\,dx=\dfrac{4}{35}$."
            ),
            p(
                r"(b) Evaluate, using the substitution $x=u^3-1$, "
                r"$\displaystyle\int_0^7 \dfrac{x^2}{\sqrt[3]{x+1}}\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"Put $u=x-1$, so $x=u+1$ and $dx=du$. When $x=1$, $u=0$; when $x=2$, $u=1$."),
        eq(
            r"(2-x)\sqrt{(x-1)^3}"
            r"=(1-u)\,u^{3/2}"
            r"=u^{3/2}-u^{5/2}"
        ),
        eq(
            r"\int_1^2 (2-x)\sqrt{(x-1)^3}\,dx"
            r"=\int_0^1\bigl(u^{3/2}-u^{5/2}\bigr)\,du"
            r"=\Bigl[\tfrac{2}{5}u^{5/2}-\tfrac{2}{7}u^{7/2}\Bigr]_0^1"
        ),
        eq(
            r"=\frac{2}{5}-\frac{2}{7}"
            r"=\frac{14-10}{35}"
            r"=\frac{4}{35}"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"Put $x=u^3-1$, so $dx=3u^2\,du$ and $\sqrt[3]{x+1}=u$ (take $u>0$). "
            r"When $x=0$, $u=1$; when $x=7$, $u=2$."
        ),
        eq(r"x^2=(u^3-1)^2=u^6-2u^3+1"),
        eq(
            r"\int_0^7\frac{x^2}{\sqrt[3]{x+1}}\,dx"
            r"=\int_1^2\frac{u^6-2u^3+1}{u}\cdot 3u^2\,du"
            r"=\int_1^2 3\bigl(u^7-2u^4+u\bigr)\,du"
        ),
        eq(
            r"=\Bigl[\frac{3u^8}{8}-\frac{6u^5}{5}+\frac{3u^2}{2}\Bigr]_1^2"
        ),
        p(r"At $u=2$:"),
        eq(
            r"\frac{3\cdot 256}{8}-\frac{6\cdot 32}{5}+\frac{3\cdot 4}{2}"
            r"=96-\frac{192}{5}+6"
            r"=\frac{318}{5}"
        ),
        p(r"At $u=1$:"),
        eq(
            r"\frac{3}{8}-\frac{6}{5}+\frac{3}{2}"
            r"=\frac{15}{8}-\frac{6}{5}"
            r"=\frac{27}{40}"
        ),
        eq(
            r"\frac{318}{5}-\frac{27}{40}"
            r"=\frac{2544-27}{40}"
            r"=\frac{2517}{40}"
        ),
        p(r"<strong>Answer:</strong> $\dfrac{2517}{40}$."),
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"(a) Evaluate $\displaystyle\int_3^8\dfrac{x}{(x+1)-\sqrt{x+1}}\,dx$, "
                r"using the substitution $x+1=u^2$."
            ),
            p(
                r"(b) Evaluate $\displaystyle\int_1^{49}\dfrac{1}{\sqrt{x}\sqrt{1+\sqrt{x}}}\,dx$, "
                r"using the substitution $u=1+\sqrt{x}$, expressing the answer in the simplest surd."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"Put $x+1=u^2$ with $u>0$, so $x=u^2-1$ and $dx=2u\,du$. "
            r"When $x=3$, $u=2$; when $x=8$, $u=3$."
        ),
        eq(
            r"\int_3^8\frac{x}{(x+1)-\sqrt{x+1}}\,dx"
            r"=\int_2^3\frac{u^2-1}{u^2-u}\cdot 2u\,du"
        ),
        p(r"Since $u^2-1=(u-1)(u+1)$ and $u^2-u=u(u-1)$, for $u\neq 1$,"),
        eq(
            r"\frac{u^2-1}{u(u-1)}\cdot 2u=2(u+1)"
        ),
        eq(
            r"\int_2^3 2(u+1)\,du"
            r"=\bigl[u^2+2u\bigr]_2^3"
            r"=(9+6)-(4+4)"
            r"=7"
        ),
        p(r"<strong>Answer:</strong> $7$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"Put $u=1+\sqrt{x}$, so $\sqrt{x}=u-1$, $x=(u-1)^2$ and $dx=2(u-1)\,du$. "
            r"When $x=1$, $u=2$; when $x=49$, $u=8$."
        ),
        eq(
            r"\int_1^{49}\frac{1}{\sqrt{x}\sqrt{1+\sqrt{x}}}\,dx"
            r"=\int_2^8\frac{2(u-1)}{(u-1)\sqrt{u}}\,du"
            r"=\int_2^8 2u^{-1/2}\,du"
            r"=\bigl[4\sqrt{u}\bigr]_2^8"
        ),
        eq(
            r"=4\sqrt{8}-4\sqrt{2}"
            r"=4\cdot 2\sqrt{2}-4\sqrt{2}"
            r"=4\sqrt{2}"
        ),
        p(r"<strong>Answer:</strong> $4\sqrt{2}$."),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(r"(a) (i) Show that $f(x)=x\sqrt{4-x^2}$ is an odd function."),
            p(
                r"(ii) Hence, without finding any primitives, evaluate "
                r"$\displaystyle\int_{-2}^{2}\bigl(x\sqrt{4-x^2}-\sqrt{4-x^2}\bigr)\,dx$, "
                r"giving reasons."
            ),
            p(
                r"(b) Use the substitution $u=3-x$ to help explain why the value of "
                r"$\displaystyle\int_0^6 (3-x)\sqrt{6x-x^2}\,dx$ is $0$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"(i) The expression under the square root requires $-2\le x\le 2$, which is symmetric about $0$. On that domain,"),
        eq(
            r"f(-x)=(-x)\sqrt{4-(-x)^2}=-x\sqrt{4-x^2}=-f(x)"
        ),
        p(r"So $f$ is odd."),
        p(r"(ii) Split the integral:"),
        eq(
            r"\int_{-2}^{2}\bigl(x\sqrt{4-x^2}-\sqrt{4-x^2}\bigr)\,dx"
            r"=\int_{-2}^{2}x\sqrt{4-x^2}\,dx-\int_{-2}^{2}\sqrt{4-x^2}\,dx"
        ),
        p(
            r"The integrand $x\sqrt{4-x^2}$ is the odd function $f$, and it is continuous on $[-2,2]$, "
            r"so its integral over $[-2,2]$ is $0$."
        ),
        p(
            r"The graph of $y=\sqrt{4-x^2}$ is the upper semicircle of radius $2$ centred at the origin. "
            r"Its area is $\tfrac12\pi\cdot 2^2=2\pi$. That function is even, and the integral of an even "
            r"continuous function may equally be read as this area. Therefore"
        ),
        eq(
            r"\int_{-2}^{2}\bigl(x\sqrt{4-x^2}-\sqrt{4-x^2}\bigr)\,dx"
            r"=0-2\pi=-2\pi"
        ),
        p(r"<strong>Answer:</strong> $-2\pi$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Let $I=\displaystyle\int_0^6 (3-x)\sqrt{6x-x^2}\,dx$. Put $u=3-x$, so $x=3-u$ and $dx=-du$."),
        p(r"When $x=0$, $u=3$; when $x=6$, $u=-3$. Also"),
        eq(
            r"6x-x^2=6(3-u)-(3-u)^2"
            r"=18-6u-(9-6u+u^2)"
            r"=9-u^2"
        ),
        eq(
            r"I=\int_3^{-3} u\sqrt{9-u^2}\,(-du)"
            r"=\int_{-3}^{3} u\sqrt{9-u^2}\,du"
        ),
        p(
            r"The integrand $g(u)=u\sqrt{9-u^2}$ is continuous on $[-3,3]$ and odd, because "
            r"$g(-u)=-g(u)$. The integral of a continuous odd function over an interval symmetric "
            r"about $0$ is $0$. Hence $I=0$."
        ),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"(a) Find $\dfrac{d}{dx}\displaystyle\int_x^{2}(7-6t)^4\,dt$."
            ),
            p(
                r"(b) The graph of $y=f(x)$ is shown for $0\le x\le 9$. If "
                r"$F(x)=\displaystyle\int_0^x f(t)\,dt$, find"
            ),
            figure(
                graph,
                "Graph of y=f(x) on [0,9]: from (0,2) to (2,-2), horizontal to (3,-2), then to (9,4)",
            ),
            p(r"(i) The values of $x$ for which $F(x)=0$;"),
            p(r"(ii) The coordinates of any stationary points of $F(x)$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"Write the integral with a variable upper limit:"),
        eq(
            r"\int_x^{2}(7-6t)^4\,dt=-\int_2^x (7-6t)^4\,dt"
        ),
        p(r"Differentiate by the Fundamental Theorem of Calculus:"),
        eq(
            r"\frac{d}{dx}\int_x^{2}(7-6t)^4\,dt=-(7-6x)^4"
        ),
        p(r"<strong>Answer:</strong> $-(7-6x)^4$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Reading the graph, $f$ is the continuous piecewise-linear function"),
        eq(
            r"f(x)=\begin{cases}"
            r"2-2x,& 0\le x\le 2,\\"
            r"-2,& 2\le x\le 3,\\"
            r"x-5,& 3\le x\le 9."
            r"\end{cases}"
        ),
        p(
            r"It crosses the $x$-axis at $x=1$ and $x=5$. Since $F(0)=0$ and $F'(x)=f(x)$, "
            r"the value of $F$ is the signed area under $f$ from $0$."
        ),
        p(r"(i) Compute the signed area piece by piece."),
        p(
            r"On $[0,1]$, $f$ forms a triangle of base $1$ and height $2$, so $F(1)=1$. "
            r"On $[1,2]$ the triangle below the axis has area $1$, so $F(2)=1-1=0$. "
            r"On $[2,3]$ the rectangle of height $-2$ and width $1$ contributes $-2$, so $F(3)=-2$. "
            r"On $[3,5]$ the triangle of base $2$ and height $2$ below the axis contributes $-2$, so $F(5)=-4$."
        ),
        p(r"For $5\le x\le 9$, the added area is the triangle of base $x-5$ and height $x-5$:"),
        eq(r"F(x)=-4+\frac12(x-5)^2"),
        p(r"Set $F(x)=0$:"),
        eq(r"\frac12(x-5)^2=4\qquad\Rightarrow\qquad (x-5)^2=8\qquad\Rightarrow\qquad x=5+2\sqrt{2}"),
        p(
            r"(The root $5-2\sqrt{2}$ is less than $5$, so it is not in the interval where this formula applies. "
            r"On $(2,5)$, $F$ falls from $0$ to $-4$ and does not return to $0$.)"
        ),
        p(
            r"Thus $F(x)=0$ at the start, again where the first two triangles cancel, and once more on the rising part:"
        ),
        p(r"<strong>Answer:</strong> $x=0$, $x=2$ and $x=5+2\sqrt{2}$."),
        p(r"(ii) Stationary points occur where $F'(x)=f(x)=0$, that is at $x=1$ and $x=5$."),
        p(
            r"$f$ changes from positive to negative at $x=1$, so $F$ has a local maximum there, "
            r"with $F(1)=1$. "
            r"$f$ changes from negative to positive at $x=5$, so $F$ has a local minimum there, "
            r"with $F(5)=-4$."
        ),
        p(
            r"<strong>Answer:</strong> local maximum $(1,1)$; local minimum $(5,-4)$."
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"(a) Prove that "
                r"$\displaystyle\int_0^a f(x)\,dx=\int_0^a f(a-x)\,dx$."
            ),
            p(
                r"(b) Use a positive curve to illustrate the geometrical significance of this property."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"In the right-hand integral put $u=a-x$, so $dx=-du$. When $x=0$, $u=a$; when $x=a$, $u=0$."),
        eq(
            r"\int_0^a f(a-x)\,dx"
            r"=\int_a^0 f(u)\,(-du)"
            r"=\int_0^a f(u)\,du"
            r"=\int_0^a f(x)\,dx"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        figure(
            reflect,
            "A positive curve y=f(x) and its reflection y=f(a-x) in the line x=a/2",
        ),
        p(
            r"The graph of $y=f(a-x)$ is the reflection of $y=f(x)$ in the line $x=a/2$. "
            r"Reflection preserves area, so the region under $y=f(x)$ from $0$ to $a$ has the same "
            r"area as the region under $y=f(a-x)$ from $0$ to $a$."
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"(a) Prove that "
                r"$\displaystyle\int_{-a}^{a} f(x)\,dx"
                r"=\int_0^{a} f(x)\,dx+\int_0^{a} f(-x)\,dx$."
            ),
            p(
                r"(b) Use a positive curve to illustrate the geometrical significance of this property."
            ),
            p(
                r"(c) Prove that $\displaystyle\int_{-a}^{a} f(x)\,dx=2\int_0^{a} f(x)\,dx$ "
                r"when $f(-x)=f(x)$, i.e. $f(x)$ is even."
            ),
            p(
                r"(d) Prove that $\displaystyle\int_{-a}^{a} f(x)\,dx=0$ "
                r"when $f(-x)=-f(x)$, i.e. $f(x)$ is odd."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"Split the integral at $0$:"),
        eq(
            r"\int_{-a}^{a} f(x)\,dx"
            r"=\int_{-a}^{0} f(x)\,dx+\int_0^{a} f(x)\,dx"
        ),
        p(r"In the first integral put $t=-x$, so $dx=-dt$. When $x=-a$, $t=a$; when $x=0$, $t=0$."),
        eq(
            r"\int_{-a}^{0} f(x)\,dx"
            r"=\int_{a}^{0} f(-t)\,(-dt)"
            r"=\int_0^{a} f(-t)\,dt"
            r"=\int_0^{a} f(-x)\,dx"
        ),
        p(r"Adding the piece from $0$ to $a$ gives"),
        eq(
            r"\int_{-a}^{a} f(x)\,dx"
            r"=\int_0^{a} f(x)\,dx+\int_0^{a} f(-x)\,dx"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        figure(
            areas,
            "Positive curve on [-a,a]: left-hand area matches the area under y=f(-x) on [0,a]",
        ),
        p(
            r"The integral from $-a$ to $a$ is the signed area under $y=f(x)$ on the whole interval. "
            r"The part on $[0,a]$ is $\displaystyle\int_0^a f(x)\,dx$."
        ),
        p(
            r"The graph of $y=f(-x)$ for $0\le x\le a$ is the reflection, across the $y$-axis, of the "
            r"part of $y=f(x)$ on $[-a,0]$. Reflection preserves area, so "
            r"$\displaystyle\int_0^a f(-x)\,dx$ equals the area under $f$ on $[-a,0]$. "
            r"Adding that area to the area on $[0,a]$ recovers the area from $-a$ to $a$."
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"If $f$ is even, then $f(-x)=f(x)$. Part (a) gives"),
        eq(
            r"\int_{-a}^{a} f(x)\,dx"
            r"=\int_0^{a} f(x)\,dx+\int_0^{a} f(x)\,dx"
            r"=2\int_0^{a} f(x)\,dx"
        ),
        p(
            r"Geometrically, an even graph is symmetric about the $y$-axis, so the areas on $[-a,0]$ "
            r"and $[0,a]$ are equal."
        ),
        '<h3 class="solution">Solution (d)</h3>',
        p(r"If $f$ is odd, then $f(-x)=-f(x)$. Part (a) gives"),
        eq(
            r"\int_{-a}^{a} f(x)\,dx"
            r"=\int_0^{a} f(x)\,dx+\int_0^{a}\bigl(-f(x)\bigr)\,dx"
            r"=0"
        ),
        p(
            r"Geometrically, the areas on either side of the $y$-axis are equal in size and opposite "
            r"in sign, so they cancel."
        ),
    ]
