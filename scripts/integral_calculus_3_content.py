"""Integral Calculus (III) — Year 12 (A1) Optional Challenging Questions."""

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


def integral_calculus_3_blocks() -> list[str]:
    area = "/year12/media/ic3_ex1_q2_area.png"
    return [
        '<h1 class="section">Integral Calculus (III)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(r"The derivative of the function $U(x)$ is $u(x)$."),
            p(
                r"(a) Find $V'(x)$ where "
                r"$V(x)=(a-x)U(x)+\displaystyle\int_0^x U(t)\,dt$ and $a$ is a constant."
            ),
            p(
                r"(b) Hence, prove that "
                r"$\displaystyle\int_0^a U(x)\,dx = aU(0)+\int_0^a (a-x)u(x)\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"Differentiate by the product rule and the Fundamental Theorem of Calculus:"),
        eq(
            r"V'(x)"
            r"=-U(x)+(a-x)U'(x)+\frac{d}{dx}\int_0^x U(t)\,dt"
        ),
        eq(r"=-U(x)+(a-x)u(x)+U(x)=(a-x)u(x)"),
        p(r"<strong>Answer:</strong> $V'(x)=(a-x)u(x)$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Integrate the result of (a) from $0$ to $a$:"),
        eq(
            r"\int_0^a V'(x)\,dx=\int_0^a (a-x)u(x)\,dx"
        ),
        eq(r"V(a)-V(0)=\int_0^a (a-x)u(x)\,dx"),
        p(r"The endpoint values are"),
        eq(
            r"V(a)=(a-a)U(a)+\int_0^a U(t)\,dt=\int_0^a U(x)\,dx"
        ),
        eq(r"V(0)=(a-0)U(0)+\int_0^0 U(t)\,dt=aU(0)"),
        p(r"Therefore"),
        eq(
            r"\int_0^a U(x)\,dx-aU(0)=\int_0^a (a-x)u(x)\,dx"
        ),
        eq(
            r"\int_0^a U(x)\,dx=aU(0)+\int_0^a (a-x)u(x)\,dx"
        ),
        # ---------- Exercise 1 Question 2 ----------
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"Given that $F(x)$ is a primitive function of $f(x)$, i.e. $F'(x)=f(x)$, "
                r"use the following steps to prove the Fundamental Theorem of Calculus:"
            ),
            p(r"Integral version:"),
            eq(r"\int_a^b f(x)\,dx=\bigl[F(x)\bigr]_a^b=F(b)-F(a)."),
            p(r"Differential version:"),
            eq(r"\frac{d}{dx}\int_a^x f(t)\,dt=f(x)."),
            p(
                r"(a) Given $y=f(x)\ge 0$, $a\le x\le b$, let $A$ be the area under the curve "
                r"from $a$ to $b$, and $A(x)$ be the area function under the curve of $f(x)$ "
                r"from $a$ to $x$. Prove that $A(a)=0$ and $A(b)=A$."
            ),
            p(r"(b) Prove that $A'(x)=f(x)$."),
            p(r"(c) Hence, prove that $\displaystyle\int_a^b f(x)\,dx=F(b)-F(a)$."),
            p(
                r"(d) Also prove that "
                r"$\dfrac{d}{dx}\displaystyle\int_a^x f(t)\,dt=f(x)$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        figure(
            area,
            "Area A(x) under y=f(x) from a to x, with a strip of width h",
        ),
        p(r"By definition of the area function,"),
        eq(r"A(x)=\int_a^x f(t)\,dt,\qquad A=\int_a^b f(t)\,dt"),
        p(
            r"At the lower limit the region has width zero, so $A(a)=\displaystyle\int_a^a f(t)\,dt=0$. "
            r"At the upper limit, $A(b)$ is the area from $a$ to $b$, so $A(b)=A$."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"Take $f$ continuous on $[a,b]$, as required for the area under the curve to be well defined. "
            r"Fix $x$ with $a\le x\lt b$, and let $h>0$ be small enough that $x+h\le b$."
        ),
        p(
            r"On the closed interval $[x,x+h]$, $f$ attains a minimum value $m$ and a maximum value $M$. "
            r"The strip between $x$ and $x+h$ then has area between $mh$ and $Mh$:"
        ),
        eq(r"mh\le A(x+h)-A(x)\le Mh"),
        p(r"Divide by $h>0$:"),
        eq(r"m\le \frac{A(x+h)-A(x)}{h}\le M"),
        p(
            r"As $h\to 0^+$, continuity forces $m\to f(x)$ and $M\to f(x)$, so the difference quotient "
            r"tends to $f(x)$. For $h\to 0^-$ the inequalities reverse when dividing by $h$, and the same "
            r"squeeze gives the left-hand derivative. Hence $A'(x)=f(x)$."
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"From (b), $A'(x)=f(x)=F'(x)$, so $A(x)$ and $F(x)$ differ by a constant:"),
        eq(r"A(x)=F(x)+C"),
        p(r"Put $x=a$. Part (a) gives $A(a)=0$, so"),
        eq(r"0=F(a)+C\qquad\Rightarrow\qquad C=-F(a)"),
        eq(r"A(x)=F(x)-F(a)"),
        p(r"Now put $x=b$. Since $A(b)=A=\displaystyle\int_a^b f(x)\,dx$,"),
        eq(r"\int_a^b f(x)\,dx=F(b)-F(a)=\bigl[F(x)\bigr]_a^b"),
        '<h3 class="solution">Solution (d)</h3>',
        p(r"Replace the upper limit $b$ in (c) by a variable $x$:"),
        eq(r"\int_a^x f(t)\,dt=F(x)-F(a)"),
        p(r"Differentiate both sides with respect to $x$. The right side has derivative $F'(x)=f(x)$, so"),
        eq(r"\frac{d}{dx}\int_a^x f(t)\,dt=f(x)"),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"Find the value of $k$ if "
                r"$\displaystyle\int_{-1}^{2}(3x^2+4x+k)\,dx=30$."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        eq(
            r"\int_{-1}^{2}(3x^2+4x+k)\,dx"
            r"=\Bigl[x^3+2x^2+kx\Bigr]_{-1}^{2}"
        ),
        eq(
            r"=\bigl(8+8+2k\bigr)-\bigl(-1+2-k\bigr)"
            r"=16+2k-(1-k)"
            r"=15+3k"
        ),
        p(r"Set this equal to $30$:"),
        eq(r"15+3k=30\qquad\Rightarrow\qquad 3k=15\qquad\Rightarrow\qquad k=5"),
        p(r"<strong>Answer:</strong> $k=5$."),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"If $\displaystyle\int_1^5 f(x)\,dx=3$, find "
                r"$\displaystyle\int_1^5\bigl[2f(x)+1\bigr]\,dx$."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        eq(
            r"\int_1^5\bigl[2f(x)+1\bigr]\,dx"
            r"=2\int_1^5 f(x)\,dx+\int_1^5 1\,dx"
            r"=2\cdot 3+\bigl[x\bigr]_1^5"
            r"=6+(5-1)"
            r"=10"
        ),
        p(r"<strong>Answer:</strong> $10$."),
        '<h2 class="question">Exercise 2 — Question 3</h2>',
        question_box(
            p(r"Prove the linear properties of definite integral:"),
            eq(r"\int_a^b kf(x)\,dx=k\int_a^b f(x)\,dx,"),
            eq(
                r"\int_a^b\bigl[f(x)+g(x)\bigr]\,dx"
                r"=\int_a^b f(x)\,dx+\int_a^b g(x)\,dx."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let $F'=f$ and $G'=g$. By the integral form of the Fundamental Theorem of Calculus "
            r"(Exercise 1),"
        ),
        eq(
            r"\int_a^b kf(x)\,dx"
            r"=\bigl[kF(x)\bigr]_a^b"
            r"=k\bigl(F(b)-F(a)\bigr)"
            r"=k\int_a^b f(x)\,dx"
        ),
        eq(
            r"\int_a^b\bigl[f(x)+g(x)\bigr]\,dx"
            r"=\bigl[F(x)+G(x)\bigr]_a^b"
            r"=\bigl(F(b)-F(a)\bigr)+\bigl(G(b)-G(a)\bigr)"
        ),
        eq(
            r"=\int_a^b f(x)\,dx+\int_a^b g(x)\,dx"
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Evaluate $\displaystyle\int_0^1\dfrac{2-x}{(2+x)^3}\,dx$ using the substitution "
                r"$x=u-2$."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Put $x=u-2$, so $u=x+2$ and $dx=du$. When $x=0$, $u=2$; when $x=1$, $u=3$."),
        eq(
            r"\frac{2-x}{(2+x)^3}"
            r"=\frac{2-(u-2)}{u^3}"
            r"=\frac{4-u}{u^3}"
            r"=4u^{-3}-u^{-2}"
        ),
        eq(
            r"\int_0^1\frac{2-x}{(2+x)^3}\,dx"
            r"=\int_2^3\bigl(4u^{-3}-u^{-2}\bigr)\,du"
            r"=\Bigl[-2u^{-2}+u^{-1}\Bigr]_2^3"
        ),
        eq(
            r"=\Bigl(-\frac{2}{9}+\frac{1}{3}\Bigr)-\Bigl(-\frac{2}{4}+\frac{1}{2}\Bigr)"
            r"=\frac{1}{9}-0"
            r"=\frac{1}{9}"
        ),
        p(r"<strong>Answer:</strong> $\dfrac{1}{9}$."),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"Use the substitution $u=1-x^2$ to evaluate "
                r"$\displaystyle\int_2^3\dfrac{2x}{(1-x^2)^2}\,dx$."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Put $u=1-x^2$. Then $du=-2x\,dx$, so $2x\,dx=-du$."),
        p(r"When $x=2$, $u=-3$; when $x=3$, $u=-8$."),
        eq(
            r"\int_2^3\frac{2x}{(1-x^2)^2}\,dx"
            r"=\int_{-3}^{-8}\frac{-1}{u^2}\,du"
            r"=\int_{-8}^{-3}u^{-2}\,du"
            r"=\Bigl[-u^{-1}\Bigr]_{-8}^{-3}"
        ),
        eq(
            r"=-\frac{1}{-3}-\Bigl(-\frac{1}{-8}\Bigr)"
            r"=\frac{1}{3}-\frac{1}{8}"
            r"=\frac{5}{24}"
        ),
        p(r"<strong>Answer:</strong> $\dfrac{5}{24}$."),
    ]
