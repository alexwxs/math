"""Integral Calculus (I) — questions and solutions from the Term 3 worksheet."""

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


def integral_calculus_1_blocks() -> list[str]:
    beam = "/year12/media/int1_beam.png"
    sketch_ex2 = "/year12/media/int1_ex2_sketch.png"
    sketch_ex3 = "/year12/media/int1_ex3_sketch.png"
    return [
        '<h1 class="section">Integral Calculus (I)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(r"Prove the linear properties of integration:"),
            eq(r"\int kf(x)\,dx = k\int f(x)\,dx"),
            eq(r"\int\bigl[f(x)+g(x)\bigr]\,dx = \int f(x)\,dx + \int g(x)\,dx"),
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let $F$ be an antiderivative of $f$, and $G$ an antiderivative of $g$, "
            r"so $F'(x)=f(x)$ and $G'(x)=g(x)$. Indefinite integrals are equal when "
            r"their derivatives agree; the constants of integration are absorbed in the usual way."
        ),
        p(r"<strong>Scalar multiple.</strong>"),
        eq(r"\dfrac{d}{dx}\bigl[kF(x)\bigr] = kF'(x) = kf(x)"),
        p(r"Therefore $kF(x)$ is an antiderivative of $kf(x)$, and"),
        eq(r"\int kf(x)\,dx = kF(x)+C = k\int f(x)\,dx"),
        p(r"<strong>Sum.</strong>"),
        eq(r"\dfrac{d}{dx}\bigl[F(x)+G(x)\bigr] = F'(x)+G'(x) = f(x)+g(x)"),
        p(r"Hence"),
        eq(
            r"\int\bigl[f(x)+g(x)\bigr]\,dx"
            r" = F(x)+G(x)+C"
            r" = \int f(x)\,dx + \int g(x)\,dx"
        ),
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"Prove that $\displaystyle\int x^{n}\,dx = \dfrac{x^{n+1}}{n+1}+C$, "
                r"where $C$ is an arbitrary constant and $n\neq -1$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Differentiate the proposed antiderivative. For $n\neq -1$,"),
        eq(
            r"\dfrac{d}{dx}\left(\dfrac{x^{n+1}}{n+1}\right)"
            r" = \dfrac{(n+1)x^{n}}{n+1}"
            r" = x^{n}"
        ),
        p(r"So $\dfrac{x^{n+1}}{n+1}$ is an antiderivative of $x^{n}$, and"),
        eq(r"\int x^{n}\,dx = \dfrac{x^{n+1}}{n+1}+C"),
        p(
            r"The case $n=-1$ is excluded because the denominator $n+1$ would be zero; "
            r"that integral is $\ln|x|+C$ instead."
        ),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"A curve $y=f(x)$ is defined by its derivative "
                r"$f'(x)=\dfrac{x^{3}-8}{x^{2}}$. It also passes through $(2,5)$."
            ),
            p(r"(a) Find the equation of the curve."),
            p(r"(b) Find the coordinates of any turning points."),
            p(
                r"(c) Sketch the curve, showing any turning points, points of inflexion "
                r"and asymptotes."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"For $x\neq 0$,"),
        eq(
            r"f'(x)=\dfrac{x^{3}-8}{x^{2}}=x-8x^{-2}"
        ),
        eq(
            r"f(x)=\int\left(x-8x^{-2}\right)\,dx"
            r"=\dfrac{x^{2}}{2}+\dfrac{8}{x}+C"
        ),
        p(r"The curve passes through $(2,5)$:"),
        eq(r"5=\dfrac{2^{2}}{2}+\dfrac{8}{2}+C=2+4+C"),
        p(r"so $C=-1$, and"),
        eq(r"f(x)=\dfrac{x^{2}}{2}+\dfrac{8}{x}-1,\qquad x\neq 0"),
        '<h3 class="solution">Solution (b)</h3>',
        eq(r"f'(x)=\dfrac{x^{3}-8}{x^{2}}=\dfrac{(x-2)(x^{2}+2x+4)}{x^{2}}"),
        p(
            r"The quadratic $x^{2}+2x+4=(x+1)^{2}+3$ is always positive, and $x^{2}>0$ "
            r"for $x\neq 0$. Thus $f'(x)=0$ only when $x=2$."
        ),
        eq(r"f(2)=\dfrac{4}{2}+\dfrac{8}{2}-1=5"),
        p(
            r"For $x\lt 2$ with $x\neq 0$, $f'(x)\lt 0$; for $x>2$, $f'(x)>0$. "
            r"The sign of $f'$ changes from negative to positive, so $(2,5)$ is a local minimum."
        ),
        p(r"Alternatively, $f''(x)=1+\dfrac{16}{x^{3}}$ and $f''(2)=1+2=3>0$, confirming a local minimum."),
        p(r"<strong>Answer:</strong> local minimum at $(2,5)$."),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Differentiate again:"),
        eq(r"f''(x)=\dfrac{d}{dx}\left(x-8x^{-2}\right)=1+\dfrac{16}{x^{3}}=\dfrac{x^{3}+16}{x^{3}}"),
        p(r"A point of inflexion occurs where $f''$ changes sign:"),
        eq(r"x^{3}+16=0\Rightarrow x=-\sqrt[3]{16}=-2\sqrt[3]{2}\approx -2.52"),
        p(r"The $y$-coordinate is"),
        eq(
            r"f\bigl(-2\sqrt[3]{2}\bigr)"
            r"=\dfrac{1}{2}\bigl(16\bigr)^{2/3}+\dfrac{8}{-16^{1/3}}-1"
        ),
        p(r"Let $t=16^{1/3}$, so $t^{3}=16$. Then"),
        eq(
            r"f=\dfrac{1}{2}t^{2}-\dfrac{8}{t}-1"
            r"=\dfrac{t^{3}-16}{2t}-1"
            r"=\dfrac{16-16}{2t}-1"
            r"=-1"
        ),
        p(r"So there is a point of inflexion at $\bigl(-2\sqrt[3]{2},\,-1\bigr)$."),
        p(r"Concavity:"),
        p(r"• $f''(x)>0$ for $x\lt -2\sqrt[3]{2}$ and for $x>0$ (concave up);"),
        p(r"• $f''(x)\lt 0$ for $-2\sqrt[3]{2}\lt x\lt 0$ (concave down)."),
        p(r"Asymptotes:"),
        p(r"• vertical asymptote $x=0$, since $\dfrac{8}{x}\to\pm\infty$ as $x\to 0^{\pm}$;"),
        p(
            r"• parabolic asymptote $y=\dfrac{1}{2}x^{2}-1$, because "
            r"$f(x)-\bigl(\tfrac{1}{2}x^{2}-1\bigr)=\dfrac{8}{x}\to 0$ as $x\to\pm\infty$. "
            r"The curve lies below this parabola for $x\lt 0$ and above it for $x>0$."
        ),
        p(
            r"The only real $x$-intercept comes from $\dfrac{x^{3}-2x+16}{2x}=0$, "
            r"so $x^{3}-2x+16=0$. This cubic has one real root, $x\approx -2.78$. "
            r"On $x>0$ the minimum value is $5>0$, so there is no positive intercept."
        ),
        p(r"The sketch:"),
        figure(sketch_ex2, "Sketch of y = x^2/2 + 8/x - 1, with vertical and parabolic asymptotes"),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"A beam is supported at $(-b,0)$ and $(b,0)$ as shown in the diagram. "
                r"It is known that the shape formed by the beam has equation $y=f(x)$ which "
                r"satisfies $f''(x)=k(b^{2}-x^{2})$, where $k$ is a positive constant, and "
                r"$f'(-b)=-f'(b)$."
            ),
            figure(beam, "Beam supported at (-b, 0) and (b, 0), sagging below the x-axis"),
            p(r"(a) Show that $f'(x)=k\left(b^{2}x-\dfrac{x^{3}}{3}\right)$."),
            p(r"(b) How far is the beam below the $x$-axis at $x=0$?"),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        eq(
            r"f'(x)=\int k(b^{2}-x^{2})\,dx"
            r"=k\left(b^{2}x-\dfrac{x^{3}}{3}\right)+C"
        ),
        p(r"Use $f'(-b)=-f'(b)$, or equivalently $f'(-b)+f'(b)=0$."),
        eq(
            r"f'(-b)=k\left(-b^{3}+\dfrac{b^{3}}{3}\right)+C"
            r"=k\left(-\dfrac{2b^{3}}{3}\right)+C"
        ),
        eq(
            r"f'(b)=k\left(b^{3}-\dfrac{b^{3}}{3}\right)+C"
            r"=k\left(\dfrac{2b^{3}}{3}\right)+C"
        ),
        eq(
            r"f'(-b)+f'(b)=2C=0\Rightarrow C=0"
        ),
        p(r"Therefore"),
        eq(r"f'(x)=k\left(b^{2}x-\dfrac{x^{3}}{3}\right)"),
        '<h3 class="solution">Solution (b)</h3>',
        eq(
            r"f(x)=\int k\left(b^{2}x-\dfrac{x^{3}}{3}\right)\,dx"
            r"=k\left(\dfrac{b^{2}x^{2}}{2}-\dfrac{x^{4}}{12}\right)+C"
        ),
        p(
            r"The beam is supported at $(b,0)$, so $f(b)=0$:"
        ),
        eq(
            r"k\left(\dfrac{b^{4}}{2}-\dfrac{b^{4}}{12}\right)+C=0"
        ),
        eq(
            r"k\left(\dfrac{6b^{4}}{12}-\dfrac{b^{4}}{12}\right)+C=0"
            r"\Rightarrow \dfrac{5kb^{4}}{12}+C=0"
            r"\Rightarrow C=-\dfrac{5kb^{4}}{12}"
        ),
        p(r"Hence"),
        eq(
            r"f(x)=k\left(\dfrac{b^{2}x^{2}}{2}-\dfrac{x^{4}}{12}\right)-\dfrac{5kb^{4}}{12}"
        ),
        p(r"At the midpoint,"),
        eq(r"f(0)=-\dfrac{5kb^{4}}{12}"),
        p(
            r"Since $k>0$ and $b>0$, this is negative, so the beam is below the $x$-axis. "
            r"<strong>The beam is $\dfrac{5kb^{4}}{12}$ units below the $x$-axis at $x=0$.</strong>"
        ),
        p(
            r"As a check, $f(-b)=0$ as well, and $f''(x)=k(b^{2}-x^{2})>0$ for $|x|\lt b$, "
            r"so the beam is concave up and sags between the supports."
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Prove that "
                r"$\displaystyle\int (ax+b)^{n}\,dx=\dfrac{(ax+b)^{n+1}}{a(n+1)}+C$, "
                r"where $C$ is an arbitrary constant and $n\neq -1$, $a\neq 0$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Differentiate the proposed antiderivative, using the chain rule:"),
        eq(
            r"\dfrac{d}{dx}\left(\dfrac{(ax+b)^{n+1}}{a(n+1)}\right)"
            r"=\dfrac{(n+1)(ax+b)^{n}\cdot a}{a(n+1)}"
            r"=(ax+b)^{n}"
        ),
        p(r"The derivative matches the integrand, so"),
        eq(r"\int (ax+b)^{n}\,dx=\dfrac{(ax+b)^{n+1}}{a(n+1)}+C"),
        '<h3 class="solution">Alternative (substitution)</h3>',
        p(r"Let $u=ax+b$, so $du=a\,dx$ and $dx=\dfrac{du}{a}$. Since $a\neq 0$ and $n\neq -1$,"),
        eq(
            r"\int (ax+b)^{n}\,dx"
            r"=\int u^{n}\,\dfrac{du}{a}"
            r"=\dfrac{1}{a}\cdot\dfrac{u^{n+1}}{n+1}+C"
            r"=\dfrac{(ax+b)^{n+1}}{a(n+1)}+C"
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"The second derivative of a curve $y=f(x)$ is given by "
                r"$f''(x)=(x+5)^{1/5}$. The curve’s point of inflexion is $(-5,0)$ "
                r"and the gradient at this point is $-5$."
            ),
            p(r"(a) Find the equation of the curve."),
            p(
                r"(b) Find the coordinates of any maximum and minimum turning points, "
                r"correct to 2 decimal places."
            ),
            p(r"(c) Sketch the curve, showing all important features."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"The real power $(x+5)^{1/5}$ is defined for every real $x$, using the real fifth root. "
            r"Integrate, and use $f'(-5)=-5$:"
        ),
        eq(
            r"f'(x)=\int (x+5)^{1/5}\,dx"
            r"=\dfrac{(x+5)^{6/5}}{6/5}+C_{1}"
            r"=\dfrac{5}{6}(x+5)^{6/5}+C_{1}"
        ),
        eq(r"f'(-5)=C_{1}=-5"),
        p(r"Here $(x+5)^{6/5}=\bigl|(x+5)\bigr|^{6/5}$, which is $0$ at $x=-5$. So"),
        eq(r"f'(x)=\dfrac{5}{6}(x+5)^{6/5}-5"),
        p(r"Integrate again, and use $f(-5)=0$:"),
        eq(
            r"f(x)=\dfrac{5}{6}\cdot\dfrac{(x+5)^{11/5}}{11/5}-5x+C_{2}"
            r"=\dfrac{25}{66}(x+5)^{11/5}-5x+C_{2}"
        ),
        eq(r"f(-5)=0-5(-5)+C_{2}=25+C_{2}=0\Rightarrow C_{2}=-25"),
        p(r"Therefore"),
        eq(r"f(x)=\dfrac{25}{66}(x+5)^{11/5}-5x-25"),
        p(
            r"with $(x+5)^{11/5}=\operatorname{sign}(x+5)\,|x+5|^{11/5}$."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        eq(r"f'(x)=\dfrac{5}{6}(x+5)^{6/5}-5=0"),
        eq(r"(x+5)^{6/5}=6"),
        p(
            r"Since the exponent $\dfrac{6}{5}$ has even numerator, "
            r"$(x+5)^{6/5}=|x+5|^{6/5}$, and"
        ),
        eq(r"|x+5|=6^{5/6}"),
        eq(r"x=-5\pm 6^{5/6}"),
        p(r"Now $6^{5/6}\approx 4.451$, so"),
        eq(r"x\approx -9.45\quad\text{or}\quad x\approx -0.55"),
        p(r"The corresponding $y$-values can be read off without expanding the original formula. Let $u=x+5$. Then"),
        eq(
            r"f(x)=\dfrac{25}{66}u^{11/5}-5(u-5)-25"
            r"=\dfrac{25}{66}u^{11/5}-5u"
            r"=u\left(\dfrac{25}{66}u^{6/5}-5\right)"
        ),
        p(r"At a stationary point, $u^{6/5}=6$, so"),
        eq(
            r"f=u\left(\dfrac{25}{66}\cdot 6-5\right)"
            r"=u\left(\dfrac{25}{11}-5\right)"
            r"=u\left(-\dfrac{30}{11}\right)"
            r"=-\dfrac{30}{11}u"
        ),
        p(r"For $u=6^{5/6}\approx 4.451$, $y\approx -12.14$. For $u=-6^{5/6}$, $y\approx 12.14$."),
        p(r"Sign of $f'$: $f'(x)>0$ when $|x+5|>6^{5/6}$, and $f'(x)\lt 0$ when $|x+5|\lt 6^{5/6}$."),
        p(r"• $f'$ changes from positive to negative at $x\approx -9.45$: local <strong>maximum</strong>."),
        p(r"• $f'$ changes from negative to positive at $x\approx -0.55$: local <strong>minimum</strong>."),
        p(
            r"<strong>Answer:</strong> maximum $(-9.45,\,12.14)$, minimum $(-0.55,\,-12.14)$."
        ),
        '<h3 class="solution">Solution (c)</h3>',
        p(r"Important features:"),
        p(r"• domain: all real $x$;"),
        p(r"• point of inflexion $(-5,0)$, where the gradient is $-5$;"),
        p(r"• $f''(x)=(x+5)^{1/5}$ changes from negative to positive at $x=-5$, so the curve changes from concave down to concave up;"),
        p(r"• local maximum $(-9.45,\,12.14)$ and local minimum $(-0.55,\,-12.14)$;"),
        p(r"• $x$-intercepts: factor"),
        eq(
            r"f(x)=(x+5)\left(\dfrac{25}{66}(x+5)^{6/5}-5\right)"
        ),
        p(r"so $x=-5$, or $(x+5)^{6/5}=\dfrac{66}{5}$, hence"),
        eq(r"x=-5\pm\left(\dfrac{66}{5}\right)^{5/6}\approx -13.59,\; 3.59"),
        p(r"together with the intercept at $x=-5$;"),
        p(r"• $y$-intercept $f(0)=\dfrac{25}{66}\cdot 5^{11/5}-25\approx -11.93$;"),
        p(r"• no asymptotes: as $x\to\infty$, $f(x)\to\infty$, and as $x\to-\infty$, $f(x)\to-\infty$ (the degree $\dfrac{11}{5}$ term dominates)."),
        figure(sketch_ex3, "Sketch of the curve with f''(x) = (x+5)^{1/5}"),
    ]
