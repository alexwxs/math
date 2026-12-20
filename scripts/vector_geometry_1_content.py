"""Vector Geometry (I) — questions and solutions from the Term 3 worksheet."""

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


def vector_geometry_1_blocks() -> list[str]:
    planes = "/year12/media/vg1_q2_planes.png"
    assoc = "/year12/media/vg1_q1_associative.png"
    oayb = "/year12/media/vg1_q2_level3.png"
    return [
        '<h1 class="section">Vector Geometry (I)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(r"(a) Find $\mathbf{u}$ and $\mathbf{v}$ if"),
            eq(r"2\mathbf{u}+\mathbf{v}=-\mathbf{i}+6\mathbf{j}"),
            p(r"and"),
            eq(r"2(\mathbf{u}+\mathbf{v})=2\mathbf{i}-10\mathbf{j}."),
            p(r"(b) Find $\lambda$ and $\mu$ if $\lambda(2,\mu)=\mu(1,-2)$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"From the second equation,"),
        eq(r"\mathbf{u}+\mathbf{v}=\mathbf{i}-5\mathbf{j}"),
        p(r"Subtract this from the first equation $2\mathbf{u}+\mathbf{v}=-\mathbf{i}+6\mathbf{j}$:"),
        eq(r"(2\mathbf{u}+\mathbf{v})-(\mathbf{u}+\mathbf{v})=\mathbf{u}=(-\mathbf{i}+6\mathbf{j})-(\mathbf{i}-5\mathbf{j})=-2\mathbf{i}+11\mathbf{j}"),
        p(r"Then"),
        eq(
            r"\mathbf{v}=(\mathbf{i}-5\mathbf{j})-\mathbf{u}"
            r"=(\mathbf{i}-5\mathbf{j})-(-2\mathbf{i}+11\mathbf{j})"
            r"=3\mathbf{i}-16\mathbf{j}"
        ),
        p(r"<strong>Check:</strong>"),
        eq(r"2\mathbf{u}+\mathbf{v}=2(-2\mathbf{i}+11\mathbf{j})+(3\mathbf{i}-16\mathbf{j})=-\mathbf{i}+6\mathbf{j}"),
        eq(r"2(\mathbf{u}+\mathbf{v})=2(\mathbf{i}-5\mathbf{j})=2\mathbf{i}-10\mathbf{j}"),
        p(
            r"<strong>Answer:</strong> $\mathbf{u}=-2\mathbf{i}+11\mathbf{j}$, "
            r"$\mathbf{v}=3\mathbf{i}-16\mathbf{j}$."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Equating components of $\lambda(2,\mu)=\mu(1,-2)$ gives"),
        eq(r"(2\lambda,\,\lambda\mu)=(\mu,\,-2\mu)"),
        p(r"so $2\lambda=\mu$ and $\lambda\mu=-2\mu$."),
        p(r"If $\mu=0$, then $2\lambda=0$, so $\lambda=0$. The pair $(\lambda,\mu)=(0,0)$ works."),
        p(r"If $\mu\neq 0$, cancel $\mu$ in the second equation to get $\lambda=-2$. Then $2(-2)=\mu$, so $\mu=-4$."),
        p(
            r"<strong>Answer:</strong> $(\lambda,\mu)=(0,0)$ or $(\lambda,\mu)=(-2,-4)$."
        ),
        # ---------- Exercise 1 Question 2 ----------
        '<h2 class="question">Exercise 1 — Question 2</h2>',
        question_box(
            p(
                r"(a) Use a diagram to show that the distances from the vector "
                r"$\mathbf{u}=(x_0,y_0,z_0)$ to the $x$-$y$, $y$-$z$ and $x$-$z$ planes "
                r"are $z_0$, $x_0$ and $y_0$ respectively."
            ),
            p(
                r"(b) If $\alpha$, $\beta$, $\gamma$ are the angles that the vector "
                r"$\mathbf{u}=(x_0,y_0,z_0)$ makes with the positive $x$, $y$ and $z$-axes "
                r"respectively, prove that "
                r"$\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$."
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"Identify the tip of $\mathbf{u}$ with the point $P(x_0,y_0,z_0)$, taking the "
            r"common initial point as the origin $O$."
        ),
        p(r"The perpendicular distances from $P$ to the coordinate planes are:"),
        p(
            r"• $x$-$y$ plane ($z=0$): foot $(x_0,y_0,0)$, distance $|z_0|$ (shown as $z_0$ in the first octant)."
        ),
        p(r"• $y$-$z$ plane ($x=0$): foot $(0,y_0,z_0)$, distance $|x_0|$ (shown as $x_0$)."),
        p(r"• $x$-$z$ plane ($y=0$): foot $(x_0,0,z_0)$, distance $|y_0|$ (shown as $y_0$)."),
        figure(planes, "Distances from u to the coordinate planes"),
        p(
            r"Hence the distances from $\mathbf{u}=(x_0,y_0,z_0)$ to the $x$-$y$, $y$-$z$ and "
            r"$x$-$z$ planes are $z_0$, $x_0$ and $y_0$ respectively."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Let $r=|\mathbf{u}|=\sqrt{x_0^2+y_0^2+z_0^2}$ (assume $\mathbf{u}\neq\mathbf{0}$). Then"),
        eq(r"\cos\alpha=\dfrac{x_0}{r},\qquad \cos\beta=\dfrac{y_0}{r},\qquad \cos\gamma=\dfrac{z_0}{r}"),
        p(r"so"),
        eq(
            r"\cos^2\alpha+\cos^2\beta+\cos^2\gamma"
            r"=\dfrac{x_0^2+y_0^2+z_0^2}{r^2}=\dfrac{r^2}{r^2}=1"
        ),
        p(r"<strong>Hence $\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$.</strong>"),
        # ---------- Exercise 2 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"Use vector geometry to prove that "
                r"$(\mathbf{u}+\mathbf{v})+\mathbf{w}=\mathbf{u}+(\mathbf{v}+\mathbf{w})$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"Let $O$ be an origin. Represent the vectors by directed segments "
            r"$\overrightarrow{OA}=\mathbf{u}$, $\overrightarrow{AB}=\mathbf{v}$ and "
            r"$\overrightarrow{BC}=\mathbf{w}$."
        ),
        p(r"By the triangle law,"),
        eq(r"\overrightarrow{OB}=\overrightarrow{OA}+\overrightarrow{AB}=\mathbf{u}+\mathbf{v}"),
        eq(
            r"\overrightarrow{OC}=\overrightarrow{OB}+\overrightarrow{BC}"
            r"=(\mathbf{u}+\mathbf{v})+\mathbf{w}"
        ),
        p(r"Also $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\mathbf{v}+\mathbf{w}$, so"),
        eq(
            r"\overrightarrow{OC}=\overrightarrow{OA}+\overrightarrow{AC}"
            r"=\mathbf{u}+(\mathbf{v}+\mathbf{w})"
        ),
        p(
            r"Therefore both sides equal the same vector $\overrightarrow{OC}$:"
        ),
        eq(r"(\mathbf{u}+\mathbf{v})+\mathbf{w}=\mathbf{u}+(\mathbf{v}+\mathbf{w})"),
        figure(assoc, "Geometric proof of associativity of vector addition"),
        p(
            r"<strong>Hence vector addition is associative.</strong> "
            r"The same construction works in three dimensions."
        ),
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"Simplify $2(3\mathbf{u}-2\mathbf{v})+(\mathbf{u}-3\mathbf{v})$, "
                r"stating all definitions and rules used in each step."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"By the distributive law of scalar multiplication over vector subtraction,"),
        eq(r"2(3\mathbf{u}-2\mathbf{v})=2\cdot(3\mathbf{u})-2\cdot(2\mathbf{v})=6\mathbf{u}-4\mathbf{v}"),
        p(
            r"(using also $(k\ell)\mathbf{a}=k(\ell\mathbf{a})$ for scalars $k,\ell$). "
            r"Adding $\mathbf{u}-3\mathbf{v}$ and using the associative and commutative laws of vector addition,"
        ),
        eq(
            r"2(3\mathbf{u}-2\mathbf{v})+(\mathbf{u}-3\mathbf{v})"
            r"=(6\mathbf{u}-4\mathbf{v})+(\mathbf{u}-3\mathbf{v})"
            r"=6\mathbf{u}+\mathbf{u}-4\mathbf{v}-3\mathbf{v}"
        ),
        p(r"Collect like terms (distributive law again):"),
        eq(r"=(6+1)\mathbf{u}+(-4-3)\mathbf{v}=7\mathbf{u}-7\mathbf{v}=7(\mathbf{u}-\mathbf{v})"),
        p(r"<strong>Answer:</strong> $7(\mathbf{u}-\mathbf{v})$."),
        '<h2 class="question">Exercise 2 — Question 3</h2>',
        question_box(
            p(
                r"Given that "
                r"$x\begin{pmatrix}1\\2\\7\end{pmatrix}"
                r"-y\begin{pmatrix}0\\1\\3\end{pmatrix}"
                r"-z\begin{pmatrix}3\\-2\\5\end{pmatrix}"
                r"=\begin{pmatrix}-5\\16\\19\end{pmatrix}$, "
                r"where $x,y,z\in\mathbb{R}$, find $x$, $y$ and $z$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Equating components yields the linear system"),
        eq(r"x-3z=-5"),
        eq(r"2x-y+2z=16"),
        eq(r"7x-3y-5z=19"),
        p(r"From the first equation, $x=3z-5$. Substitute into the second:"),
        eq(r"2(3z-5)-y+2z=16 \Rightarrow 8z-y=26 \Rightarrow y=8z-26"),
        p(r"Substitute $x=3z-5$ and $y=8z-26$ into the third equation:"),
        eq(r"7(3z-5)-3(8z-26)-5z=19"),
        eq(r"21z-35-24z+78-5z=19"),
        eq(r"-8z+43=19 \Rightarrow -8z=-24 \Rightarrow z=3"),
        p(r"Hence $x=3\cdot 3-5=4$ and $y=8\cdot 3-26=-2$."),
        p(r"<strong>Check:</strong>"),
        eq(
            r"4\begin{pmatrix}1\\2\\7\end{pmatrix}"
            r"-(-2)\begin{pmatrix}0\\1\\3\end{pmatrix}"
            r"-3\begin{pmatrix}3\\-2\\5\end{pmatrix}"
            r"=\begin{pmatrix}4\\8\\28\end{pmatrix}"
            r"+\begin{pmatrix}0\\2\\6\end{pmatrix}"
            r"-\begin{pmatrix}9\\-6\\15\end{pmatrix}"
            r"=\begin{pmatrix}-5\\16\\19\end{pmatrix}"
        ),
        p(r"<strong>Answer:</strong> $x=4$, $y=-2$, $z=3$."),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"The points $A$, $B$, $C$ and $D$ form a parallelogram, where "
                r"$A=\begin{pmatrix}-1\\2\\1\end{pmatrix}$, "
                r"$B=\begin{pmatrix}-3\\5\\2\end{pmatrix}$ and "
                r"$C=\begin{pmatrix}1\\3\\4\end{pmatrix}$. "
                r"Find the possible position vectors of $D$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"The vertex order is not specified, so any one of $A$, $B$ or $C$ may be opposite $D$. "
            r"Equivalently, the midpoint of one diagonal equals the midpoint of the other."
        ),
        p(r"<strong>Case 1:</strong> $AB$ and $CD$ are diagonals."),
        eq(r"\dfrac{A+B}{2}=\dfrac{C+D}{2}\Rightarrow D=A+B-C"),
        eq(
            r"D=\begin{pmatrix}-1\\2\\1\end{pmatrix}"
            r"+\begin{pmatrix}-3\\5\\2\end{pmatrix}"
            r"-\begin{pmatrix}1\\3\\4\end{pmatrix}"
            r"=\begin{pmatrix}-5\\4\\-1\end{pmatrix}"
        ),
        p(r"<strong>Case 2:</strong> $AC$ and $BD$ are diagonals."),
        eq(r"D=A+C-B=\begin{pmatrix}-1\\2\\1\end{pmatrix}+\begin{pmatrix}1\\3\\4\end{pmatrix}-\begin{pmatrix}-3\\5\\2\end{pmatrix}=\begin{pmatrix}3\\0\\3\end{pmatrix}"),
        p(r"<strong>Case 3:</strong> $BC$ and $AD$ are diagonals."),
        eq(r"D=B+C-A=\begin{pmatrix}-3\\5\\2\end{pmatrix}+\begin{pmatrix}1\\3\\4\end{pmatrix}-\begin{pmatrix}-1\\2\\1\end{pmatrix}=\begin{pmatrix}-1\\6\\5\end{pmatrix}"),
        p(
            r"<strong>Answer:</strong> "
            r"$\begin{pmatrix}-5\\4\\-1\end{pmatrix}$, "
            r"$\begin{pmatrix}3\\0\\3\end{pmatrix}$ and "
            r"$\begin{pmatrix}-1\\6\\5\end{pmatrix}$."
        ),
        '<h2 class="question">Exercise 3 — Question 2</h2>',
        question_box(
            figure(oayb, "Quadrilateral OAYB with diagonals AB and OY meeting at X"),
            p(
                r"In the diagram, $\overrightarrow{OA}=3\mathbf{a}$, $\overrightarrow{OB}=6\mathbf{b}$ "
                r"and $\overrightarrow{YB}=5\mathbf{a}-\mathbf{b}$."
            ),
            p(r"(a) Express $\overrightarrow{AB}$ and $\overrightarrow{OY}$ in terms of $\mathbf{a}$ and $\mathbf{b}$."),
            p(r"(b) Find the ratio in which $X$ divides $AB$ and $OY$."),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(r"Take $O$ as the origin, so $\mathbf{A}=3\mathbf{a}$ and $\mathbf{B}=6\mathbf{b}$."),
        p(r"Since $\overrightarrow{YB}=\mathbf{B}-\mathbf{Y}=5\mathbf{a}-\mathbf{b}$,"),
        eq(r"\mathbf{Y}=\mathbf{B}-(5\mathbf{a}-\mathbf{b})=6\mathbf{b}-5\mathbf{a}+\mathbf{b}=-5\mathbf{a}+7\mathbf{b}"),
        eq(r"\overrightarrow{AB}=\mathbf{B}-\mathbf{A}=6\mathbf{b}-3\mathbf{a}=-3\mathbf{a}+6\mathbf{b}"),
        eq(r"\overrightarrow{OY}=\mathbf{Y}=-5\mathbf{a}+7\mathbf{b}"),
        p(
            r"<strong>Answer:</strong> $\overrightarrow{AB}=-3\mathbf{a}+6\mathbf{b}$, "
            r"$\overrightarrow{OY}=-5\mathbf{a}+7\mathbf{b}$."
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(r"Let $X$ divide $AB$ in the ratio $\lambda:1$, so"),
        eq(r"\mathbf{X}=\dfrac{\mathbf{A}+\lambda\mathbf{B}}{\lambda+1}=\dfrac{3\mathbf{a}+6\lambda\mathbf{b}}{\lambda+1}"),
        p(r"Let $X$ also divide $OY$ in the ratio $\mu:1$, so"),
        eq(r"\mathbf{X}=\dfrac{\mu\mathbf{Y}}{\mu+1}=\dfrac{\mu(-5\mathbf{a}+7\mathbf{b})}{\mu+1}"),
        p(r"Equating coefficients of the independent vectors $\mathbf{a}$ and $\mathbf{b}$,"),
        eq(r"\dfrac{3}{\lambda+1}=\dfrac{-5\mu}{\mu+1},\qquad \dfrac{6\lambda}{\lambda+1}=\dfrac{7\mu}{\mu+1}"),
        p(r"From the second equation, $\lambda=\dfrac{7\mu}{6-\mu}$. Substitute into the first:"),
        eq(r"3(\mu+1)=-5\mu(\lambda+1)"),
        eq(r"3+8\mu=-5\mu\cdot\dfrac{7\mu}{6-\mu}=\dfrac{-35\mu^2}{6-\mu}"),
        eq(r"(3+8\mu)(6-\mu)=-35\mu^2"),
        eq(r"18+48\mu-3\mu-8\mu^2=-35\mu^2"),
        eq(r"27\mu^2+45\mu+18=0"),
        eq(r"3\mu^2+5\mu+2=0\Rightarrow(3\mu+2)(\mu+1)=0"),
        p(r"So $\mu=-1$ (invalid, since $\mu+1=0$) or $\mu=-\dfrac{2}{3}$."),
        eq(r"\lambda=\dfrac{7(-\tfrac{2}{3})}{6-(-\tfrac{2}{3})}=\dfrac{-\tfrac{14}{3}}{\tfrac{20}{3}}=-\dfrac{7}{10}"),
        p(
            r"Hence $X$ divides $AB$ externally in the ratio $7:10$, and divides $OY$ "
            r"externally in the ratio $2:3$."
        ),
        p(
            r"<strong>Answer:</strong> $X$ divides $AB$ in the ratio $7:10$ externally, "
            r"and divides $OY$ in the ratio $2:3$ externally."
        ),
    ]
