"""Vector Geometry (III) — questions and solutions from the Term 3 worksheet."""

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


def vector_geometry_3_blocks() -> list[str]:
    resolve = "/year12/media/vg3_ex1_q1_resolve.png"
    medians = "/year12/media/vg3_ex2_q2_medians.png"
    forces = "/year12/media/vg3_ex3_q1_forces.png"
    return [
        '<h1 class="section">Vector Geometry (III)</h1>',
        p(
            r"<em>Source: Year 12 (A1) Mathematics Extension 1 — Optional Challenging Questions "
            r"(Level 3).</em>"
        ),
        # ---------- Exercise 1 ----------
        '<h2 class="question">Exercise 1 — Question 1</h2>',
        question_box(
            p(
                r"$\mathbf{u}$ and $\mathbf{v}$ are non-zero vectors in $\mathbb{R}^3$, and vectors "
                r"$\mathbf{a}$ and $\mathbf{b}$ are parallel and perpendicular to $\mathbf{v}$ respectively, "
                r"as illustrated in the diagram. Prove that"
            ),
            eq(
                r"\mathbf{a}=\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\mathbf{v}"
                r"\quad\text{and}\quad"
                r"\mathbf{b}=\mathbf{u}-\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\mathbf{v}"
            ),
            figure(
                resolve,
                "Vector u resolved into a parallel to v and b perpendicular to v",
            ),
        ),
        '<h3 class="solution">Solution</h3>',
        p(
            r"The diagram is the triangle law for $\mathbf{u}$: the hypotenuse is $\mathbf{u}$ "
            r"and the legs are $\mathbf{a}$ and $\mathbf{b}$, so"
        ),
        eq(r"\mathbf{u}=\mathbf{a}+\mathbf{b}"),
        p(
            r"with $\mathbf{a}$ parallel to $\mathbf{v}$ and $\mathbf{b}$ perpendicular to $\mathbf{v}$. "
            r"Since $\mathbf{v}\neq\mathbf{0}$ and $\mathbf{a}$ is parallel to $\mathbf{v}$, there is a scalar $\lambda$ such that"
        ),
        eq(r"\mathbf{a}=\lambda\mathbf{v}"),
        p(r"and the right angle gives"),
        eq(r"\mathbf{b}\cdot\mathbf{v}=0"),
        p(r"Dot both sides of $\mathbf{u}=\mathbf{a}+\mathbf{b}$ with $\mathbf{v}$:"),
        eq(
            r"\mathbf{u}\cdot\mathbf{v}"
            r"=(\lambda\mathbf{v}+\mathbf{b})\cdot\mathbf{v}"
            r"=\lambda\|\mathbf{v}\|^2+\mathbf{b}\cdot\mathbf{v}"
            r"=\lambda\|\mathbf{v}\|^2"
        ),
        p(r"Hence, since $\|\mathbf{v}\|\neq 0$,"),
        eq(r"\lambda=\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}"),
        eq(r"\mathbf{a}=\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\mathbf{v}"),
        p(r"Then $\mathbf{b}=\mathbf{u}-\mathbf{a}$, so"),
        eq(r"\mathbf{b}=\mathbf{u}-\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\mathbf{v}"),
        p(
            r"<strong>This is the required decomposition:</strong> "
            r"$\mathbf{a}$ is the projection of $\mathbf{u}$ onto $\mathbf{v}$, and "
            r"$\mathbf{b}$ is the component of $\mathbf{u}$ perpendicular to $\mathbf{v}$."
        ),
        # ---------- Exercise 2 Question 1 ----------
        '<h2 class="question">Exercise 2 — Question 1</h2>',
        question_box(
            p(
                r"(a) Given any points $A$, $B$ and $C$ in $\mathbb{R}^3$, prove that an expression "
                r"for the area of $\triangle ABC$ is"
            ),
            eq(
                r"\dfrac{1}{2}\sqrt{\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2"
                r"-(\overrightarrow{AB}\cdot\overrightarrow{AC})^2}"
            ),
            p(r"using angles between vectors."),
            p(
                r"(b) Hence, given the points $A$ and $B$, with position vectors "
                r"$\overrightarrow{OA}=\mathbf{u}=(u_1,u_2,u_3)$, "
                r"$\overrightarrow{OB}=\mathbf{v}=(v_1,v_2,v_3)$ and the origin $O$, "
                r"show that the area of $\triangle OAB$ is"
            ),
            eq(
                r"\dfrac{1}{2}\sqrt{(u_1v_2-v_1u_2)^2+(u_1v_3-v_1u_3)^2+(u_2v_3-v_2u_3)^2}"
            ),
        ),
        '<h3 class="solution">Solution (a)</h3>',
        p(
            r"Let $\theta$ be the angle between $\overrightarrow{AB}$ and $\overrightarrow{AC}$, "
            r"so $0\le\theta\le\pi$. The area of a triangle is half the product of two sides "
            r"and the sine of the included angle:"
        ),
        eq(
            r"\text{Area}=\dfrac{1}{2}\,\|\overrightarrow{AB}\|\,\|\overrightarrow{AC}\|\,|\sin\theta|"
        ),
        p(r"Since $|\sin\theta|\ge 0$,"),
        eq(
            r"\text{Area}=\dfrac{1}{2}\sqrt{\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2\sin^2\theta}"
        ),
        p(r"Use $\sin^2\theta=1-\cos^2\theta$ and $\overrightarrow{AB}\cdot\overrightarrow{AC}=\|\overrightarrow{AB}\|\,\|\overrightarrow{AC}\|\cos\theta$:"),
        eq(
            r"\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2\sin^2\theta"
            r"=\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2"
            r"-\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2\cos^2\theta"
        ),
        eq(
            r"=\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2"
            r"-(\overrightarrow{AB}\cdot\overrightarrow{AC})^2"
        ),
        p(r"Therefore"),
        eq(
            r"\text{Area of }\triangle ABC"
            r"=\dfrac{1}{2}\sqrt{\|\overrightarrow{AB}\|^2\,\|\overrightarrow{AC}\|^2"
            r"-(\overrightarrow{AB}\cdot\overrightarrow{AC})^2}"
        ),
        '<h3 class="solution">Solution (b)</h3>',
        p(
            r"Apply (a) to $\triangle OAB$, taking the two sides from $O$. "
            r"Then $\overrightarrow{OA}=\mathbf{u}$ and $\overrightarrow{OB}=\mathbf{v}$, so"
        ),
        eq(
            r"\text{Area}=\dfrac{1}{2}\sqrt{\|\mathbf{u}\|^2\,\|\mathbf{v}\|^2-(\mathbf{u}\cdot\mathbf{v})^2}"
        ),
        p(r"It remains to show that the expression under the square root is the given sum of squares. Expand"),
        eq(r"\|\mathbf{u}\|^2=u_1^2+u_2^2+u_3^2,\qquad \|\mathbf{v}\|^2=v_1^2+v_2^2+v_3^2"),
        eq(r"\mathbf{u}\cdot\mathbf{v}=u_1v_1+u_2v_2+u_3v_3"),
        p(
            r"In $\|\mathbf{u}\|^2\|\mathbf{v}\|^2-(\mathbf{u}\cdot\mathbf{v})^2$ the three terms "
            r"$u_1^2v_1^2$, $u_2^2v_2^2$ and $u_3^2v_3^2$ cancel, and what remains is"
        ),
        eq(
            r"u_1^2v_2^2+u_2^2v_1^2-2u_1u_2v_1v_2"
            r"+u_1^2v_3^2+u_3^2v_1^2-2u_1u_3v_1v_3"
            r"+u_2^2v_3^2+u_3^2v_2^2-2u_2u_3v_2v_3"
        ),
        p(r"Each pair is a square:"),
        eq(r"u_1^2v_2^2+u_2^2v_1^2-2u_1u_2v_1v_2=(u_1v_2-u_2v_1)^2=(u_1v_2-v_1u_2)^2"),
        eq(r"u_1^2v_3^2+u_3^2v_1^2-2u_1u_3v_1v_3=(u_1v_3-u_3v_1)^2=(u_1v_3-v_1u_3)^2"),
        eq(r"u_2^2v_3^2+u_3^2v_2^2-2u_2u_3v_2v_3=(u_2v_3-u_3v_2)^2=(u_2v_3-v_2u_3)^2"),
        p(r"Hence"),
        eq(
            r"\text{Area of }\triangle OAB"
            r"=\dfrac{1}{2}\sqrt{(u_1v_2-v_1u_2)^2+(u_1v_3-v_1u_3)^2+(u_2v_3-v_2u_3)^2}"
        ),
        # ---------- Exercise 2 Question 2 ----------
        '<h2 class="question">Exercise 2 — Question 2</h2>',
        question_box(
            p(
                r"Using vector geometry, prove that the medians of a triangle are concurrent "
                r"at a point located on each median $\dfrac{2}{3}$ of the way from the vertex "
                r"to the opposite midpoint."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        figure(medians, "Triangle ABC with medians concurrent at the centroid G"),
        p(
            r"Let the position vectors of the vertices $A$, $B$ and $C$, relative to an origin $O$, "
            r"be $\mathbf{A}$, $\mathbf{B}$ and $\mathbf{C}$."
        ),
        p(r"The midpoint $M_a$ of $BC$ has position vector"),
        eq(r"\mathbf{M}_a=\dfrac{\mathbf{B}+\mathbf{C}}{2}"),
        p(
            r"The point $G$ which lies $\dfrac{2}{3}$ of the way from $A$ to $M_a$ is"
        ),
        eq(
            r"\mathbf{G}"
            r"=\mathbf{A}+\dfrac{2}{3}(\mathbf{M}_a-\mathbf{A})"
            r"=\dfrac{1}{3}\mathbf{A}+\dfrac{2}{3}\mathbf{M}_a"
        ),
        eq(
            r"\mathbf{G}"
            r"=\dfrac{1}{3}\mathbf{A}+\dfrac{2}{3}\cdot\dfrac{\mathbf{B}+\mathbf{C}}{2}"
            r"=\dfrac{\mathbf{A}+\mathbf{B}+\mathbf{C}}{3}"
        ),
        p(r"The same calculation from the other vertices gives the same point. From $B$ to the midpoint $M_b=\dfrac{\mathbf{A}+\mathbf{C}}{2}$ of $AC$,"),
        eq(
            r"\mathbf{B}+\dfrac{2}{3}\left(\dfrac{\mathbf{A}+\mathbf{C}}{2}-\mathbf{B}\right)"
            r"=\dfrac{\mathbf{A}+\mathbf{B}+\mathbf{C}}{3}"
        ),
        p(r"and from $C$ to the midpoint $M_c=\dfrac{\mathbf{A}+\mathbf{B}}{2}$ of $AB$,"),
        eq(
            r"\mathbf{C}+\dfrac{2}{3}\left(\dfrac{\mathbf{A}+\mathbf{B}}{2}-\mathbf{C}\right)"
            r"=\dfrac{\mathbf{A}+\mathbf{B}+\mathbf{C}}{3}"
        ),
        p(
            r"So the three medians all pass through $G=\dfrac{\mathbf{A}+\mathbf{B}+\mathbf{C}}{3}$, "
            r"and on each median that point is $\dfrac{2}{3}$ of the way from the vertex to the opposite midpoint "
            r"(equivalently, it divides each median in the ratio $2:1$)."
        ),
        p(
            r"<strong>Hence the medians are concurrent at the centroid, "
            r"two-thirds of the way along each median from the vertex.</strong>"
        ),
        # ---------- Exercise 2 Question 3 ----------
        '<h2 class="question">Exercise 2 — Question 3</h2>',
        question_box(
            p(
                r"The position vectors of $A$, $B$ and $C$ in $\mathbb{R}^3$ are "
                r"$\overrightarrow{OA}=\mathbf{a}$, $\overrightarrow{OB}=\mathbf{b}$ and "
                r"$\overrightarrow{OC}=\mathbf{c}$. If $\overrightarrow{OC}$ is perpendicular to "
                r"$\overrightarrow{AB}$ and $\overrightarrow{OB}$ is perpendicular to $\overrightarrow{AC}$, "
                r"prove that $\overrightarrow{OA}$ is perpendicular to $\overrightarrow{BC}$."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        p(r"Write the side vectors in terms of the position vectors:"),
        eq(
            r"\overrightarrow{AB}=\mathbf{b}-\mathbf{a},\qquad"
            r"\overrightarrow{AC}=\mathbf{c}-\mathbf{a},\qquad"
            r"\overrightarrow{BC}=\mathbf{c}-\mathbf{b}"
        ),
        p(r"The two given perpendicularities are"),
        eq(r"\mathbf{c}\cdot(\mathbf{b}-\mathbf{a})=0 \qquad (1)"),
        eq(r"\mathbf{b}\cdot(\mathbf{c}-\mathbf{a})=0 \qquad (2)"),
        p(r"Expand:"),
        eq(r"\mathbf{c}\cdot\mathbf{b}=\mathbf{c}\cdot\mathbf{a} \qquad\text{from (1)}"),
        eq(r"\mathbf{b}\cdot\mathbf{c}=\mathbf{b}\cdot\mathbf{a} \qquad\text{from (2)}"),
        p(r"The dot product is symmetric, so $\mathbf{c}\cdot\mathbf{b}=\mathbf{b}\cdot\mathbf{c}$. Therefore"),
        eq(r"\mathbf{a}\cdot\mathbf{c}=\mathbf{a}\cdot\mathbf{b}"),
        eq(r"\mathbf{a}\cdot(\mathbf{c}-\mathbf{b})=0"),
        p(r"That is"),
        eq(r"\overrightarrow{OA}\cdot\overrightarrow{BC}=0"),
        p(r"<strong>Hence $\overrightarrow{OA}$ is perpendicular to $\overrightarrow{BC}$.</strong>"),
        p(
            r"Together with the two given conditions, the three lines $OA$, $OB$ and $OC$ "
            r"are each perpendicular to the opposite side of $\triangle ABC$, so $O$ is the orthocentre."
        ),
        # ---------- Exercise 3 ----------
        '<h2 class="question">Exercise 3 — Question 1</h2>',
        question_box(
            p(
                r"During a show, an object is attached to three drones by inextensible cords. "
                r"Drone $A$ is applying a force of $40\,\mathrm{N}$ on a bearing of $315^\circ$ and "
                r"drone $B$ is applying a force of $48\,\mathrm{N}$ on a bearing of $210^\circ$. "
                r"Assume that the drones fly horizontally with no vertical movement. "
                r"If the object is held stationary in midair, find the bearing of drone $C$ and "
                r"the force it needs to apply to the object, correcting your answers to $2$ decimal places."
            )
        ),
        '<h3 class="solution">Solution</h3>',
        figure(
            forces,
            "Horizontal forces from drones A, B and C, with north marked",
        ),
        p(
            r"The object is stationary, so the three horizontal forces sum to zero. "
            r"Bearings are measured clockwise from north. Resolve each force into an east component "
            r"$F\sin\theta$ and a north component $F\cos\theta$."
        ),
        p(r"Drone $A$: $40\,\mathrm{N}$ at $315^\circ$. Since $\sin 315^\circ=-\dfrac{\sqrt{2}}{2}$ and $\cos 315^\circ=\dfrac{\sqrt{2}}{2}$,"),
        eq(
            r"E_A=40\left(-\dfrac{\sqrt{2}}{2}\right)=-20\sqrt{2},\qquad"
            r"N_A=40\left(\dfrac{\sqrt{2}}{2}\right)=20\sqrt{2}"
        ),
        p(r"Drone $B$: $48\,\mathrm{N}$ at $210^\circ$. Since $\sin 210^\circ=-\dfrac{1}{2}$ and $\cos 210^\circ=-\dfrac{\sqrt{3}}{2}$,"),
        eq(
            r"E_B=48\left(-\dfrac{1}{2}\right)=-24,\qquad"
            r"N_B=48\left(-\dfrac{\sqrt{3}}{2}\right)=-24\sqrt{3}"
        ),
        p(r"Drone $C$ must cancel the sum of these, so"),
        eq(r"E_C=-(E_A+E_B)=20\sqrt{2}+24"),
        eq(r"N_C=-(N_A+N_B)=-20\sqrt{2}+24\sqrt{3}"),
        p(r"Numerically, $\sqrt{2}\approx 1.4142136$ and $\sqrt{3}\approx 1.7320508$, so"),
        eq(r"E_C\approx 28.284271+24=52.284271"),
        eq(r"N_C\approx -28.284271+41.569219=13.284948"),
        p(r"Both components are positive, so $C$ points into the north-east quadrant. The magnitude is"),
        eq(
            r"|\mathbf{F}_C|=\sqrt{E_C^2+N_C^2}"
            r"\approx\sqrt{52.284271^2+13.284948^2}"
            r"\approx 53.9457"
        ),
        p(r"The bearing, measured from north toward east, is"),
        eq(
            r"\tan^{-1}\!\left(\dfrac{E_C}{N_C}\right)"
            r"\approx\tan^{-1}\!\left(\dfrac{52.284271}{13.284948}\right)"
            r"\approx 75.7434^\circ"
        ),
        p(r"Correct to $2$ decimal places:"),
        p(
            r"<strong>Answer:</strong> drone $C$ applies a force of $53.95\,\mathrm{N}$ "
            r"on a bearing of $75.74^\circ$."
        ),
    ]
