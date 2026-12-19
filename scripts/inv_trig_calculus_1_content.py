"""Calculus of Inverse Trigonometric Functions (I) — PDF 20261220093912."""

from __future__ import annotations


def p(text: str) -> str:
    return f"<p>{text}</p>"


def eq(latex: str) -> str:
    return f'<p class="display-math">$${latex}$$</p>'


def question_box(*parts: str) -> str:
    return f'<aside class="question-box">{"".join(parts)}</aside>'


def inv_trig_calculus_1_blocks() -> list[str]:
    return [
        '<h1 class="section">Calculus of Inverse Trigonometric Functions (I)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(p(r"Prove that $\dfrac{d}{dx}\bigl(\cot^{-1} x\bigr)=-\dfrac{1}{1+x^2}$.")),
        '<h3 class="solution">Solution</h3>',
        p(r"Let $y=\cot^{-1} x$, so $\cot y=x$ and $y\in(0,\pi)$."),
        eq(r"-\operatorname{cosec}^2 y\cdot\dfrac{dy}{dx}=1"),
        eq(
            r"\dfrac{dy}{dx}=-\dfrac{1}{\operatorname{cosec}^2 y}"
            r"=-\dfrac{1}{1+\cot^2 y}"
            r"=-\dfrac{1}{1+x^2}"
        ),
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(r"Prove that $\dfrac{d}{dx}\bigl(\sec^{-1} x\bigr)=\dfrac{1}{|x|\sqrt{x^2-1}}$.")
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Let $y=\sec^{-1} x$, so $\sec y=x$ with $y\in[0,\pi]\setminus\{\pi/2\}$."),
        eq(r"\sec y\tan y\cdot\dfrac{dy}{dx}=1\quad\Rightarrow\quad\dfrac{dy}{dx}=\dfrac{1}{\sec y\tan y}"),
        p(r"Now $\tan y=\sqrt{\sec^2 y-1}=\sqrt{x^2-1}$ on the principal branch with $\tan y\ge 0$, and accounting for the sign via $|x|=\lvert\sec y\rvert$:"),
        eq(r"\dfrac{dy}{dx}=\dfrac{1}{|x|\sqrt{x^2-1}}"),
        '<h2 class="question">Exercise 1 — Question 3</h2>',
        question_box(
            p(
                r"Prove that $\dfrac{d}{dx}\bigl(\operatorname{cosec}^{-1} x\bigr)"
                r"=-\dfrac{1}{|x|\sqrt{x^2-1}}$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Let $y=\operatorname{cosec}^{-1} x$, so $\operatorname{cosec} y=x$."),
        eq(
            r"-\operatorname{cosec} y\cot y\cdot\dfrac{dy}{dx}=1"
            r"\quad\Rightarrow\quad "
            r"\dfrac{dy}{dx}=-\dfrac{1}{\operatorname{cosec} y\cot y}"
            r"=-\dfrac{1}{|x|\sqrt{x^2-1}}"
        ),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"(a) Use mathematical induction to prove that for $n\in\mathbb{Z}^+$ and $x>0$,"
            ),
            eq(
                r"\sum_{r=1}^{n}\tan^{-1}\!\left(\dfrac{x}{1+r(r-1)x^2}\right)=\tan^{-1}(nx)"
            ),
            p(
                r"(b) Hence show that "
                r"$\displaystyle\sum_{r=1}^{n}\dfrac{1-r(r-1)x^2}{\bigl(1+r(r-1)x^2\bigr)^2+x^2}"
                r"=\dfrac{n}{1+n^2 x^2}$."
            ),
            p(
                r"(c) Evaluate "
                r"$\displaystyle\sum_{r=1}^{n}\dfrac{1-r(r-1)}{\bigl(1+r(r-1)\bigr)^2+1}$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"<strong>Base $n=1$:</strong> $\tan^{-1}\!\left(\dfrac{x}{1}\right)=\tan^{-1} x$. True."),
        p(
            r"<strong>Inductive step:</strong> assume true for $n=k$. For $n=k+1$, the left side is "
            r"$\tan^{-1}(kx)+\tan^{-1}\!\left(\dfrac{x}{1+(k+1)kx^2}\right)$."
        ),
        p(r"Using $\tan^{-1} A+\tan^{-1} B=\tan^{-1}\!\left(\dfrac{A+B}{1-AB}\right)$ (valid for $A,B>0$ with $AB<1$ or by continuity for the telescoping form):"),
        eq(
            r"\dfrac{kx+\dfrac{x}{1+(k+1)kx^2}}{1-kx\cdot\dfrac{x}{1+(k+1)kx^2}}"
            r"=\dfrac{kx\bigl(1+(k+1)kx^2\bigr)+x}{1+(k+1)kx^2-kx\cdot x}"
            r"=(k+1)x"
        ),
        p(r"so the sum equals $\tan^{-1}\bigl((k+1)x\bigr)$. By induction the result holds for all $n\ge 1$."),
        p(
            r"(Alternatively: each term is $\tan^{-1}(rx)-\tan^{-1}\bigl((r-1)x\bigr)$, which telescopes.)"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Differentiate both sides of (a) with respect to $x$:"),
        eq(
            r"\sum_{r=1}^{n}\dfrac{1}{1+\left(\dfrac{x}{1+r(r-1)x^2}\right)^2}"
            r"\cdot\dfrac{d}{dx}\left(\dfrac{x}{1+r(r-1)x^2}\right)"
            r"=\dfrac{n}{1+n^2 x^2}"
        ),
        p(r"Simplifying the general term gives"),
        eq(
            r"\sum_{r=1}^{n}\dfrac{1-r(r-1)x^2}{\bigl(1+r(r-1)x^2\bigr)^2+x^2}"
            r"=\dfrac{n}{1+n^2 x^2}"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Put $x=1$ in (b):"),
        eq(
            r"\sum_{r=1}^{n}\dfrac{1-r(r-1)}{\bigl(1+r(r-1)\bigr)^2+1}"
            r"=\dfrac{n}{1+n^2}"
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(r"(a) Show that $\dfrac{d}{dx}\bigl[\tan^{-1}(\cot x)\bigr]=-1$."),
            p(
                r"(b) Show that $\dfrac{d}{dx}\bigl[\cos^{-1}(\sin x)\bigr]=-1$, "
                r"provided $\cos x>0$."
            ),
            p(
                r"(c) Explain why pieces of $y=\cos^{-1}(\sin x)-\tan^{-1}(\cot x)$ are "
                r"horizontal for $\cos x>0$, and find the constant value when"
            ),
            p(r"(i) $x$ is in the first quadrant;"),
            p(r"(ii) $x$ is in the fourth quadrant."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\dfrac{d}{dx}\tan^{-1}(\cot x)"
            r"=\dfrac{1}{1+\cot^2 x}\cdot(-\operatorname{cosec}^2 x)"
            r"=\sin^2 x\cdot(-\operatorname{cosec}^2 x)=-1"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\dfrac{d}{dx}\cos^{-1}(\sin x)"
            r"=-\dfrac{1}{\sqrt{1-\sin^2 x}}\cdot\cos x"
            r"=-\dfrac{\cos x}{|\cos x|}"
        ),
        p(r"When $\cos x>0$, this equals $-1$."),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"From (a) and (b), when $\cos x>0$ both derivatives are $-1$, so $y'=0$ and $y$ is constant on each such interval."),
        p(r"(i) First quadrant, e.g. $x=\pi/4$:"),
        eq(
            r"y=\cos^{-1}\!\left(\dfrac{1}{\sqrt{2}}\right)-\tan^{-1}(1)"
            r"=\dfrac{\pi}{4}-\dfrac{\pi}{4}=0"
        ),
        p(r"(ii) Fourth quadrant, e.g. $x=-\pi/4$ (where $\cos>0$):"),
        eq(
            r"y=\cos^{-1}\!\left(-\dfrac{1}{\sqrt{2}}\right)-\tan^{-1}(-1)"
            r"=\dfrac{3\pi}{4}-\left(-\dfrac{\pi}{4}\right)=\pi"
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"If $y=\tan\bigl(n\tan^{-1} x\bigr)$, show that "
                r"$(1+x^2)y''=2(ny-x)y'$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Let $\theta=\tan^{-1} x$, so $y=\tan(n\theta)$ and $x=\tan\theta$."),
        eq(
            r"y'=\sec^2(n\theta)\cdot\dfrac{n}{1+x^2}"
            r"=n\dfrac{1+y^2}{1+x^2}"
        ),
        p(r"Differentiate again:"),
        eq(
            r"y''=n\cdot\dfrac{2y\,y'(1+x^2)-(1+y^2)\cdot 2x}{(1+x^2)^2}"
        ),
        p(r"Multiply by $1+x^2$ and rearrange using $y'=\dfrac{n(1+y^2)}{1+x^2}$ to obtain"),
        eq(r"(1+x^2)y''=2(ny-x)y'"),
    ]
