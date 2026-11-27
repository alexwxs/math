"""Calculus of Trigonometric Functions (III) — from worksheet PDF 20261127202139."""

from __future__ import annotations


def p(text: str) -> str:
    return f"<p>{text}</p>"


def eq(latex: str) -> str:
    return f'<p class="display-math">$${latex}$$</p>'


def question_box(*parts: str) -> str:
    return f'<aside class="question-box">{"".join(parts)}</aside>'


def trig_calculus_3_blocks() -> list[str]:
    return [
        '<h1 class="section">Calculus of Trigonometric Functions (III)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 Q1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(r"(a) (i) Evaluate $\displaystyle\int \sec x\,dx$."),
            p(r"(ii) Hence integrate $\sec(ax+b)$."),
            p(r"(b) (i) Evaluate $\displaystyle\int \operatorname{cosec} x\,dx$."),
            p(r"(ii) Hence integrate $\operatorname{cosec}(ax+b)$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"(i) Multiply numerator and denominator by $\sec x+\tan x$:"),
        eq(
            r"\int\sec x\,dx"
            r"=\int\dfrac{\sec x(\sec x+\tan x)}{\sec x+\tan x}\,dx"
            r"=\int\dfrac{\sec^2 x+\sec x\tan x}{\sec x+\tan x}\,dx"
            r"=\ln|\sec x+\tan x|+C"
        ),
        p(r"(ii) Put $u=ax+b$, so $du=a\,dx$:"),
        eq(
            r"\int\sec(ax+b)\,dx"
            r"=\dfrac{1}{a}\ln|\sec(ax+b)+\tan(ax+b)|+C"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"(i) Multiply by $\operatorname{cosec} x-\cot x$:"),
        eq(
            r"\int\operatorname{cosec} x\,dx"
            r"=\int\dfrac{\operatorname{cosec} x(\operatorname{cosec} x-\cot x)}"
            r"{\operatorname{cosec} x-\cot x}\,dx"
            r"=\ln|\operatorname{cosec} x-\cot x|+C"
        ),
        p(r"(Equivalently $-\ln|\operatorname{cosec} x+\cot x|+C$.)"),
        p(r"(ii) With $u=ax+b$,"),
        eq(
            r"\int\operatorname{cosec}(ax+b)\,dx"
            r"=\dfrac{1}{a}\ln|\operatorname{cosec}(ax+b)-\cot(ax+b)|+C"
        ),
        # ---------- Exercise 1 Q2 ----------
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"(a) (i) Differentiate $\sec x\tan x$ with respect to $x$, "
                r"giving your answer in terms of $\sec x$."
            ),
            p(r"(ii) Hence, or otherwise, find $\displaystyle\int\sec^3 x\,dx$."),
            p(
                r"(b) (i) Differentiate $\operatorname{cosec} x\cot x$ with respect to $x$, "
                r"giving your answer in terms of $\operatorname{cosec} x$."
            ),
            p(
                r"(ii) Hence, or otherwise, find "
                r"$\displaystyle\int\operatorname{cosec}^3 x\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\dfrac{d}{dx}(\sec x\tan x)"
            r"=\sec x\tan^2 x+\sec^3 x"
            r"=\sec x(2\sec^2 x-1)"
        ),
        p(r"(ii) From (i), $\dfrac{d}{dx}(\sec x\tan x)=2\sec^3 x-\sec x$, so"),
        eq(
            r"\int\sec^3 x\,dx"
            r"=\dfrac{1}{2}\sec x\tan x+\dfrac{1}{2}\int\sec x\,dx"
            r"=\dfrac{1}{2}\sec x\tan x+\dfrac{1}{2}\ln|\sec x+\tan x|+C"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\dfrac{d}{dx}(\operatorname{cosec} x\cot x)"
            r"=-\operatorname{cosec} x(2\operatorname{cosec}^2 x-1)"
        ),
        p(r"Equivalently $\dfrac{d}{dx}(-\operatorname{cosec} x\cot x)=2\operatorname{cosec}^3 x-\operatorname{cosec} x$, so"),
        eq(
            r"\int\operatorname{cosec}^3 x\,dx"
            r"=-\dfrac{1}{2}\operatorname{cosec} x\cot x"
            r"+\dfrac{1}{2}\int\operatorname{cosec} x\,dx"
            r"=-\dfrac{1}{2}\operatorname{cosec} x\cot x"
            r"+\dfrac{1}{2}\ln|\operatorname{cosec} x-\cot x|+C"
        ),
        # ---------- Exercise 2 Q1 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"(a) By equating coefficients of $\sin x$ and $\cos x$, or otherwise, "
                r"find constants $A$ and $B$ satisfying "
                r"$A(2\sin x+\cos x)+B(2\cos x-\sin x)=\sin x+8\cos x$."
            ),
            p(
                r"(b) Hence evaluate "
                r"$\displaystyle\int\dfrac{\sin x+8\cos x}{2\sin x+\cos x}\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"(2A-B)\sin x+(A+2B)\cos x=\sin x+8\cos x"
        ),
        eq(r"2A-B=1,\qquad A+2B=8"),
        p(r"Solving: $A=2$, $B=3$."),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\dfrac{\sin x+8\cos x}{2\sin x+\cos x}"
            r"=2+3\cdot\dfrac{2\cos x-\sin x}{2\sin x+\cos x}"
        ),
        p(r"Put $u=2\sin x+\cos x$, so $du=(2\cos x-\sin x)\,dx$."),
        eq(
            r"\int\dfrac{\sin x+8\cos x}{2\sin x+\cos x}\,dx"
            r"=2x+3\ln|2\sin x+\cos x|+C"
        ),
        # ---------- Exercise 2 Q2 ----------
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"(a) Prove that "
                r"$\dfrac{\sin(A+B)-\sin(A-B)}{2\sin B}=\cos A$."
            ),
            p(
                r"(b) Hence prove that "
                r"$\cos x+\cos 3x+\cos 5x+\cdots+\cos(2n-1)x"
                r"=\dfrac{\sin 2nx}{2\sin x}$."
            ),
            p(r"(c) Hence evaluate $\displaystyle\int\dfrac{\sin 8x}{\sin x}\,dx$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\sin(A+B)-\sin(A-B)=2\cos A\sin B"
        ),
        eq(
            r"\dfrac{\sin(A+B)-\sin(A-B)}{2\sin B}=\cos A"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"From (a) with $A=(2k-1)x$ and $B=x$,"),
        eq(
            r"2\sin x\cos(2k-1)x=\sin(2kx)-\sin\bigl(2(k-1)x\bigr)"
        ),
        p(r"Sum from $k=1$ to $n$ (telescoping):"),
        eq(
            r"2\sin x\sum_{k=1}^{n}\cos(2k-1)x=\sin 2nx"
        ),
        eq(
            r"\cos x+\cos 3x+\cdots+\cos(2n-1)x=\dfrac{\sin 2nx}{2\sin x}"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"With $2n=8$ (so $n=4$), part (b) gives"),
        eq(
            r"\dfrac{\sin 8x}{\sin x}"
            r"=2\bigl(\cos x+\cos 3x+\cos 5x+\cos 7x\bigr)"
        ),
        eq(
            r"\int\dfrac{\sin 8x}{\sin x}\,dx"
            r"=2\left(\sin x+\dfrac{1}{3}\sin 3x+\dfrac{1}{5}\sin 5x+\dfrac{1}{7}\sin 7x\right)+C"
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Using the substitution $x=\dfrac{1}{u}$ where $u>0$, find "
                r"$\displaystyle\int\dfrac{dx}{x\sqrt{x^2+1}}$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Put $x=\dfrac{1}{u}$, so $dx=-\dfrac{1}{u^2}\,du$."),
        eq(
            r"\sqrt{x^2+1}=\sqrt{\dfrac{1}{u^2}+1}=\dfrac{\sqrt{1+u^2}}{u}"
        ),
        eq(
            r"\int\dfrac{dx}{x\sqrt{x^2+1}}"
            r"=\int\dfrac{-du/u^2}{(1/u)\cdot\sqrt{1+u^2}/u}"
            r"=\int\dfrac{-du}{\sqrt{1+u^2}}"
            r"=-\sinh^{-1} u+C"
            r"=-\sinh^{-1}\!\left(\dfrac{1}{x}\right)+C"
        ),
        p(r"Equivalently $\ln\left|\dfrac{\sqrt{x^2+1}-1}{x}\right|+C$."),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"Use the substitution $u=e^x$ to find "
                r"$\displaystyle\int\dfrac{e^x}{\sqrt{e^{2x}+1}}\,dx$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Put $u=e^x$, so $du=e^x\,dx$."),
        eq(
            r"\int\dfrac{e^x}{\sqrt{e^{2x}+1}}\,dx"
            r"=\int\dfrac{du}{\sqrt{u^2+1}}"
            r"=\sinh^{-1} u+C"
            r"=\sinh^{-1}(e^x)+C"
        ),
        p(r"Equivalently $\ln\bigl(e^x+\sqrt{e^{2x}+1}\bigr)+C$."),
        '<h2 class="question">Exercise 3 — Question 3</h2>',
        question_box(
            p(
                r"Show that "
                r"$\dfrac{d}{dx}\left[\dfrac{1}{n-1}\left("
                r"\tan x\sec^{n-2}x+(n-2)\displaystyle\int\sec^{n-2}x\,dx"
                r"\right)\right]=\sec^n x$ "
                r"for $n\ge 2$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let "
            r"$I=\dfrac{1}{n-1}\Bigl(\tan x\sec^{n-2}x+(n-2)\int\sec^{n-2}x\,dx\Bigr)$."
        ),
        eq(
            r"\dfrac{dI}{dx}"
            r"=\dfrac{1}{n-1}\Bigl("
            r"\sec^2 x\cdot\sec^{n-2}x+\tan x\cdot(n-2)\sec^{n-3}x\cdot\sec x\tan x"
            r"+(n-2)\sec^{n-2}x"
            r"\Bigr)"
        ),
        eq(
            r"=\dfrac{1}{n-1}\Bigl("
            r"\sec^n x+(n-2)\sec^{n-2}x\tan^2 x+(n-2)\sec^{n-2}x"
            r"\Bigr)"
        ),
        eq(
            r"=\dfrac{1}{n-1}\Bigl("
            r"\sec^n x+(n-2)\sec^{n-2}x(\tan^2 x+1)"
            r"\Bigr)"
            r"=\dfrac{1}{n-1}\bigl(\sec^n x+(n-2)\sec^n x\bigr)"
            r"=\sec^n x"
        ),
    ]
