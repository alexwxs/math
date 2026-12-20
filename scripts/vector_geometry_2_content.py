"""Vector Geometry (II) — questions and solutions from the Term 3 worksheet."""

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


def vector_geometry_2_blocks() -> list[str]:
    triangle = "/year12/media/vg2_ex1_q2_triangle.png"
    circle = "/year12/media/vg2_ex2_q1_circle.png"
    return [
        '<h1 class="section">Vector Geometry (II)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"If $|\mathbf{a}|=12$, $|\mathbf{b}|=21$ and $|\mathbf{a}+\mathbf{b}|=18$, "
                r"then determine the value of $|\mathbf{a}-\mathbf{b}|$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Expand the two squared lengths:"),
        eq(r"|\mathbf{a}+\mathbf{b}|^2 = |\mathbf{a}|^2 + |\mathbf{b}|^2 + 2\mathbf{a}\cdot\mathbf{b}"),
        eq(r"|\mathbf{a}-\mathbf{b}|^2 = |\mathbf{a}|^2 + |\mathbf{b}|^2 - 2\mathbf{a}\cdot\mathbf{b}"),
        p(r"Adding these identities cancels the dot product:"),
        eq(
            r"|\mathbf{a}+\mathbf{b}|^2 + |\mathbf{a}-\mathbf{b}|^2"
            r" = 2|\mathbf{a}|^2 + 2|\mathbf{b}|^2"
        ),
        p(r"Substitute the given magnitudes:"),
        eq(
            r"|\mathbf{a}-\mathbf{b}|^2"
            r" = 2(12^2+21^2) - 18^2"
            r" = 2(144+441) - 324"
            r" = 1170 - 324"
            r" = 846"
        ),
        p(r"The magnitude is non-negative, and $846=9\times 94$ with $94$ square-free, so"),
        eq(r"|\mathbf{a}-\mathbf{b}| = \sqrt{846} = 3\sqrt{94}"),
        p(r"<strong>Answer:</strong> $3\sqrt{94}$."),
        # ---------- Exercise 1 Question 2 ----------
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"As shown in the diagram, vectors $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$ "
                r"represent the sides of a triangle with lengths $5$, $7$ and $10$. "
                r"Determine the value of $\mathbf{a}\cdot\mathbf{b}+\mathbf{b}\cdot\mathbf{c}+\mathbf{c}\cdot\mathbf{a}$."
            ),
            figure(triangle, "Triangle with side vectors a, b and c in cyclic order"),
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"The arrows run head to tail once around the boundary, so the side vectors close:"
        ),
        eq(r"\mathbf{a}+\mathbf{b}+\mathbf{c}=\mathbf{0}"),
        p(r"Take the dot product of this relation with itself:"),
        eq(
            r"(\mathbf{a}+\mathbf{b}+\mathbf{c})\cdot(\mathbf{a}+\mathbf{b}+\mathbf{c})=0"
        ),
        eq(
            r"|\mathbf{a}|^2+|\mathbf{b}|^2+|\mathbf{c}|^2"
            r"+2(\mathbf{a}\cdot\mathbf{b}+\mathbf{b}\cdot\mathbf{c}+\mathbf{c}\cdot\mathbf{a})=0"
        ),
        p(
            r"The side lengths are $5$, $7$ and $10$ in some order, so the sum of squares "
            r"does not depend on which vector has which length:"
        ),
        eq(r"|\mathbf{a}|^2+|\mathbf{b}|^2+|\mathbf{c}|^2 = 5^2+7^2+10^2 = 25+49+100 = 174"),
        eq(
            r"\mathbf{a}\cdot\mathbf{b}+\mathbf{b}\cdot\mathbf{c}+\mathbf{c}\cdot\mathbf{a}"
            r" = -\dfrac{1}{2}\times 174 = -87"
        ),
        p(
            r"(The triangle inequalities hold, since $5+7>10$, so such a triangle exists. "
            r"It is obtuse, because $5^2+7^2=74<100=10^2$, but that fact is not needed for the sum of the dot products.)"
        ),
        p(
            r"<strong>Answer:</strong> $\mathbf{a}\cdot\mathbf{b}+\mathbf{b}\cdot\mathbf{c}+\mathbf{c}\cdot\mathbf{a}=-87$."
        ),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"Point $A$ and point $B$ are two points on the circumference of a unit circle. "
                r"Let the position vectors of $A$ and $B$ be $\mathbf{a}$ and $\mathbf{b}$ respectively. "
                r"If $|\mathbf{a}+\mathbf{b}|<1$, then what is the range of the values of the angle "
                r"between the two vectors?"
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Take the unit circle to be centred at the origin, so the position vectors of "
            r"points on the circumference are unit vectors:"
        ),
        eq(r"|\mathbf{a}|=1,\qquad |\mathbf{b}|=1"),
        p(r"Let $\theta$ be the angle between $\mathbf{a}$ and $\mathbf{b}$, so $0\le\theta\le\pi$ and $\mathbf{a}\cdot\mathbf{b}=\cos\theta$."),
        figure(circle, "Unit vectors a and b with resultant a+b inside the unit circle"),
        eq(
            r"|\mathbf{a}+\mathbf{b}|^2"
            r" = |\mathbf{a}|^2+|\mathbf{b}|^2+2\mathbf{a}\cdot\mathbf{b}"
            r" = 2+2\cos\theta"
            r" = 2(1+\cos\theta)"
        ),
        p(r"The condition $|\mathbf{a}+\mathbf{b}|<1$ and the fact that both sides are positive give, after squaring,"),
        eq(r"2(1+\cos\theta)<1"),
        eq(r"\cos\theta<-\dfrac{1}{2}"),
        p(r"On $[0,\pi]$ the cosine is strictly decreasing, and $\cos\theta=-\dfrac{1}{2}$ at $\theta=\dfrac{2\pi}{3}$. Therefore"),
        eq(r"\dfrac{2\pi}{3}<\theta\le\pi"),
        p(
            r"The endpoint $\theta=\dfrac{2\pi}{3}$ is excluded, because then $|\mathbf{a}+\mathbf{b}|=1$. "
            r"The endpoint $\theta=\pi$ is included: the vectors are opposite and $|\mathbf{a}+\mathbf{b}|=0<1$."
        ),
        p(
            r"<strong>Answer:</strong> $\dfrac{2\pi}{3}<\theta\le\pi$, "
            r"that is $120^\circ<\theta\le 180^\circ$."
        ),
        # ---------- Exercise 2 Question 2 ----------
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(r"Given $\mathbf{u},\,\mathbf{v}\in\mathbb{R}^2$, prove the following:"),
            p(
                r"(a) $\mathbf{u}$ is perpendicular to $\mathbf{v}$ if and only if "
                r"$\|\mathbf{u}+\mathbf{v}\|=\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}$."
            ),
            p(
                r"(b) Non-zero vectors $\mathbf{u}$ and $\mathbf{v}$ make an acute angle if and only if "
                r"$\|\mathbf{u}+\mathbf{v}\|>\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}$."
            ),
            p(
                r"(c) Non-zero vectors $\mathbf{u}$ and $\mathbf{v}$ make an obtuse angle if and only if "
                r"$\|\mathbf{u}+\mathbf{v}\|<\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}$."
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"For any vectors in $\mathbb{R}^2$,"),
        eq(
            r"\|\mathbf{u}+\mathbf{v}\|^2"
            r" = (\mathbf{u}+\mathbf{v})\cdot(\mathbf{u}+\mathbf{v})"
            r" = \|\mathbf{u}\|^2+\|\mathbf{v}\|^2+2\mathbf{u}\cdot\mathbf{v}"
        ),
        p(r"Both $\|\mathbf{u}+\mathbf{v}\|$ and $\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}$ are non-negative, so comparing them is equivalent to comparing their squares. The sign of the difference is the sign of the dot product:"),
        eq(
            r"\|\mathbf{u}+\mathbf{v}\|^2 - \bigl(\|\mathbf{u}\|^2+\|\mathbf{v}\|^2\bigr) = 2\mathbf{u}\cdot\mathbf{v}"
        ),
        p(r"<strong>(a)</strong>"),
        eq(
            r"\|\mathbf{u}+\mathbf{v}\|=\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}"
            r" \iff \mathbf{u}\cdot\mathbf{v}=0"
            r" \iff \mathbf{u}\perp\mathbf{v}"
        ),
        p(r"<strong>(b)</strong> Let $\theta$ be the angle between the non-zero vectors, so $0\le\theta\le\pi$ and $\mathbf{u}\cdot\mathbf{v}=\|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta$."),
        eq(
            r"\|\mathbf{u}+\mathbf{v}\|>\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}"
            r" \iff \mathbf{u}\cdot\mathbf{v}>0"
            r" \iff \cos\theta>0"
            r" \iff 0\le\theta<\dfrac{\pi}{2}"
        ),
        p(
            r"Thus $\mathbf{u}\cdot\mathbf{v}>0$ precisely when the angle is strictly less than a right angle. "
            r"That includes an acute angle $0<\theta<\dfrac{\pi}{2}$, and also the case $\theta=0$ "
            r"in which the vectors are positive scalar multiples of each other."
        ),
        p(r"<strong>(c)</strong>"),
        eq(
            r"\|\mathbf{u}+\mathbf{v}\|<\sqrt{\|\mathbf{u}\|^2+\|\mathbf{v}\|^2}"
            r" \iff \mathbf{u}\cdot\mathbf{v}<0"
            r" \iff \cos\theta<0"
            r" \iff \dfrac{\pi}{2}<\theta\le\pi"
        ),
        p(
            r"This is the condition that the angle is obtuse, including the straight angle "
            r"$\theta=\pi$ when the vectors point in opposite directions."
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"Find a vector perpendicular to both $-\mathbf{i}+\mathbf{j}-3\mathbf{k}$ "
                r"and $-2\mathbf{i}+3\mathbf{j}-3\mathbf{k}$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let $\mathbf{n}=x\mathbf{i}+y\mathbf{j}+z\mathbf{k}$. Perpendicularity to both given vectors means both dot products vanish:"
        ),
        eq(r"-x+y-3z=0 \qquad (1)"),
        eq(r"-2x+3y-3z=0 \qquad (2)"),
        p(r"From $(1)$, $y=x+3z$. Substitute into $(2)$:"),
        eq(r"-2x+3(x+3z)-3z=0"),
        eq(r"-2x+3x+9z-3z=0 \quad\Rightarrow\quad x+6z=0 \quad\Rightarrow\quad x=-6z"),
        eq(r"y=-6z+3z=-3z"),
        p(r"The solutions are all scalar multiples of one vector. Taking $z=-1$ gives a particular choice:"),
        eq(r"\mathbf{n}=6\mathbf{i}+3\mathbf{j}-\mathbf{k}"),
        p(r"Check:"),
        eq(r"(6,3,-1)\cdot(-1,1,-3)=-6+3+3=0"),
        eq(r"(6,3,-1)\cdot(-2,3,-3)=-12+9+3=0"),
        p(
            r"<strong>Answer:</strong> $6\mathbf{i}+3\mathbf{j}-\mathbf{k}$ "
            r"(or any non-zero scalar multiple)."
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            p(
                r"Given $A(3,-2,1)$, $B(1,-3,5)$ and $C(2,1,z)$, find all values of $z$ so that:"
            ),
            p(r"(a) $\triangle ABC$ is isosceles;"),
            p(r"(b) $\triangle ABC$ is right-angled."),
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Write the side vectors from the given coordinates:"),
        eq(
            r"\overrightarrow{AB}=\begin{pmatrix}-2\\-1\\4\end{pmatrix},\quad"
            r"\overrightarrow{AC}=\begin{pmatrix}-1\\3\\z-1\end{pmatrix},\quad"
            r"\overrightarrow{BC}=\begin{pmatrix}1\\4\\z-5\end{pmatrix}"
        ),
        eq(r"|\overrightarrow{AB}|^2=4+1+16=21"),
        eq(r"|\overrightarrow{AC}|^2=1+9+(z-1)^2=10+(z-1)^2"),
        eq(r"|\overrightarrow{BC}|^2=1+16+(z-5)^2=17+(z-5)^2"),
        p(
            r"The points are never collinear. The $\mathbf{k}$-component of "
            r"$\overrightarrow{AB}\times\overrightarrow{AC}$ is"
        ),
        eq(r"(-2)(3)-(-1)(-1)=-6-1=-7"),
        p(r"which is independent of $z$ and never zero. So every real $z$ gives a non-degenerate triangle, and it is enough to equate side lengths or set a dot product to zero."),
        p(r"<strong>(a) Isosceles.</strong> At least two side lengths are equal."),
        p(r"Case $|\overrightarrow{AB}|=|\overrightarrow{AC}|$:"),
        eq(r"21=10+(z-1)^2 \quad\Rightarrow\quad (z-1)^2=11 \quad\Rightarrow\quad z=1\pm\sqrt{11}"),
        p(r"Case $|\overrightarrow{AB}|=|\overrightarrow{BC}|$:"),
        eq(r"21=17+(z-5)^2 \quad\Rightarrow\quad (z-5)^2=4 \quad\Rightarrow\quad z=5\pm 2"),
        p(r"so $z=7$ or $z=3$."),
        p(r"Case $|\overrightarrow{AC}|=|\overrightarrow{BC}|$:"),
        eq(r"10+(z-1)^2=17+(z-5)^2"),
        eq(r"(z-1)^2-(z-5)^2=7"),
        eq(r"\bigl[(z-1)-(z-5)\bigr]\bigl[(z-1)+(z-5)\bigr]=7"),
        eq(r"4(2z-6)=7 \quad\Rightarrow\quad 8z-24=7 \quad\Rightarrow\quad z=\dfrac{31}{8}"),
        p(
            r"These five values are distinct, so there is no equilateral case among them. "
            r"Each value makes exactly one pair of sides equal."
        ),
        p(
            r"<strong>Answer (a):</strong> "
            r"$z=1-\sqrt{11}$, $z=\dfrac{31}{8}$, $z=3$, $z=1+\sqrt{11}$ or $z=7$."
        ),
        p(r"<strong>(b) Right-angled.</strong> The right angle is at one of the vertices, so one of the dot products of the two sides meeting there is zero."),
        p(r"Right angle at $A$: $\overrightarrow{AB}\cdot\overrightarrow{AC}=0$."),
        eq(r"(-2)(-1)+(-1)(3)+4(z-1)=0"),
        eq(r"2-3+4(z-1)=0 \quad\Rightarrow\quad 4(z-1)=1 \quad\Rightarrow\quad z=\dfrac{5}{4}"),
        p(r"Right angle at $B$: $\overrightarrow{BA}\cdot\overrightarrow{BC}=0$. Here $\overrightarrow{BA}=(2,1,-4)$ and $\overrightarrow{BC}=(1,4,z-5)$, so"),
        eq(r"2+4+(-4)(z-5)=0"),
        eq(r"6-4(z-5)=0 \quad\Rightarrow\quad z-5=\dfrac{3}{2} \quad\Rightarrow\quad z=\dfrac{13}{2}"),
        p(r"Right angle at $C$: $\overrightarrow{CA}\cdot\overrightarrow{CB}=0$. Here $\overrightarrow{CA}=(1,-3,1-z)$ and $\overrightarrow{CB}=(-1,-4,5-z)$, so"),
        eq(r"(1)(-1)+(-3)(-4)+(1-z)(5-z)=0"),
        eq(r"11+(1-z)(5-z)=0"),
        eq(r"11+5-6z+z^2=0 \quad\Rightarrow\quad z^2-6z+16=0"),
        p(r"The discriminant is $36-64=-28<0$, so there is no real $z$ for which the right angle is at $C$."),
        p(
            r"<strong>Answer (b):</strong> $z=\dfrac{5}{4}$ (right-angled at $A$) "
            r"or $z=\dfrac{13}{2}$ (right-angled at $B$)."
        ),
    ]
