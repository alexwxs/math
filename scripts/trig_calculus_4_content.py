"""Calculus of Trigonometric Functions (IV) — PDF 20261220094717."""

from __future__ import annotations


def p(text: str) -> str:
    return f"<p>{text}</p>"


def eq(latex: str) -> str:
    return f'<p class="display-math">$${latex}$$</p>'


def question_box(*parts: str) -> str:
    return f'<aside class="question-box">{"".join(parts)}</aside>'


def trig_calculus_4_blocks() -> list[str]:
    return [
        '<h1 class="section">Calculus of Trigonometric Functions (IV)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"(a) Find constants $A$ and $B$ such that "
                r"$\sec x=\dfrac{A\cos x}{1-\sin x}+\dfrac{B\cos x}{1+\sin x}$."
            ),
            p(r"(b) Hence find the exact value of $\displaystyle\int_0^{\pi/4}\sec x\,dx$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\dfrac{A\cos x}{1-\sin x}+\dfrac{B\cos x}{1+\sin x}"
            r"=\cos x\cdot\dfrac{A(1+\sin x)+B(1-\sin x)}{1-\sin^2 x}"
            r"=\dfrac{(A+B)+(A-B)\sin x}{\cos x}"
        ),
        p(r"We need this equal to $\sec x=\dfrac{1}{\cos x}$, so $A+B=1$ and $A-B=0$."),
        p(r"Hence $A=B=\dfrac{1}{2}$."),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\int\sec x\,dx"
            r"=\dfrac{1}{2}\int\dfrac{\cos x}{1-\sin x}\,dx"
            r"+\dfrac{1}{2}\int\dfrac{\cos x}{1+\sin x}\,dx"
            r"=-\dfrac{1}{2}\ln|1-\sin x|+\dfrac{1}{2}\ln|1+\sin x|+C"
        ),
        p(r"Alternatively $\ln|\sec x+\tan x|+C$. Evaluating:"),
        eq(
            r"\int_0^{\pi/4}\sec x\,dx"
            r"=\bigl[\ln|\sec x+\tan x|\bigr]_0^{\pi/4}"
            r"=\ln(1+\sqrt{2})"
        ),
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(r"(a) Prove that $\cot x+\tan x=2\operatorname{cosec} 2x$."),
            p(r"(b) Hence evaluate $\displaystyle\int_{\pi/6}^{\pi/3}\operatorname{cosec} 2x\,dx$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\cot x+\tan x=\dfrac{\cos x}{\sin x}+\dfrac{\sin x}{\cos x}"
            r"=\dfrac{1}{\sin x\cos x}"
            r"=\dfrac{2}{\sin 2x}"
            r"=2\operatorname{cosec} 2x"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\int\operatorname{cosec} 2x\,dx"
            r"=\dfrac{1}{2}\ln|\operatorname{cosec} 2x-\cot 2x|+C"
        ),
        eq(
            r"\int_{\pi/6}^{\pi/3}\operatorname{cosec} 2x\,dx"
            r"=\dfrac{1}{2}\bigl[\ln|\operatorname{cosec} 2x-\cot 2x|\bigr]_{\pi/6}^{\pi/3}"
            r"=\dfrac{1}{2}\ln\left|\dfrac{\operatorname{cosec}\tfrac{2\pi}{3}-\cot\tfrac{2\pi}{3}}"
            r"{\operatorname{cosec}\tfrac{\pi}{3}-\cot\tfrac{\pi}{3}}\right|"
            r"=\dfrac{1}{2}\ln 3"
        ),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(r"Evaluate $\displaystyle\int_0^{\pi/4}\dfrac{1-\tan x}{1+\tan x}\,dx$.")
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Note that $\dfrac{1-\tan x}{1+\tan x}=\tan\!\left(\dfrac{\pi}{4}-x\right)$."),
        eq(
            r"\int_0^{\pi/4}\tan\!\left(\dfrac{\pi}{4}-x\right)\,dx"
            r"=\bigl[\ln\big|\cos\!\left(\tfrac{\pi}{4}-x\right)\big|\bigr]_0^{\pi/4}"
            r"=\ln 1-\ln\dfrac{1}{\sqrt{2}}"
            r"=\dfrac{1}{2}\ln 2"
        ),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(r"(a) Show that $\cos(A+B)+\cos(A-B)=2\cos A\cos B$."),
            p(r"(b) Hence find"),
            p(r"(i) $\displaystyle\int_0^{\pi} 2\cos 3x\cos 2x\,dx$;"),
            p(r"(ii) $\displaystyle\int\cos 3x\cos 4x\,dx$."),
            p(
                r"(c) Find $\displaystyle\int\cos mx\cos nx\,dx$, where $m$ and $n$ are"
            ),
            p(r"(i) distinct positive integers;"),
            p(r"(ii) equal positive integers."),
            p(
                r"(d) Show that for positive integers $m$ and $n$,"
            ),
            eq(
                r"\int_0^{\pi}\cos mx\cos nx\,dx"
                r"=\begin{cases}0,& m\neq n,\\ \pi/2,& m=n.\end{cases}"
            ),
            p(r"(For $m=n=0$ the integral is $\pi$; here $m,n\ge 1$.)"),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\cos(A+B)+\cos(A-B)"
            r"=2\cos\!\left(\dfrac{(A+B)+(A-B)}{2}\right)"
            r"\cos\!\left(\dfrac{(A+B)-(A-B)}{2}\right)"
            r"=2\cos A\cos B"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"(i) $2\cos 3x\cos 2x=\cos 5x+\cos x$, so"),
        eq(
            r"\int_0^{\pi}(\cos 5x+\cos x)\,dx"
            r"=\Bigl[\dfrac{1}{5}\sin 5x+\sin x\Bigr]_0^{\pi}=0"
        ),
        p(r"(ii) $\cos 3x\cos 4x=\dfrac{1}{2}(\cos 7x+\cos x)$, so"),
        eq(
            r"\int\cos 3x\cos 4x\,dx"
            r"=\dfrac{1}{14}\sin 7x+\dfrac{1}{2}\sin x+C"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"(i) If $m\neq n$:"),
        eq(
            r"\int\cos mx\cos nx\,dx"
            r"=\dfrac{1}{2}\int\bigl(\cos(m+n)x+\cos(m-n)x\bigr)\,dx"
            r"=\dfrac{\sin(m+n)x}{2(m+n)}+\dfrac{\sin(m-n)x}{2(m-n)}+C"
        ),
        p(r"(ii) If $m=n$:"),
        eq(
            r"\int\cos^2 mx\,dx"
            r"=\int\dfrac{1+\cos 2mx}{2}\,dx"
            r"=\dfrac{x}{2}+\dfrac{\sin 2mx}{4m}+C"
        ),
        '<h3 class="solution">Solution (d)</h3>',
        p(
            r"Using (c): if $m\neq n$, the antiderivative vanishes at $0$ and $\pi$. "
            r"If $m=n\ge 1$, $\displaystyle\int_0^{\pi}\cos^2 mx\,dx"
            r"=\Bigl[\dfrac{x}{2}+\dfrac{\sin 2mx}{4m}\Bigr]_0^{\pi}=\dfrac{\pi}{2}$."
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"(a) Write $(x-1)(5-x)$ in the form $b^2-(x-a)^2$, where $a$ and $b$ "
                r"are real numbers."
            ),
            p(
                r"(b) Using the values of $a$ and $b$ from (a), and the substitution "
                r"$x-a=b\sin\theta$, evaluate "
                r"$\displaystyle\int_1^{5}\sqrt{(x-1)(5-x)}\,dx$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"(x-1)(5-x)=-x^2+6x-5=-(x^2-6x+9)+9-5=4-(x-3)^2"
        ),
        p(r"So $a=3$, $b=2$."),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Put $x-3=2\sin\theta$, so $dx=2\cos\theta\,d\theta$."),
        p(r"When $x=1$, $\theta=-\pi/2$; when $x=5$, $\theta=\pi/2$."),
        eq(
            r"\int_1^{5}\sqrt{4-(x-3)^2}\,dx"
            r"=\int_{-\pi/2}^{\pi/2}\sqrt{4-4\sin^2\theta}\cdot 2\cos\theta\,d\theta"
            r"=4\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta"
        ),
        eq(
            r"=4\int_{-\pi/2}^{\pi/2}\dfrac{1+\cos 2\theta}{2}\,d\theta"
            r"=2\bigl[\theta+\tfrac{1}{2}\sin 2\theta\bigr]_{-\pi/2}^{\pi/2}"
            r"=2\pi"
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(r"For $0<x<\dfrac{\pi}{2}$,"),
            p(
                r"(a) Prove that "
                r"$\dfrac{\sin(6a+3)x-\sin(6a-3)x}{\sin 3x}=2\cos 6ax$."
            ),
            p(
                r"(b) Show that for any positive integer $a$, "
                r"$\displaystyle\int_0^{\pi/6}\cos 6ax\,dx=0$."
            ),
            p(
                r"(c) Deduce that for any positive integer $a$, "
                r"$\displaystyle\int_0^{\pi/6}\dfrac{\sin(6a+3)x}{\sin 3x}\,dx"
                r"=\int_0^{\pi/6}\dfrac{\sin(6a-3)x}{\sin 3x}\,dx$."
            ),
            p(
                r"(d) Show that "
                r"$\displaystyle\int_0^{\pi/6}\dfrac{\sin 39x}{\sin 3x}\,dx=\dfrac{\pi}{6}$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"\sin(6a+3)x-\sin(6a-3)x"
            r"=2\cos(6ax)\sin(3x)"
        ),
        eq(
            r"\dfrac{\sin(6a+3)x-\sin(6a-3)x}{\sin 3x}=2\cos 6ax"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"\int_0^{\pi/6}\cos 6ax\,dx"
            r"=\left[\dfrac{\sin 6ax}{6a}\right]_0^{\pi/6}"
            r"=\dfrac{\sin(a\pi)}{6a}=0"
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Integrate (a) from $0$ to $\pi/6$ and use (b)."),
        '<h3 class="solution">Solution (d)</h3>',
        p(
            r"Repeated application of (c) with $a=6,5,\ldots,1$ reduces the integral to "
            r"$\displaystyle\int_0^{\pi/6}\dfrac{\sin 3x}{\sin 3x}\,dx"
            r"=\int_0^{\pi/6}1\,dx=\dfrac{\pi}{6}$."
        ),
    ]
