#!/usr/bin/env python3
"""Generate project/web/exam-mode/index.html.

The exam-mode page is deliberately static HTML so it works from file://, prints
cleanly, and can be indexed without a build step at runtime.  This script is
only a maintainer convenience: it holds the curated in-exam triggers and the
topic frequency counts copied from project/web/exams/index.html, and writes the
final page.

Run:  python3 project/tools/build_exam_cards.py
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "project" / "web" / "exam-mode" / "index.html"

# Copied from the FREQ table in project/web/exams/index.html.  Keep in sync
# with the exam cockpit; the generated page states the source explicitly.
FREQ = {
    "thermodynamics": [3, 3, 4, 4, 0, 0, 6, 4, 5],
    "forces": [2, 2, 2, 6, 4, 2, 3, 2, 3],
    "kinematics-1d": [2, 2, 4, 1, 2, 3, 1, 2, 2],
    "rotation": [4, 3, 2, 1, 3, 2, 1, 1, 2],
    "collisions": [2, 2, 3, 1, 1, 2, 1, 0, 0],
    "kinematics-2d": [0, 1, 1, 5, 1, 1, 0, 1, 1],
    "uncertainties": [0, 0, 0, 0, 3, 1, 2, 2, 1],
    "magnetic-fields-forces": [0, 0, 0, 0, 0, 0, 4, 2, 2],
    "heat-pumps": [0, 1, 0, 0, 0, 0, 2, 2, 0],
    "harmonic-motion": [1, 0, 0, 0, 0, 2, 1, 0, 0],
    "electric-charges-fields": [0, 0, 0, 0, 0, 0, 1, 2, 1],
    "gravitation": [1, 0, 0, 0, 0, 0, 1, 0, 1],
    "work-and-energy": [0, 0, 1, 0, 0, 1, 0, 1, 0],
    "electromagnetic-induction": [0, 0, 0, 0, 0, 0, 1, 2, 0],
    "energy-conservation": [0, 0, 1, 0, 0, 0, 0, 0, 1],
    "electric-potential-currents": [0, 0, 0, 0, 0, 0, 1, 1, 0],
    "sources-magnetic-field": [0, 0, 0, 0, 0, 0, 1, 1, 0],
    "potential-energy": [0, 0, 0, 0, 0, 0, 0, 0, 1],
    "equations-of-motion": [0, 0, 0, 0, 0, 0, 0, 0, 0],
    "sustainability-flywheels": [0, 0, 0, 0, 0, 0, 0, 0, 0],
    "generators-motors": [0, 0, 0, 0, 0, 0, 0, 0, 0],
}

BAND_LABEL = {
    "revise-first": "Revise first",
    "standard": "Standard",
    "light": "Light",
    "syllabus": "Syllabus only",
}

BAND_HELP = {
    "revise-first": "Frequent and spread across many papers.",
    "standard": "Several questions; know the decision rules.",
    "light": "Thin paper evidence; one clean method is enough.",
    "syllabus": "No past-paper evidence; revise from the lectures.",
}

# (slug, title, priority, band, archetype, triggers, formulas, traps, checks, stuck)
# Equations use \( ... \) or \[ ... \] and are rendered by KaTeX.
CARDS = [
    (
        "thermodynamics", "Thermodynamics", "HIGH", "revise-first",
        "A cycle or process problem: label every leg, then apply the first law with the course sign convention.",
        [
            ("\\(P\\) constant", "Isobaric: \\(W=p\\Delta V\\), \\(Q=nC_p\\Delta T\\)."),
            ("\\(V\\) constant", "Isochoric: \\(W=0\\), \\(Q=\\Delta E\\)."),
            ("\\(T\\) constant", "Isothermal ideal gas: \\(\\Delta E=0\\), \\(W=nRT\\ln(V_2/V_1)\\)."),
            ("\\(Q=0\\) stated", "Adiabatic: \\(pV^\\gamma=\\text{const}\\), \\(\\Delta E=-W\\)."),
            ("Heating curve with a plateau", "Use \\(Q=mL\\), not \\(mc\\Delta T\\), on the plateau."),
            ("Engine / refrigerator / COP", "Use \\(e=W/Q_h\\) or \\(K=Q_c/W\\); Carnot bound uses kelvin."),
            ("Entropy of system plus surroundings", "Write \\(\\Delta S_{\\rm univ}=\\Delta S_{\\rm sys}+\\Delta S_{\\rm surr}\\ge 0\\)."),
        ],
        [
            (r"\(T_{\\rm K}=t_{\\rm C}+273.15\)", "Temperature conversion; only differences are equal in K and °C."),
            (r"\(Q=mc\\Delta T,\\quad Q=mL\)", "Sensible heat away from a phase change; latent heat on a plateau."),
            (r"\(pV=nRT=Nk_BT\)", "Ideal gas; absolute temperature, SI volume and pressure."),
            (r"\(\\Delta E=Q-W,\\quad W=\\int p\\,dV\)", "First law; \\(W\\) is work done by the gas, \\(Q\\) into the gas."),
            (r"\(W_{\\rm iso}=nRT\\ln\\frac{V_2}{V_1},\\quad pV^\\gamma=\\text{const}\)", "Isothermal and reversible adiabatic ideal-gas legs."),
            (r"\(e_C=1-\\frac{T_c}{T_h},\\quad K_{P,C}=\\frac{T_h}{T_h-T_c}\)", "Carnot limits; temperatures in kelvin."),
            (r"\(\\Delta S=\\int\\frac{dQ_{\\rm rev}}{T},\\quad \\Delta S_{\\rm univ}\\ge 0\)", "Entropy; reversible isothermal \\(\\Delta S=Q/T\\)."),
        ],
        [
            "Work done on the gas is not the sign of \\(Q\\) or of \\(\\Delta S\\).",
            "The universe's entropy does not always increase: it is zero for a reversible process.",
            "An adiabatic leg has \\(Q=0\\) by definition; an isochoric leg has \\(W=0\\).",
            "Celsius cannot enter \\(pV=nRT\\), Carnot ratios or \\(\\ln(T_2/T_1)\\).",
        ],
        [
            "Are all temperatures absolute (K)?",
            "Did I label each leg isobaric/isochoric/isothermal/adiabatic before using the first law?",
            "Is \\(W\\) positive for expansion and \\(Q\\) positive into the gas?",
            "Did I use \\(\\gamma=7/5\\) only for a diatomic gas; monatomic is \\(5/3\\)?",
        ],
        "Draw the p–V diagram, label the legs, write the state variables at each corner, then apply \\(\\Delta E=Q-W\\) leg by leg.",
    ),
    (
        "forces", "Forces and Newton's Laws", "HIGH", "revise-first",
        "Choose the system boundary first, draw every real interaction, then write \\(\\sum F=ma\\) along the chosen axes.",
        [
            ("Free-body diagram or number of forces", "List weight, contacts, applied pulls, then use Newton's third law."),
            ("Stack or connected bodies", "Choose the whole system for \\(a\\), then isolate one part for an internal force."),
            ("Incline or rope at an angle", "Resolve perpendicular to the surface first: \\(N=mg\\cos\\theta\\)."),
            ("Friction is static or just about to slip", "Use \\(f_s\\le\\mu_s N\\), not \\(f_k=\\mu_k N\\)."),
            ("Circular path or banked curve", "Use \\(a_c=v^2/r\\) and \\(\\tan\\theta=v^2/(rg)\\)."),
            ("Drag or terminal speed", "At terminal speed \\(F_{\\rm net}=0\\), not \\(v=0\\)."),
        ],
        [
            (r"\(\\vec F_{\\rm net}=\\sum\\vec F_i=m\\vec a\)", "Newton's second law; component-wise, constant mass."),
            (r"\(w=mg,\\quad f_s\\le\\mu_s N,\\quad f_k=\\mu_k N\)", "Weight and Coulomb friction; \\(N\\) from the perpendicular balance."),
            (r"\(N=mg\\cos\\theta,\\quad a=g(\\sin\\theta-\\mu_k\\cos\\theta)\)", "Sliding on an incline; kinetic friction and \\(N\\) on the slope."),
            (r"\(a=\\frac{(M-m)g}{M+m},\\quad T=\\frac{2Mmg}{M+m}\)", "Atwood machine; ideal massless string and pulley."),
            (r"\(a_c=\\frac{v^2}{r}=\\omega^2r,\\quad F_c=ma_c\)", "Uniform circular motion; net force points to the centre."),
            (r"\(\\tan\\theta=\\frac{v^2}{rg}\)", "Banked curve with no friction."),
        ],
        [
            "Friction is a response, not a cause: no friction on a smooth surface.",
            "On an incline \\(N\\ne mg\\); use \\(N=mg\\cos\\theta\\) unless another perpendicular force acts.",
            "Do not answer for a part when the question asks for the whole system.",
            "Friction opposes relative sliding, not necessarily the motion of the body.",
        ],
        [
            "Did I draw only real forces and count each interaction once?",
            "Is \\(N\\) perpendicular to the surface and consistent with the perpendicular acceleration?",
            "Is friction static or kinetic? Did I use the right \\(\\mu\\) and sign?",
            "Did I choose the system before writing the equation?",
        ],
        "Draw the free-body diagram; if several bodies, write the whole-system equation first and then isolate the body whose force is asked for.",
    ),
    (
        "kinematics-1d", "Kinematics in One Dimension", "HIGH", "revise-first",
        "Constant acceleration: list the three knowns, choose the equation missing the fourth, and keep one sign convention.",
        [
            ("Constant acceleration / free fall", "Use the four constant-\\(a\\) equations."),
            ("Graph of \\(x(t)\\) or \\(v(t)\\)", "Slope of \\(v(t)\\) is \\(a\\); area under \\(v(t)\\) is \\(\\Delta x\\)."),
            ("Variable acceleration", "Use \\(v=v_0+\\int a\\,dt\\) and \\(\\Delta x=\\int v\\,dt\\); do not use constant-\\(a\\) equations."),
            ("Two objects or relative motion", "Use \\(v_{AB}=v_A-v_B\\) on a common axis."),
            ("Maximum height / apex", "At the apex \\(v=0\\), but \\(a=-g\\) still acts."),
            ("Piecewise motion", "Split at every change of acceleration and match position/velocity."),
        ],
        [
            (r"\(v=v_0+at\)", "Constant acceleration; no displacement in the equation."),
            (r"\(x=x_0+v_0t+\\tfrac12at^2\)", "Constant acceleration; position at time \\(t\\)."),
            (r"\(v^2=v_0^2+2a\\,\\Delta x\)", "Constant acceleration; time not given."),
            (r"\(\\Delta x=\\tfrac12(v_0+v)t=\\bar v t\)", "Constant acceleration; average velocity."),
            (r"\(v_{AB}=v_A-v_B,\\quad a_{AB}=a_A-a_B\)", "Relative motion on a common axis."),
        ],
        [
            "A prefix or unit error (cm/mm, km/h, minutes) is often the intended distractor.",
            "Use the paper's stated \\(g\\); 9.81 m/s² is the course default, 10 is often a wrong option.",
            "Velocity has sign; speed does not. A negative root may be unphysical for the situation.",
            "Do not use constant-\\(a\\) equations when the graph or statement makes \\(a\\) vary.",
        ],
        [
            "Did I write the positive direction and keep \\(a=-g\\) for upward-positive free fall?",
            "Is acceleration actually constant over the whole interval?",
            "Are all quantities in SI units and consistent prefixes?",
            "Does the answer have the right sign and a plausible magnitude?",
        ],
        "Sketch \\(v(t)\\) and mark the area/slope the question asks for; then pick the constant-\\(a\\) equation with the missing variable.",
    ),
    (
        "rotation", "Rotation, Torque and Angular Momentum", "HIGH", "revise-first",
        "A rigid body on a fixed axis: find the axis, the moment of inertia about that axis, then use torque or angular momentum.",
        [
            ("Rigid body rotating about an axis", "Find \\(I\\) about that axis; use \\(\\sum\\tau=I\\alpha\\)."),
            ("Rolling without slipping", "Use \\(v=R\\omega\\), \\(a=R\\alpha\\), and keep both translational and rotational KE."),
            ("No external torque / collision", "Conserve \\(L=I\\omega\\); a perfectly inelastic spin-up conserves \\(L\\), not \\(K\\)."),
            ("Pulley with mass or hanging block", "Use both \\(\\tau=I\\alpha\\) for the pulley and \\(F=ma\\) for the block."),
            ("Work / power of a torque", "Use \\(W=\\tau\\Delta\\theta\\) and \\(P=\\tau\\omega\\)."),
            ("Graph or scaling question", "Derive the shape from \\(v^2=2ay\\) and \\(\\omega=v/R\\) before choosing a curve."),
        ],
        [
            (r"\(\\omega=\\frac{d\\theta}{dt},\\quad v_t=r\\omega,\\quad a_t=r\\alpha\)", "Angular kinematics; radians and rad/s."),
            (r"\(I=\\sum m_ir_i^2,\\quad I_P=I_{\\rm cm}+Md^2\)", "Moment of inertia; parallel-axis theorem."),
            (r"\(\\sum\\tau=I\\alpha,\\quad \\tau=rF\\sin\\varphi\)", "Rotational Newton's second law; \\(\\tau\\) about the chosen axis."),
            (r"\(K_{\\rm rot}=\\tfrac12I\\omega^2,\\quad K_{\\rm tot}=\\tfrac12Mv_{\\rm cm}^2+\\tfrac12I_{\\rm cm}\\omega^2\)", "Rotational and rolling kinetic energy."),
            (r"\(L=I\\omega,\\quad \\frac{dL}{dt}=\\tau_{\\rm ext}\)", "Angular momentum; conserved when external torque is zero."),
            (r"\(v=R\\omega,\\quad a=\\frac{g\\sin\\theta}{1+I_{\\rm cm}/(MR^2)}\)", "Rolling without slipping down an incline."),
        ],
        [
            "Frictionless bearing does not mean the contact between two discs conserves mechanical energy.",
            "A given ratio is usually an output to decode, not the answer; apply the conservation law with masses/radii.",
            "Do not drop the rotational term \\(\\tfrac12I\\omega^2\\) for a rolling body.",
            "\\(\\omega\\) is not linear in distance fallen under constant acceleration: \\(\\omega\\propto\\sqrt y\\).",
        ],
        [
            "Did I take \\(I\\) about the actual axis, and use the parallel-axis theorem if it is shifted?",
            "Is the rolling/slipping constraint stated or implied?",
            "Are torques signed consistently about the chosen axis?",
            "Does the energy include both translation and rotation?",
        ],
        "Draw the body, mark the axis, write \\(I\\) for that shape about that axis, then choose torque/angular momentum or energy—not both unless needed.",
    ),
    (
        "collisions", "Collisions and Momentum", "HIGH", "revise-first",
        "Isolated collision: momentum is always conserved; energy only if elastic; check the masses and directions before using special-case formulas.",
        [
            ("Short interaction / impact / explosion", "Use impulse \\(J=\\Delta p\\) or momentum conservation."),
            ("Elastic collision", "Conserve momentum and kinetic energy; in 1D use \\(v_{1i}-v_{2i}=-(v_{1f}-v_{2f})\\)."),
            ("Perfectly inelastic", "Common final velocity \\(v_f=(m_1v_1+m_2v_2)/(m_1+m_2)\\)."),
            ("2D collision or explosion", "Conserve momentum separately in \\(x\\) and \\(y\\); draw a vector triangle."),
            ("Energy split / ratio question", "Use \\(K=p^2/(2m)\\) for fixed momentum; do not assume equal masses split equally."),
            ("Impulse from a graph", "Area under \\(F(t)\\) is impulse \\(\\Delta p\\)."),
        ],
        [
            (r"\(\\vec p=m\\vec v,\\quad \\vec J=\\int\\vec F\\,dt=\\Delta\\vec p\)", "Momentum and impulse–momentum theorem."),
            (r"\(m_1\\vec v_{1i}+m_2\\vec v_{2i}=m_1\\vec v_{1f}+m_2\\vec v_{2f}\)", "Momentum conservation for an isolated system."),
            (r"\(e=\\frac{|v_{1f}-v_{2f}|}{|v_{1i}-v_{2i}|}\)", "Coefficient of restitution; 1 elastic, 0 perfectly inelastic."),
            (r"\(v_f=\\frac{m_1v_1+m_2v_2}{m_1+m_2}\)", "Perfectly inelastic, 1D, isolated."),
            (r"\(K=\\frac{p^2}{2m},\\quad K_1:K_2=\\frac1{m_1}:\\frac1{m_2}\)", "Kinetic energy at fixed momentum; lighter body gets larger share."),
            (r"\(\\vec v_{1f}=\\vec v_{1i}-\\frac{2m_2}{m_1+m_2}(\\vec v_{1i}-\\vec v_{2i})\\cdot\\hat n\\,\\hat n\)", "Elastic 2D/1D vector form along the line of impact."),
        ],
        [
            "Equal-mass results (velocity exchange, equal energy split) are a special case, not the general rule.",
            "The ratio given in the question is usually not the quantity asked for.",
            "Momentum is a vector: keep signs in 1D and components in 2D.",
            "Kinetic energy is not conserved in an inelastic collision; missing energy becomes internal/thermal.",
        ],
        [
            "Is the system isolated in the direction of the collision?",
            "Are velocities signed or resolved into components?",
            "Did I use the actual masses rather than equal-mass intuition?",
            "Is the final kinetic energy physically possible (non-negative, not exceeding initial)?",
        ],
        "Write momentum conservation first; only add energy conservation if the collision is explicitly elastic.",
    ),
    (
        "kinematics-2d", "Kinematics in Two Dimensions", "HIGH", "standard",
        "Split the motion into independent x and y equations; time is the link between them.",
        [
            ("Projectile motion", "Use \\(a_x=0\\), \\(a_y=-g\\); solve vertical motion for time, then horizontal for range."),
            ("Launched from a height or landing lower", "Use the general \\(y(t)\\) equation; do not assume the range formula for equal heights."),
            ("Circular motion", "Use \\(a_c=v^2/r=\\omega^2r\\); speed constant only if tangential acceleration is zero."),
            ("Relative velocity / river crossing", "Add vectors: \\(\\vec v_{\\rm ground}=\\vec v_{\\rm air}+\\vec V_{\\rm wind}\\)."),
            ("Curved path with changing speed", "Combine tangential and radial acceleration: \\(a=\\sqrt{a_t^2+a_c^2}\\)."),
            ("Angle/curve shape question", "Write \\(y(x)\\) as \\(Ax-Bx^2\\) and match the parabola."),
        ],
        [
            (r"\(v_{0x}=v_0\\cos\\theta,\\quad v_{0y}=v_0\\sin\\theta\)", "Resolve the launch velocity; degrees vs radians."),
            (r"\(x=x_0+v_{0x}t,\\quad y=y_0+v_{0y}t-\\tfrac12gt^2\)", "Projectile components; \\(v_x\\) constant."),
            (r"\(R=\\frac{v_0^2\\sin 2\\theta}{g},\\quad H=y_0+\\frac{v_0^2\\sin^2\\theta}{2g}\)", "Range and maximum height; range formula assumes equal launch/landing heights."),
            (r"\(v_y^2=v_{0y}^2-2g(y-y_0)\)", "Vertical speed at a height; no time needed."),
            (r"\(a_c=\\frac{v^2}{r}=\\omega^2r=\\frac{4\\pi^2r}{T^2}\)", "Centripetal acceleration; points to the centre."),
            (r"\(\\vec v_{P/A}=\\vec v_{P/B}+\\vec v_{B/A}\)", "Relative velocity; add vectors, not magnitudes."),
        ],
        [
            "Do not mix horizontal and vertical components; they are independent except through time.",
            "Range formula \\(v_0^2\\sin2\\theta/g\\) only for equal launch and landing heights.",
            "Centripetal acceleration is not \\(\\omega^2r\\) plus a tangential term unless speed changes.",
            "A prefix/unit slip (km/h, cm, degrees) can beat the physics in the option ladder.",
        ],
        [
            "Did I write x and y equations separately with the chosen sign for \\(g\\)?",
            "Is the launch/landing height equal? If not, use general \\(y(t)\\).",
            "Are angles in the units the formula expects?",
            "Is the vector direction or only its magnitude asked for?",
        ],
        "Write the x-equation and the y-equation; solve the direction with no acceleration for time, then substitute into the other.",
    ),
    (
        "uncertainties", "Uncertainties and Experimental Method", "HIGH", "standard",
        "Write the function and check whether the inputs are independent; quadrature for independent, signed linear combination for shared inputs.",
        [
            ("Two independent measured inputs", "Add contributions in quadrature."),
            ("Two outputs share a measured input", "Treat errors as correlated; add signed contributions linearly."),
            ("Repeated measurements", "Distinguish scatter \\(\\sigma\\) from standard error of the mean \\(\\sigma/\\sqrt N\\)."),
            ("Compare a result with a reference", "Use \\(z=(x-\\mu)/\\delta x\\); |z| ≤ 2 consistent, 2–3 grey, >3 reject."),
            ("Random and systematic errors", "Combine their standard uncertainties in quadrature; correct a known bias separately."),
            ("Experimental scaling / natural scales", "Use dimensional analysis and dimensionless groups."),
            ("Quadratic equation in time", "Discard the root the physics does not allow."),
        ],
        [
            (r"\(\\bar x=\\frac1N\\sum x_i,\\quad \\sigma=\\sqrt{\\frac{\\sum(x_i-\\bar x)^2}{N-1}},\\quad \\delta\\bar x=\\frac{\\sigma}{\\sqrt N}\)", "Mean, sample standard deviation and standard error of the mean."),
            (r"\(\\delta z_{\\rm ind}=\\sqrt{\\sum_i\\left(\\frac{\\partial f}{\\partial x_i}\\delta x_i\\right)^2}\)", "Independent inputs: add in quadrature."),
            (r"\(\\delta z_{\\rm dep}=\\sum_i\\left|\\frac{\\partial f}{\\partial x_i}\\delta x_i\\right|\)", "Fully correlated inputs: add magnitudes linearly."),
            (r"\(\\frac{\\delta z}{z}=\\sqrt{(\\delta x/x)^2+(\\delta y/y)^2}\)", "Independent product/quotient; relative uncertainties in quadrature."),
            (r"\(\\delta x_{\\rm total}=\\sqrt{\\delta x_{\\rm rand}^2+\\delta x_{\\rm syst}^2}\)", "Combine random and systematic standard uncertainties."),
            (r"\(z=\\frac{x-\\mu}{\\delta x},\\quad z_{\\rm pair}=\\frac{x-y}{\\sqrt{\\delta x^2+\\delta y^2}}\)", "Compatibility with a reference or between two results."),
        ],
        [
            "Quadrature applies to independent inputs, not to outputs sharing the same measured length.",
            "Do not confuse the scatter \\(\\sigma\\) with the uncertainty of the mean \\(\\sigma/\\sqrt N\\).",
            "A negative root or a non-physical solution is not “another answer”.",
            "Use the tabulated or paper-stated \\(g\\); do not silently round to 10 m/s².",
        ],
        [
            "Are the input uncertainties independent or correlated?",
            "Did I use the partial derivative of the actual function, including signs?",
            "Is the quoted uncertainty one or two significant figures and consistent with the value?",
            "Does the result use the requested units/prefix and a sensible number of significant figures?",
        ],
        "Write \\(f\\) and each partial derivative; list each input with its uncertainty, mark shared inputs as correlated, then combine.",
    ),
    (
        "magnetic-fields-forces", "Magnetic Fields and Forces", "HIGH", "standard",
        "Magnetic force is perpendicular to velocity and does no work: get the direction from the right-hand rule and the charge sign, then use geometry.",
        [
            ("Moving charge in a magnetic field", "Use \\(F=|q|vB\\sin\\theta\\); speed stays constant, path curves."),
            ("Charged particle in a circular orbit", "Use \\(r=mv/(|q|B)\\), \\(T=2\\pi m/(|q|B)\\)."),
            ("Current-carrying wire in a field", "Use \\(F=ILB\\sin\\theta\\) or the vector cross product."),
            ("Current loop or coil", "Use \\(\\tau=NIAB\\sin\\theta\\), \\(U=-\\vec\\mu\\cdot\\vec B\\)."),
            ("Crossed electric and magnetic fields", "Zero net force when \\(v=E/B\\)."),
            ("Hall effect or charge density", "Balance electric and magnetic forces; use \\(V_H=IB/(n|q|t)\\)."),
            ("Two wires or a loop near a wire", "Find the field from the source, then the force on the current element."),
        ],
        [
            (r"\(\\vec F_B=q\\vec v\\times\\vec B,\\quad F=|q|vB\\sin\\theta\)", "Lorentz magnetic force; use the perpendicular velocity component."),
            (r"\(r=\\frac{mv_\\perp}{|q|B},\\quad T=\\frac{2\\pi m}{|q|B}\)", "Circular motion in a uniform field; radius and period."),
            (r"\(\\vec F=I\\vec L\\times\\vec B,\\quad F=ILB\\sin\\theta\)", "Force on a straight current-carrying segment."),
            (r"\(\\vec\\mu=NIA\\hat n,\\quad \\vec\\tau=\\vec\\mu\\times\\vec B,\\quad U=-\\vec\\mu\\cdot\\vec B\)", "Magnetic dipole torque and potential energy."),
            (r"\(v=\\frac EB\)", "Velocity selector: electric and magnetic forces cancel."),
            (r"\(V_H=\\frac{IB}{n|q|t}\)", "Hall voltage across a slab of thickness \\(t\\)."),
        ],
        [
            "A magnetic field does no work on a free charge: speed is constant, only direction changes.",
            "For a negative charge, reverse the force direction from the positive-charge right-hand rule.",
            "A tighter circular path means a stronger field or lower momentum, not a faster particle automatically.",
            "Use the component of \\(\\vec v\\) or \\(\\vec L\\) perpendicular to \\(\\vec B\\) in the magnitude formulas.",
        ],
        [
            "Did I use the right-hand rule and then the sign of the charge?",
            "Did I take the perpendicular component of velocity/current relative to \\(\\vec B\\)?",
            "Is the particle's speed constant? If not, check whether an electric field is also present.",
            "Are \\(\\mu_0\\), tesla, centimetres and millitesla converted consistently?",
        ],
        "Draw the velocity/current and field vectors, find the perpendicular plane, determine the force direction, then use the magnitude formula with geometry.",
    ),
    (
        "heat-pumps", "Heat Pumps and Refrigerators", "HIGH", "standard",
        "A reversed engine: write the energy balance \\(Q_h=Q_c+W\\) and identify whether the question asks for heating COP or cooling COP.",
        [
            ("Refrigerator extracts heat from cold space", "Use \\(K_R=Q_c/W\\), not \\(K_P\\)."),
            ("Heat pump delivers heat to warm space", "Use \\(K_P=Q_h/W=K_R+1\\)."),
            ("Ideal/Carnot comparison", "Use kelvin temperatures in \\(T_h/(T_h-T_c)\\) or \\(T_c/(T_h-T_c)\\)."),
            ("Real device below Carnot", "Use the given COP or efficiency; a real COP is below the Carnot bound."),
            ("Seasonal or time-averaged heating", "Use SCOP = total heat delivered / total electrical energy."),
            ("Which statement can be correct", "Test each statement independently; COP can exceed 1 because it moves heat, not creates energy."),
        ],
        [
            (r"\(Q_h=Q_c+W\)", "Energy balance of a refrigerator/heat pump cycle."),
            (r"\(K_R=\\frac{Q_c}{W},\\quad K_P=\\frac{Q_h}{W}=K_R+1\)", "Cooling COP and heating COP; do not swap them."),
            (r"\(K_{P,C}=\\frac{T_h}{T_h-T_c},\\quad K_{R,C}=\\frac{T_c}{T_h-T_c}\)", "Carnot limits; absolute temperatures only."),
            (r"\(\\Delta T_{\\rm lift}=T_h-T_c\)", "Temperature lift; smaller lift means higher COP."),
            (r"\(\\mathrm{SCOP}=\\frac{\\sum_i E_{{\\rm heat},i}}{\\sum_i E_{{\\rm el},i}}\)", "Seasonal performance; time-weighted."),
            (r"\(\\eta_{\\rm break\\,even}=\\frac{1}{(1-f)\\,\\mathrm{SCOP}}\)", "Gas-heated heat pump break-even; \\(f\\) is the gas-to-electric fraction."),
        ],
        [
            "Heating COP and cooling COP are not equal: \\(K_P=K_R+1\\).",
            "Carnot ratios require kelvin, not Celsius.",
            "A COP greater than 1 is normal: a heat pump moves heat rather than converting work directly into heat.",
            "A real COP must be below the Carnot COP between the same reservoirs.",
        ],
        [
            "Did I identify the useful heat: \\(Q_h\\) for heating or \\(Q_c\\) for cooling?",
            "Are \\(T_h\\) and \\(T_c\\) in kelvin?",
            "Is the device ideal (Carnot) or real (given COP)?",
            "Is the answer a COP (dimensionless) or a power/energy?",
        ],
        "Write \\(Q_h=Q_c+W\\), mark which heat is the product, and use \\(K_P\\) or \\(K_R\\) accordingly.",
    ),
    (
        "harmonic-motion", "Harmonic Motion and Oscillations", "HIGH", "standard",
        "If the restoring force is linear and opposite displacement, write \\(\\ddot x=-\\omega^2x\\); then get \\(\\omega,T,A,\\phi\\) from the initial conditions.",
        [
            ("Mass on an ideal spring", "Use \\(\\omega=\\sqrt{k/m}\\), \\(T=2\\pi\\sqrt{m/k}\\), independent of amplitude."),
            ("Small-angle pendulum or physical pendulum", "Use \\(T=2\\pi\\sqrt{L/g}\\) or \\(T=2\\pi\\sqrt{I/(mgd)}\\)."),
            ("Amplitude and phase from \\(x_0,v_0\\)", "Use \\(A=\\sqrt{x_0^2+(v_0/\\omega)^2}\\) and \\(\\tan\\phi=\\ldots\\)."),
            ("Energy at a position/speed", "Use \\(E=\\tfrac12kA^2\\) and \\(x^2+v^2/\\omega^2=A^2\\)."),
            ("Damping / damping ratio", "Compare \\(b^2\\) with \\(4mk\\); \\(\\omega_d=\\sqrt{\\omega_0^2-\\alpha^2}\\)."),
            ("Resonance", "Amplitude peaks near \\(\\omega_0\\); damping lowers the peak and broadens the curve."),
            ("Question asks for the change in angle", "Subtract initial and final values; do not report the new angle alone."),
        ],
        [
            (r"\(F_x=-kx,\\quad \\omega=\\sqrt{\\frac km},\\quad T=2\\pi\\sqrt{\\frac mk}\)", "Simple harmonic motion; ideal spring."),
            (r"\(x=A\\cos(\\omega t+\\phi),\\quad v=-A\\omega\\sin(\\omega t+\\phi),\\quad a=-\\omega^2x\)", "SHM kinematics; radians."),
            (r"\(E=\\tfrac12kx^2+\\tfrac12mv^2=\\tfrac12kA^2\)", "Mechanical energy; constant for undamped SHM."),
            (r"\(T=2\\pi\\sqrt{\\frac Lg},\\quad T=2\\pi\\sqrt{\\frac{I}{mgd}}\)", "Simple and physical pendulum; small-angle approximation."),
            (r"\(\\omega_d=\\sqrt{\\omega_0^2-\\left(\\frac{b}{2m}\\right)^2},\\quad Q=\\frac{m\\omega_0}{b}\)", "Underdamped oscillator and quality factor."),
            (r"\(\\omega_r=\\sqrt{\\omega_0^2-\\frac{b^2}{2m^2}}\)", "Resonant driving frequency for displacement resonance."),
        ],
        [
            "The trap option may be the new angle rather than the change, or the new amplitude rather than the change.",
            "For a small-angle pendulum the period is independent of amplitude only to leading order.",
            "\\(\\omega\\) and \\(f\\) differ by \\(2\\pi\\); \\(T\\) is a time, not a frequency.",
            "At the equilibrium position \\(x=0\\), the energy is all kinetic; at the turning point it is all potential.",
        ],
        [
            "Is the motion actually SHM (linear restoring force, small angle)?",
            "Did I use radians for \\(\\omega t\\) and consistent units?",
            "Did I compute the quantity asked for, not a related one?",
            "Is damping negligible, or should \\(\\omega_d\\) replace \\(\\omega_0\\)?",
        ],
        "Write the equation of motion, identify \\(\\omega\\), find \\(A\\) from energy or initial conditions, then evaluate the requested instant.",
    ),
    (
        "electric-charges-fields", "Electric Charges and Fields", "HIGH", "standard",
        "Decide first whether the charge creates the field (source) or feels it (test), then add fields as vectors.",
        [
            ("Point charge or small charged sphere", "Use \\(E=k|q|/r^2\\); direction from the sign of the source."),
            ("Force on a test charge", "Use \\(\\vec F=q\\vec E\\), including the sign of the test charge."),
            ("Several charges", "Superpose electric fields as vectors; zero field at the centre does not mean zero everywhere."),
            ("Line, ring, disk or sheet", "Use the standard geometry formula; sheet field is \\(\\sigma/(2\\epsilon_0)\\) per sheet."),
            ("Charge moving in a uniform field", "Use constant-acceleration equations with \\(a=qE/m\\)."),
            ("Potential energy of two charges", "Use \\(U=kq_1q_2/r\\); sign follows the product of the charges."),
            ("Charged pendulum or equilibrium", "Balance electric force against weight/tension."),
        ],
        [
            (r"\(F=k\\frac{|q_1q_2|}{r^2}=\\frac{|q_1q_2|}{4\\pi\\epsilon_0r^2}\)", "Coulomb magnitude; \\(r\\) from centre to centre."),
            (r"\(\\vec E=\\frac{\\vec F}{q},\\quad \\vec E=k\\frac{q}{r^2}\\hat r,\\quad \\vec E=\\sum_i\\vec E_i\)", "Field definition, point charge and superposition."),
            (r"\(E=\\frac{\\sigma}{2\\epsilon_0}\)", "One infinite sheet; between oppositely charged plates \\(E=\\sigma/\\epsilon_0\\)."),
            (r"\(\\vec a=\\frac{q\\vec E}{m}\)", "Charge in a uniform field; constant acceleration."),
            (r"\(U(r)=k\\frac{q_1q_2}{r},\\quad W_{\\rm felt}=-\\Delta U\)", "Electric potential energy; zero at infinity."),
            (r"\(q=ne\\quad(n\\in\\mathbb Z)\)", "Charge quantisation; total charge conserved."),
        ],
        [
            "Like charges repel: the force on a negative test charge is opposite to the field direction.",
            "A zero field at one point (e.g. the centre of a symmetric arrangement) does not make the field zero elsewhere.",
            "Do not confuse the source charge that creates \\(\\vec E\\) with the test charge that feels \\(\\vec F=q\\vec E\\).",
            "Use vectors for fields; never add magnitudes without checking directions.",
        ],
        [
            "Did I identify which charge is the source and which is the test charge?",
            "Are the signs of the charges included in force/potential-energy directions?",
            "Did I add fields as vectors and use distances from the correct point?",
            "Are nano/micro coulombs and centimetres converted to SI?",
        ],
        "Draw the charges, draw each field vector at the point of interest, add components, then multiply by the test charge for the force.",
    ),
    (
        "gravitation", "Gravitation", "MEDIUM", "light",
        "Use the inverse-square law and the negative gravitational potential energy with zero at infinity; measure r from the centre.",
        [
            ("Two masses / weight at altitude", "Use \\(F=Gm_1m_2/r^2\\) and \\(g=GM/r^2\\); \\(r\\) includes planet radius."),
            ("Satellite / circular orbit", "Use \\(v=\\sqrt{GM/r}\\), \\(T=2\\pi\\sqrt{r^3/GM}\\), \\(E=-GMm/(2r)\\)."),
            ("Escape speed", "Use \\(v_{\\rm esc}=\\sqrt{2GM/r}\\); total energy zero."),
            ("Gravitational potential energy", "Use \\(U=-GMm/r\\) with \\(U(\\infty)=0\\)."),
            ("Kepler's third law", "Use \\(T^2/a^3=4\\pi^2/(GM)\\); \\(a\\) is semi-major axis."),
            ("Inside a uniform sphere", "Use \\(g\\propto r\\) from the enclosed mass."),
        ],
        [
            (r"\(F=G\\frac{m_1m_2}{r^2},\\quad g=\\frac{GM}{r^2}\)", "Newton's law and gravitational field; \\(r\\) from the centre."),
            (r"\(U=-\\frac{GMm}{r},\\quad \\Delta U=GMm\\left(\\frac1{r_1}-\\frac1{r_2}\\right)\)", "Potential energy; zero at infinity."),
            (r"\(E=\\tfrac12mv^2-\\frac{GMm}{r}\)", "Mechanical energy in a gravitational field."),
            (r"\(v_{\\rm circ}=\\sqrt{\\frac{GM}{r}},\\quad v_{\\rm esc}=\\sqrt{\\frac{2GM}{r}}=\\sqrt2\\,v_{\\rm circ}\)", "Circular orbit speed and escape speed."),
            (r"\(T=2\\pi\\sqrt{\\frac{r^3}{GM}},\\quad \\frac{T^2}{a^3}=\\frac{4\\pi^2}{GM}\)", "Orbital period and Kepler's third law."),
            (r"\(E_{\\rm orbit}=-\\frac{GMm}{2r}\)", "Circulal orbit total energy; negative and half the potential energy."),
        ],
        [
            "Use the orbital radius from the planet's centre, not the altitude above the surface.",
            "Gravitational potential energy is negative (zero at infinity); a larger (less negative) \\(U\\) is higher energy.",
            "The circular-orbit formulas do not apply to an elliptical orbit; use vis-viva and Kepler.",
            "\\(v_{\\rm esc}=\\sqrt2\\,v_{\\rm circ}\\), not equal to it.",
        ],
        [
            "Did I add the planet radius to the altitude?",
            "Is the orbit circular or elliptical?",
            "Is the sign of \\(U\\) and \\(E\\) physically sensible?",
            "Are masses in kg, distances in m and \\(G\\) consistent?",
        ],
        "Draw the orbit, mark the centre and radius, then choose force balance (circular) or energy/angular momentum (elliptical).",
    ),
    (
        "work-and-energy", "Work, Energy and Power", "HIGH", "light",
        "Identify the force, the displacement and the angle between them; use the work–energy theorem for the net work.",
        [
            ("Constant force at an angle", "Use \\(W=Fs\\cos\\varphi\\); only the force component along displacement does work."),
            ("Variable force or force-displacement graph", "Use \\(W=\\int F\\,dx\\); area under the graph."),
            ("Speed changes after a known displacement", "Use \\(W_{\\rm net}=\\Delta K\\)."),
            ("Power, time or speed relationship", "Use \\(P=Fv\\cos\\varphi\\) or \\(P_{\\rm avg}=W/\\Delta t\\)."),
            ("Friction does negative work", "Use \\(W_f=-\\mu_kNs\\) with the normal force for that surface."),
            ("Scaling question", "Write each proportionality chain explicitly before applying the ratio."),
        ],
        [
            (r"\(W=Fs\\cos\\varphi=\\int_A^B\\vec F\\cdot d\\vec r\)", "Work; constant force or general path."),
            (r"\(K=\\tfrac12mv^2=\\frac{p^2}{2m}\)", "Kinetic energy; non-relativistic."),
            (r"\(W_{\\rm net}=\\sum W_i=\\Delta K\)", "Work–energy theorem."),
            (r"\(W_f=-\\mu_kNs,\\quad f_k=\\mu_kN\)", "Kinetic friction; \\(N\\) from perpendicular balance."),
            (r"\(P=\\frac{dW}{dt}=\\vec F\\cdot\\vec v=Fv\\cos\\varphi\)", "Instantaneous power; average \\(P=W/\\Delta t\\)."),
            (r"\(W_{\\rm grav}=-mg\\Delta y,\\quad W_{\\rm spring}=-\\tfrac12k(x_B^2-x_A^2)\)", "Work by gravity and an ideal spring."),
        ],
        [
            "A force perpendicular to velocity does no work, even though it changes direction.",
            "Friction work is negative; do not report its magnitude as positive work done by friction.",
            "Use displacement, not total distance, for the constant-force formula; for friction use path length.",
            "Do not assume power is constant unless the question says so.",
        ],
        [
            "Did I include the angle \\(\\cos\\varphi\\) and its sign?",
            "Is the force constant? If not, integrate or take an area.",
            "Did I use the net work for \\(\\Delta K\\), not the work of one force?",
            "Are units (N, m, J, W) and prefixes consistent?",
        ],
        "Draw the force and displacement arrows, compute each work term with its sign, then equate total work to \\(\\Delta K\\).",
    ),
    (
        "electromagnetic-induction", "Electromagnetic Induction", "HIGH", "light",
        "Find the flux and differentiate it before deciding the direction; resistance sets current, not emf.",
        [
            ("Changing magnetic field through a loop", "Use \\(\\varepsilon=-N\\,d\\Phi/dt\\), \\(\\Phi=BA\\cos\\theta\\)."),
            ("Loop area changes, \\(B\\) constant", "Differentiate \\(A(t)\\); watch squares like \\(A=a^2\\)."),
            ("Rod moving on rails", "Use \\(\\varepsilon=B\\ell v\\), \\(I=\\varepsilon/R\\), braking force \\(B^2\\ell^2v/R\\)."),
            ("Rotating coil / AC generator", "Use \\(\\varepsilon_0=NBA\\omega\\) and \\(\\varepsilon=\\varepsilon_0\\sin\\omega t\\)."),
            ("Direction of induced current", "Lenz: oppose the change in flux, not the field itself."),
            ("Point where \\(dB/dt=0\\)", "Induced emf is zero at that instant."),
            ("Power or terminal speed", "Balance magnetic braking with gravity or applied force."),
        ],
        [
            (r"\(\\Phi=BA\\cos\\theta=\\int\\vec B\\cdot d\\vec A\)", "Magnetic flux; \\(\\theta\\) between field and normal."),
            (r"\(\\varepsilon=-N\\frac{d\\Phi}{dt}\)", "Faraday's law; average \\(|\\varepsilon|=N|\\Delta\\Phi|/\\Delta t\\)."),
            (r"\(\\varepsilon=B\\ell v,\\quad I=\\frac{\\varepsilon}{R},\\quad F=\\frac{B^2\\ell^2v}{R}\)", "Motional emf; perpendicular \\(v,B,\\ell\\); ohmic circuit."),
            (r"\(\\varepsilon_0=NBA\\omega,\\quad \\omega=2\\pi f\)", "Peak emf of a rotating coil; \\(\\omega\\) in rad/s."),
            (r"\(\\varepsilon=-N\\frac{d(BA\\cos\\theta)}{dt}\)", "Differentiate whichever of \\(B,A,\\theta\\) varies."),
            (r"\(P=I^2R=I\\varepsilon,\\quad v_{\\rm term}=\\frac{mgR}{B^2\\ell^2}\)", "Power balance and terminal speed of a falling rod."),
        ],
        [
            "Loop resistance cannot change the induced emf; it only changes the current.",
            "Lenz's law opposes the change in flux, not the field itself.",
            "\\(A=a^2\\) hides a square: doubling the side quadruples the flux and the emf.",
            "Differentiate \\(B(t)\\) correctly: \\(\\varepsilon\\propto dB/dt\\), not \\(B\\).",
        ],
        [
            "Did I use the normal component \\(\\cos\\theta\\) in the flux?",
            "Did I differentiate the varying quantity (B, A or \\(\\theta\\)) with respect to time?",
            "Are \\(\\varepsilon\\) and \\(I=\\varepsilon/R\\) kept separate?",
            "Does the direction obey Lenz's law?",
        ],
        "Write \\(\\Phi(t)\\), differentiate it, then choose the circuit resistance separately; if a rod moves, check the magnetic force direction with Lenz.",
    ),
    (
        "energy-conservation", "Energy Conservation", "MEDIUM", "light",
        "Define the system and write one energy balance: initial mechanical energy + nonconservative work = final mechanical energy + losses.",
        [
            ("No friction or external work", "Use \\(K_1+U_1=K_2+U_2\\)."),
            ("Friction, drag or other loss", "Use \\(\\Delta K+\\Delta U=W_{\\rm nc}\\); thermal energy is \\(-W_f\\)."),
            ("Loop / track with normal force", "Use energy for speed, then Newton's second law for the normal/contact force."),
            ("Mass dropped onto a spring", "Use \\(mg(h+d)=\\tfrac12kd^2\\) with the spring-compression distance \\(d\\)."),
            ("Energy graph", "Read total mechanical energy; the gap to \\(K+U\\) is dissipated energy."),
            ("Question asks for thermal energy", "Report the difference, not the initial \\(mgh\\) or final \\(\\tfrac12mv^2\\)."),
        ],
        [
            (r"\(K=\\tfrac12mv^2,\\quad U_g=mgh,\\quad U_s=\\tfrac12kx^2\)", "Mechanical energy components."),
            (r"\(K_1+U_1=K_2+U_2\)", "Conserved mechanical energy; only conservative forces do work."),
            (r"\(\\Delta K+\\Delta U=W_{\\rm nc}\)", "General energy balance; \\(W_{\\rm nc}\\) includes friction and applied forces."),
            (r"\(W_f=-\\mu_kN\\,\\Delta s\)", "Kinetic friction; negative work equals heat generated."),
            (r"\(E_{\\rm mech}=K+U,\\quad \\Delta E_{\\rm mech}=W_{\\rm nc}\)", "Change in mechanical energy equals nonconservative work."),
            (r"\(E_{\\rm thermal}=mgh-\\tfrac12mv^2\)", "Energy missing from the mechanical balance; closed system start from rest."),
        ],
        [
            "Do not report \\(mgh\\) or \\(\\tfrac12mv^2\\) as the thermal energy; report the difference.",
            "\\(K\\) cannot become negative on a graph; the minimum kinetic energy is zero at a turning point.",
            "The normal force does no work on a smooth track, but it still determines whether contact is maintained.",
            "For a falling mass on a spring, the drop is \\(h+d\\), not \\(h\\).",
        ],
        [
            "Is the system closed, and which forces are nonconservative?",
            "Did I include spring energy and gravitational energy at both states?",
            "Does thermal energy have a positive sign in the balance?",
            "Is the reference height chosen consistently?",
        ],
        "Choose initial and final states, write every energy term on both sides, and put friction/thermal loss on the side where it is positive.",
    ),
    (
        "electric-potential-currents", "Electric Potential and Currents", "HIGH", "light",
        "Potential is scalar energy per charge; electric field points from high to low potential. Then use current/resistance for circuits.",
        [
            ("Potential from point charges", "Use \\(V=k\\sum Q_i/r_i\\) as a scalar sum with signs."),
            ("Field from potential or potential difference", "Use \\(E=-dV/dx\\) or \\(E=|\\Delta V|/d\\) for a uniform field."),
            ("Work or energy of a charge", "Use \\(\\Delta U=q\\Delta V\\); field work is \\(-q\\Delta V\\)."),
            ("Current in a wire", "Use \\(I=dQ/dt\\), \\(J=I/A\\), \\(I=n|q|Av_d\\)."),
            ("Resistance of a wire", "Use \\(R=\\rho L/A\\), with \\(A\\) from the diameter."),
            ("Power in a resistor", "Use \\(P=IV=I^2R=V^2/R\\)."),
            ("Temperature dependence of resistance", "Use \\(R(T)=R_0[1+\\alpha(T-T_0)]\\)."),
            ("Units on a bill or battery", "Convert kWh→J, Ah→C, eV→J."),
        ],
        [
            (r"\(V=\\frac Uq,\\quad \\Delta U=q\\Delta V,\\quad W_{\\rm field}=-q\\Delta V\)", "Potential, potential energy and work; sign of \\(q\\) matters."),
            (r"\(V=k\\sum_i\\frac{Q_i}{r_i},\\quad E=-\\frac{dV}{dx}\)", "Potential as a scalar sum; field points high to low \\(V\\)."),
            (r"\(I=\\frac{dQ}{dt},\\quad J=\\frac IA,\\quad I=n|q|Av_d\)", "Current, current density and drift speed."),
            (r"\(R=\\frac{\\rho L}{A}=\\frac{4\\rho L}{\\pi d^2},\\quad V_R=IR\)", "Resistance of a uniform wire; Ohm's law."),
            (r"\(P=IV_R=I^2R=\\frac{V_R^2}{R}\)", "Electrical power; energy \\(E=Pt=IVt\\)."),
            (r"\(R(T)=R_0[1+\\alpha(T-T_0)]\)", "Linear temperature coefficient; small temperature range."),
        ],
        [
            "Electric field points from high potential to low potential, opposite to the direction of increasing \\(V\\).",
            "For a negative charge, the sign of \\(q\\) reverses both \\(\\Delta U\\) and the force.",
            "Resistance of an ohmic wire depends on material and geometry, not on the applied voltage.",
            "Convert diameter to metres and use the cross-sectional area \\(\\pi d^2/4\\), not the diameter itself.",
        ],
        [
            "Did I keep the sign of the charge in \\(\\Delta U=q\\Delta V\\)?",
            "Is the field uniform? If not, use the derivative/integral rather than \\(E=V/d\\).",
            "Are kΩ, mA, cm and kWh converted consistently?",
            "Did I use the right power formula for the quantity given (I, V or R)?",
        ],
        "Write the potential as a scalar sum with signs; for a circuit, find I or V first, then use the power/resistance relation that contains the asked quantity.",
    ),
    (
        "sources-magnetic-field", "Sources of Magnetic Fields", "HIGH", "light",
        "Find the field of each source at the point, add the vectors, and use right-hand-rule directions before magnitudes.",
        [
            ("Long straight wire", "Use \\(B=\\mu_0I/(2\\pi r)\\); direction from the right-hand grip rule."),
            ("Circular loop at centre/on axis", "Use \\(B=\\mu_0I/(2R)\\) at the centre; full axis formula off centre."),
            ("Solenoid or toroid", "Use \\(B=\\mu_0nI\\), with \\(n=N/L\\) turns per metre."),
            ("Two parallel wires", "Find each field and add/subtract vectors; force per length \\(\\mu_0I_1I_2/(2\\pi r)\\)."),
            ("Finite segment / Biot–Savart", "Use the segment formula or integrate; directions from \\(d\\vec l\\times\\hat r\\)."),
            ("Hall probe / carrier density", "Use \\(V_H=IB/(n|q|t)\\) and the sign of the carriers."),
            ("Magnetic dipole in a field", "Use \\(\\vec\\mu=I\\pi R^2\\hat n\\) and \\(U=-\\vec\\mu\\cdot\\vec B\\)."),
        ],
        [
            (r"\(dB=\\frac{\\mu_0}{4\\pi}\\frac{I\\,d\\vec l\\times\\hat r}{r^2}\)", "Biot–Savart law; direction is the cross product."),
            (r"\(B=\\frac{\\mu_0I}{2\\pi r}\)", "Infinite straight wire; \\(r\\) is perpendicular distance."),
            (r"\(B_{\\rm centre}=\\frac{\\mu_0I}{2R},\\quad B_{\\rm axis}(y)=\\frac{\\mu_0IR^2}{2(R^2+y^2)^{3/2}}\)", "Circular loop at centre and on axis; \\(n\\) coplanar turns multiplies by \\(n\\)."),
            (r"\(B=\\mu_0nI=\\mu_0\\frac NL I,\\quad B_{\\rm toroid}=\\frac{\\mu_0NI}{2\\pi r}\)", "Long solenoid and toroid; \\(n\\) is turns per metre."),
            (r"\(\\frac F\\ell=\\frac{\\mu_0I_1I_2}{2\\pi r}\)", "Force per length between parallel wires; same currents attract."),
            (r"\(V_H=\\frac{IB}{n|q|t}\)", "Hall voltage; \\(t\\) is thickness along \\(B\\)."),
        ],
        [
            "Use \\(n=N/L\\) (turns per metre), not the total number of turns \\(N\\).",
            "Fields are vectors: opposite contributions subtract, they do not add magnitudes.",
            "For two opposite wires, the fields between them point the same way; outside they partially cancel.",
            "The field of a long solenoid is approximately uniform inside and near zero outside.",
        ],
        [
            "Did I measure \\(r\\) perpendicular to the wire/axis and from the correct centre?",
            "Did I get each field direction from the right-hand rule before adding?",
            "Is \\(n\\) turns per metre, and are currents in amperes?",
            "Does the geometry match the formula (infinite wire, centre vs axis, long solenoid)?",
        ],
        "Sketch each source, draw its field vector at the point, add components, then substitute magnitudes.",
    ),
    (
        "potential-energy", "Potential Energy and Conservative Forces", "HIGH", "light",
        "A conservative force has a potential: \\(F=-dU/dx\\); use energy conservation for motion and equilibrium from the slope of \\(U\\).",
        [
            ("Conservative vs nonconservative force", "Check path independence or \\(\\partial F_y/\\partial x=\\partial F_x/\\partial y\\)."),
            ("Force from a potential", "Use \\(F_x=-dU/dx\\) and \\(F_y=-\\partial U/\\partial y\\) in 2D."),
            ("Equilibrium or stability", "Set \\(dU/dx=0\\); stable if \\(U''>0\\), unstable if \\(U''\\lt 0\\)."),
            ("Turning point or speed at position", "Use \\(K=E-U\\); turning point at \\(K=0\\)."),
            ("Spring or gravity", "Use \\(U_s=\\tfrac12kx^2\\), \\(U_g=mgh\\) with a chosen reference."),
            ("Friction present", "Use \\(E_2=E_1+W_{\\rm other}\\), not conserved energy."),
            ("Loop/string question", "Use energy for speed, then force balance for tension/normal."),
        ],
        [
            (r"\(\\Delta U=-W_{\\rm cons}=-\\int_{x_1}^{x_2}F(x)\\,dx\)", "Potential energy from a conservative force; reference arbitrary."),
            (r"\(U_g=mgh,\\quad U_s=\\tfrac12kx^2\)", "Uniform gravity and ideal spring; \\(x\\) from unstretched length."),
            (r"\(E=K+U,\\quad K_2+U_2=K_1+U_1\)", "Mechanical energy conserved when only conservative forces do work."),
            (r"\(K_2+U_2=K_1+U_1+W_{\\rm other}\)", "General energy balance with nonconservative work."),
            (r"\(F_x=-\\frac{dU}{dx},\\quad F_y=-\\frac{\\partial U}{\\partial y}\)", "Force from potential; equilibrium at zero slope."),
            (r"\(K(x)=E-U(x),\\quad v=\\sqrt{\\frac{2(E-U)}{m}}\)", "Allowed motion, turning points and speed."),
        ],
        [
            "The reference point of \\(U\\) is arbitrary; only differences matter.",
            "The force points downhill in \\(U\\): \\(F=-dU/dx\\), not \\(+dU/dx\\).",
            "Mechanical energy is not conserved when friction or an external force does work.",
            "For a loop, energy gives speed but cannot give the normal/tension force by itself.",
        ],
        [
            "Is the force conservative? If not, use the work–energy balance with \\(W_{\\rm other}\\).",
            "Did I choose a reference for \\(U\\) and use the same one at both states?",
            "Is the turning point where \\(K=0\\) and \\(E=U\\)?",
            "Did I include spring potential energy if a spring is compressed?",
        ],
        "Sketch \\(U(x)\\), mark total \\(E\\), and read allowed regions, turning points and speed from the gap \\(E-U\\).",
    ),
    (
        "equations-of-motion", "Equations of Motion and Numerical Simulation", "HIGH", "syllabus",
        "No past-paper evidence: update velocity before position (Euler–Cromer), check the time step and watch energy drift.",
        [
            ("Numerical solution / Euler method", "Use \\(v_{i+1}=v_i+a(x_i)\\Delta t\\), then \\(x_{i+1}=x_i+v_{i+1}\\Delta t\\) (Euler–Cromer)."),
            ("Energy drift in an orbit/oscillator", "Explicit Euler gains energy systematically; use a symplectic method."),
            ("Damped motion", "Use \\(m\\ddot x+b\\dot x+kx=F(t)\\); linear drag \\(F_d=-bv\\)."),
            ("Resonance / forced oscillation", "Use amplitude denominator with \\((\\omega_0^2-\\omega^2)^2+(b\\omega/m)^2\\)."),
            ("Time step / stability", "Smaller \\(\\Delta t\\) reduces truncation error; check against a conserved quantity or analytic limit."),
            ("Sign convention in code", "Choose positive direction and keep it consistent in \\(a\\), \\(v\\), \\(x\\)."),
        ],
        [
            (r"\(m\\frac{d\\vec v}{dt}=\\vec F(\\vec r,\\vec v,t),\\quad \\frac{d\\vec r}{dt}=\\vec v\)", "Equations of motion in state-space form."),
            (r"\(v_{i+1}=v_i+a_i\\Delta t,\\quad x_{i+1}=x_i+v_{i+1}\\Delta t\)", "Euler–Cromer (symplectic); update velocity first."),
            (r"\(\\omega_0=\\sqrt{\\frac km},\\quad T=2\\pi\\sqrt{\\frac mk}\)", "Simple harmonic oscillator; analytic check."),
            (r"\(m\\ddot x+b\\dot x+kx=0,\\quad \\gamma=\\frac{b}{2m},\\quad \\omega_d=\\sqrt{\\omega_0^2-\\gamma^2}\)", "Damped oscillator; underdamped/overdamped from \\(b^2\\lessgtr4mk\\)."),
            (r"\(v_\\infty=\\frac{mg}{b},\\quad \\tau=\\frac mb\)", "Linear drag: terminal speed and exponential timescale."),
            (r"\(E=\\tfrac12mv^2+\\tfrac12kx^2\)", "Energy check; explicit Euler increases it, Euler–Cromer nearly conserves it."),
        ],
        [
            "Explicit Euler can only add energy to an undamped oscillator; that is a numerical artefact, not physics.",
            "A constant-\\(a\\) kinematic equation is not valid when the force depends on position or velocity.",
            "A large time step can make a stable physical system numerically unstable.",
            "Check signs of drag and restoring force: both oppose the relevant motion.",
        ],
        [
            "Is the time step small compared with the fastest timescale \\(\\tau\\) or \\(T\\)?",
            "Does the numerical energy stay bounded over many periods?",
            "Did I update velocity before position (Euler–Cromer) when using that method?",
            "Are force, mass and time in SI units?",
        ],
        "Write the state as \\((x,v)\\), list the force law, update velocity first, then position; compare a short run with the analytic limit or energy.",
    ),
    (
        "sustainability-flywheels", "Sustainability and Flywheel Energy Storage", "MEDIUM", "syllabus",
        "No past-paper evidence: use the stress limit of a thin rotating hoop, and distinguish energy per volume from energy per mass.",
        [
            ("Stored rotational energy", "Use \\(E=\\tfrac12I\\omega^2\\); choose hoop or disc \\(I\\)."),
            ("Maximum speed from material strength", "Use \\(\\omega_{\\max}=\\sqrt{\\sigma_{\\max}/(\\rho R^2)}\\)."),
            ("Energy density of a flywheel", "Use \\(E/V=\\sigma_{\\max}/2\\) and \\(E/m=\\sigma_{\\max}/(2\\rho)\\) for an ideal thin hoop."),
            ("Safety factor", "Use \\(\\sigma_{\\rm allow}=\\sigma_{\\rm tabulated}/n_{\\rm safety}\\)."),
            ("Mass or geometry scaling", "For a thin hoop at fixed stress limit, specific energy is independent of radius."),
            ("Compare with kinetic energy / Wh", "Convert Wh to J: \\(1\\,\\mathrm{Wh}=3.6\\,\\mathrm{kJ}\\)."),
        ],
        [
            (r"\(E=\\tfrac12I\\omega^2,\\quad v=R\\omega\)", "Rotational kinetic energy; rim speed."),
            (r"\(I_{\\rm hoop}=mR^2,\\quad I_{\\rm disc}=\\tfrac12mR^2\)", "Moment of inertia for a thin hoop and uniform disc."),
            (r"\(\\sigma=\\rho R^2\\omega^2=\\rho v^2\)", "Hoop stress from rotation; stress scales with rim speed squared."),
            (r"\(\\omega_{\\max}=\\sqrt{\\frac{\\sigma_{\\max}}{\\rho R^2}},\\quad v_{\\max}=\\sqrt{\\frac{\\sigma_{\\max}}{\\rho}}\)", "Stress-limited maximum angular and rim speed."),
            (r"\(\\frac EV=\\frac{\\sigma_{\\max}}2,\\quad \\frac Em=\\frac{\\sigma_{\\max}}{2\\rho}\)", "Ideal thin-hoop energy density; mass-specific energy."),
            (r"\(\\sigma_{\\rm allow}=\\frac{\\sigma_{\\rm tabulated}}{n_{\\rm safety}},\\quad 1\\,\\mathrm{Wh}=3.6\\,\\mathrm{kJ}\)", "Engineering safety factor and unit conversion."),
        ],
        [
            "Hoop and disc have different \\(I\\): \\(mR^2\\) versus \\(\\tfrac12mR^2\\).",
            "Maximum stress scales with rim speed squared, not with radius alone.",
            "Specific energy of an ideal thin hoop depends on material strength/density, not on its size.",
            "A safety factor divides the allowable stress; do not multiply by it.",
        ],
        [
            "Is the shape a hoop, disc, annulus or composite?",
            "Did I use the stress-limited speed, not an arbitrary operating speed?",
            "Is the question asking per volume, per mass or total energy?",
            "Are Wh, kJ and rpm converted correctly?",
        ],
        "Start from \\(E=\\tfrac12I\\omega^2\\); relate \\(\\omega\\) to rim speed and stress; then divide by volume or mass if asked.",
    ),
    (
        "generators-motors", "Generators and Electric Motors", "HIGH", "syllabus",
        "No past-paper evidence: decide whether the device converts mechanical→electrical (generator) or electrical→mechanical (motor), then apply Faraday or torque/back-emf.",
        [
            ("Rotating coil / generator", "Use \\(\\varepsilon_0=NBA\\omega\\), \\(\\omega=2\\pi f\\), \\(\\varepsilon=\\varepsilon_0\\sin\\omega t\\)."),
            ("Motional emf / rail", "Use \\(\\varepsilon=B\\ell v\\), \\(I=\\varepsilon/R\\), braking force \\(B^2\\ell^2v/R\\)."),
            ("Motor torque", "Use \\(\\tau=NIAB\\sin\\theta\\) and \\(\\tau_{\\rm max}=NIAB\\)."),
            ("Motor current / back emf", "Use \\(I=(V-\\varepsilon_{\\rm mod})/R\\); at stall \\(I=V/R\\)."),
            ("Efficiency / power loss", "Use \\(P_{\\rm mech}=\\varepsilon I\\), \\(P_{\\rm loss}=I^2R\\), \\(\\eta=\\varepsilon/V\\)."),
            ("AC frequency and angular speed", "Use \\(\\omega=2\\pi f\\); convert rpm to rad/s with \\(2\\pi/60\\)."),
        ],
        [
            (r"\(\\Phi=BA\\cos\\theta,\\quad \\varepsilon=-N\\frac{d\\Phi}{dt}\)", "Flux and Faraday's law; generator emf."),
            (r"\(\\varepsilon_0=NBA\\omega,\\quad \\omega=2\\pi f,\\quad \\varepsilon=\\varepsilon_0\\sin\\omega t\)", "Rotating-coil generator; peak and instantaneous emf."),
            (r"\(\\varepsilon=B\\ell v,\\quad I=\\frac{\\varepsilon}{R}\)", "Motional emf and current in a simple circuit."),
            (r"\(\\vec\\mu=NIA\\hat n,\\quad \\tau=NIAB\\sin\\theta\)", "Magnetic dipole moment and torque on a coil."),
            (r"\(I=\\frac{V-\\varepsilon_{\\rm mod}}{R},\\quad I_{\\rm stall}=\\frac VR\)", "Motor current with back emf; stall current."),
            (r"\(P_{\\rm mech}=\\varepsilon_{\\rm mod}I,\\quad P_{\\rm loss}=I^2R,\\quad \\eta=\\frac{\\varepsilon_{\\rm mod}}V\)", "Motor power balance and efficiency."),
        ],
        [
            "Generator: mechanical input produces emf; motor: electrical input produces torque. They are not the same energy direction.",
            "Torque is maximal when the coil plane is parallel to the field; it is zero when the normal is parallel to the field.",
            "Stall current \\(V/R\\) is much larger than operating current because back emf is zero at rest.",
            "\\(\\omega\\) in the emf formula is rad/s, not revolutions per minute.",
        ],
        [
            "Is the device acting as a generator or a motor?",
            "Did I use \\(\\omega\\) in rad/s and the correct angle \\(\\sin\\theta\\)/\\(\\cos\\theta\\)?",
            "Is the back emf included in the motor current?",
            "Are mechanical and electrical power balanced with losses?",
        ],
        "Write the energy conversion first; for a generator differentiate flux, for a motor write \\(V=\\varepsilon_{\\rm mod}+IR\\) and torque.",
    ),
]

# Map a few topics to the two visual cheat sheets where one exists.
VISUAL = {
    "thermodynamics": "../cheatsheets/thermodynamics_cheat_sheet.html",
    "heat-pumps": "../cheatsheets/thermodynamics_cheat_sheet.html",
    "electric-charges-fields": "../cheatsheets/electricity_relationships_cheatsheet.html",
    "electric-potential-currents": "../cheatsheets/electricity_relationships_cheatsheet.html",
    "magnetic-fields-forces": "../cheatsheets/electricity_relationships_cheatsheet.html",
    "sources-magnetic-field": "../cheatsheets/electricity_relationships_cheatsheet.html",
}

# Ordered list of slugs as in the exam frequency table.
ORDER = [
    "thermodynamics", "forces", "kinematics-1d", "rotation", "collisions",
    "kinematics-2d", "uncertainties", "magnetic-fields-forces", "heat-pumps",
    "harmonic-motion", "electric-charges-fields", "gravitation", "work-and-energy",
    "electromagnetic-induction", "energy-conservation", "electric-potential-currents",
    "sources-magnetic-field", "potential-energy", "equations-of-motion",
    "sustainability-flywheels", "generators-motors",
]


def stats(slug):
    per = FREQ[slug]
    return sum(per), sum(1 for x in per if x > 0)


def evidence_text(slug):
    total, src = stats(slug)
    if total == 0:
        return "0 exam questions in 9 sources — syllabus only"
    return f"{total} question{'s' if total != 1 else ''} · {src} of 9 sources"


def formula_item(eq, use):
    # Raw-string formula sources in CARDS carry doubled backslashes; normalize
    # to the single-backslash LaTeX that KaTeX expects.
    eq = eq.replace("\\\\", "\\")
    use = use.replace("\\\\", "\\")
    return f'<li><span class="eq">{eq}</span><span class="use">{use}</span></li>'


def render_card(idx, item):
    slug, title, priority, band, archetype, triggers, formulas, traps, checks, stuck = item
    total, src = stats(slug)
    search_text = " ".join([
        title, slug, archetype, BAND_LABEL[band],
        " ".join(a + " " + b for a, b in triggers),
        " ".join(a + " " + b for a, b in formulas),
        " ".join(traps), " ".join(checks), stuck,
    ]).replace("\\\\", "\\")
    search_attr = html.escape(" ".join(search_text.split()).lower(), quote=True)
    trig_html = "\n".join(
        f"<dt>{a}</dt><dd>{b}</dd>" for a, b in triggers
    )
    formula_html = "\n".join(formula_item(a, b) for a, b in formulas)
    trap_html = "\n".join(f"<li>{x}</li>" for x in traps)
    check_html = "\n".join(f"<li>{x}</li>" for x in checks)
    visual = VISUAL.get(slug)
    visual_link = (
        f'<a class="btn btn-sm" href="{visual}">Visual sheet</a>' if visual else ""
    )
    links = [
        ("Topic", f"../topics/{slug}/index.html"),
        ("Quick recap", f"../quick-recaps/{slug}.html"),
        ("Formula sheet", f"../cheatsheets/{slug}.html"),
        ("Practice", f"../topics/{slug}/index.html#exercises"),
        ("Calculators", f"../topics/{slug}/index.html#calculators"),
    ]
    link_html = "\n".join(
        f'<a class="btn btn-sm" href="{href}">{label}</a>' for label, href in links
    )
    if visual_link:
        link_html += "\n" + visual_link
    return f'''
    <article class="ecard" id="card-{slug}" data-slug="{slug}" data-band="{band}" data-priority="{priority}" data-search="{search_attr}">
      <header class="ecard-head">
        <div class="ecard-title">
          <div class="ecard-kicker">Card {idx:02d} · <span class="badge badge-{ "high" if band == "revise-first" else "medium" if band == "syllabus" else "info" if band == "standard" else "low" }">{BAND_LABEL[band]}</span> · {evidence_text(slug)}</div>
          <h3>{title}</h3>
          <p class="ecard-archetype">{archetype}</p>
        </div>
        <div class="ecard-links">
          {link_html}
        </div>
      </header>
      <div class="ecard-grid">
        <section class="ecard-sec ecard-triggers">
          <h4>Triggers — read the question, choose the tool</h4>
          <dl class="trig">
            {trig_html}
          </dl>
        </section>
        <section class="ecard-sec ecard-formulas">
          <h4>Core formulas — validity and units</h4>
          <ul class="eqlist">
            {formula_html}
          </ul>
        </section>
        <section class="ecard-sec ecard-traps">
          <h4>Top traps</h4>
          <ul class="plain-list">
            {trap_html}
          </ul>
        </section>
        <section class="ecard-sec ecard-check">
          <h4>60-second check</h4>
          <ul class="check-list">
            {check_html}
          </ul>
          <p class="stuck"><strong>If stuck:</strong> {stuck}</p>
        </section>
      </div>
    </article>'''


def build_sidebar():
    links = "\n".join(
        f'<li><a href="#card-{slug}">{idx:02d} · {title}</a></li>'
        for idx, item in enumerate(CARDS, 1)
        for slug, title in [(item[0], item[1])]
    )
    return f'''    <h5>Exam Day Kit</h5>
    <ul>
      <li><a href="#marking">Marking rules</a></li>
      <li><a href="#timing">Timing planner</a></li>
      <li><a href="#shared-stems">Shared stems</a></li>
      <li><a href="#multi-answer">Multi-answer</a></li>
      <li><a href="#answer-format">Answer format</a></li>
      <li><a href="#final-check">Final 60 seconds</a></li>
      <li><a href="#uncertainty">Uncertainty card</a></li>
      <li><a href="#constants">Constants &amp; notation</a></li>
      <li><a href="#stuck">If you get stuck</a></li>
    </ul>
    <h5>Topic cards</h5>
    <ul class="sb-card-list">
{links}
    </ul>'''


def build_cards():
    by_slug = {item[0]: item for item in CARDS}
    out = []
    for idx, slug in enumerate(ORDER, 1):
        out.append(render_card(idx, by_slug[slug]))
    return "\n".join(out)


def build_page():
    cards_html = build_cards()
    sidebar = build_sidebar()
    page = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exam Mode — Exam Day Kit and Topic Exam Cards — DTU 10060 Physics</title>
<meta name="description" content="In-exam companion for DTU 10060 Physics: marking rules, timing planner, shared-stem workflow, final 60-second checklist, uncertainty and constants cards, plus one compact exam card for each of the 21 topics.">
<link rel="stylesheet" href="../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../assets/css/physics.css">
<link rel="stylesheet" href="../assets/css/exam-mode.css">
</head>
<body class="exam-mode">

<div class="topbar">
  <button class="menu-btn" type="button" aria-label="Open navigation">☰</button>
  <span class="tb-title">Exam mode — Exam Day Kit</span>
  <span class="spacer"></span>
  <button class="btn btn-sm theme-toggle" type="button">Theme</button>
</div>

<div class="scrim"></div>

<div class="layout">
  <nav class="sidebar" aria-label="Exam mode navigation">
    <a class="sidebar-brand" href="../index.html">
      <span class="sb-title">DTU 10060 Physics</span>
      <span class="sb-sub">Exam mode</span>
    </a>
%%SIDEBAR%%
    <h5>Related</h5>
    <ul>
      <li><a href="../exams/index.html">Exam cockpit &amp; past papers</a></li>
      <li><a href="../exercises/index.html">Exercise index</a></li>
      <li><a href="../hard-questions/index.html">Hard questions</a></li>
      <li><a href="../cheatsheets/thermodynamics_cheat_sheet.html">Process visual sheet</a></li>
      <li><a href="../cheatsheets/electricity_relationships_cheatsheet.html">Electricity visual sheet</a></li>
      <li><a href="../index.html">Home</a></li>
    </ul>
    <div class="sidebar-foot">
      <p>One card per topic. Print this page and keep the kit beside the paper.</p>
    </div>
  </nav>

  <main class="content">
    <div class="wrap">

      <div class="page-head exam-hero">
        <div class="breadcrumb"><a href="../index.html">Home</a> / Exam mode</div>
        <div class="eyebrow">IN-EXAM COMPANION</div>
        <h1>Exam mode</h1>
        <p class="lede">The exam-day kit plus one compact card per topic: triggers, formulas with validity, traps, checks and a fallback when you are stuck. Terse on purpose—use the linked topic page, quick recap or formula sheet when you have time to learn.</p>
        <div class="pill-row">
          <a class="btn btn-primary" href="#marking">Start with the rules</a>
          <a class="btn" href="#cards">Jump to topic cards</a>
          <button class="btn" type="button" id="ec-print-kit">Print Day Kit</button>
          <button class="btn" type="button" id="ec-print">Print all cards</button>
          <a class="btn" href="../exams/index.html">Exam cockpit</a>
        </div>
      </div>

      <div class="callout exam">
        <p class="co-title">The one decision that changes everything</p>
        <p><strong>Read the front page of the paper before answering anything.</strong> The marking regime changed. Papers up to Summer 2024 penalise wrong answers and offer a neutral “Do not know”; papers from Summer 2025 onward do not penalise wrong answers, remove “Do not know” and can award partial credit for a correct subset of a multi-answer item. Do not import one paper's guessing rule into another.</p>
      </div>

      <!-- ========================================================= MARKING -->
      <section id="marking">
        <h2>Marking rules — how to answer when unsure</h2>
        <div class="table-wrap">
          <table>
            <caption>Format as stated in the papers; the next sitting's rules are on its own front page.</caption>
            <thead><tr><th>Regime</th><th>Wrong answer</th><th>Blank / “Do not know”</th><th>Multi-answer</th><th>In-exam strategy</th></tr></thead>
            <tbody>
              <tr>
                <td><strong>May 2017 – Summer 2024</strong></td>
                <td>Negative marking</td>
                <td>Neutral “Do not know”</td>
                <td>Some multi-correct; read the key note</td>
                <td>Do not guess blindly. Answer only when you can justify the choice; use “Do not know” when you cannot eliminate enough options.</td>
              </tr>
              <tr>
                <td><strong>Summer 2025 – December 2025</strong></td>
                <td>No negative marking</td>
                <td>No “Do not know” option</td>
                <td>Partial credit for a correct subset</td>
                <td>Attempt every item. Select only options you can justify; do not pad a multi-answer with a guess you cannot defend.</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="kit-grid">
          <div class="kit-card">
            <h3>If the paper has negative marking</h3>
            <ul>
              <li>Use “Do not know” as a real option, not a failure.</li>
              <li>Eliminate options first; answer if one choice is clearly defensible.</li>
              <li>Do not guess on a multi-answer item unless you can defend the combination.</li>
              <li>Write the penalty rule at the top of your rough sheet so you do not forget it mid-paper.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>If the paper has no penalty and partial credit</h3>
            <ul>
              <li>Never leave an item blank; there is no “Do not know” escape.</li>
              <li>For multi-answer, judge each option independently; include every option you can justify, exclude every option you cannot.</li>
              <li>Read “which <em>can</em> be correct” separately from “which <em>must</em> be correct”.</li>
              <li>Use the shared stem once, then answer each sub-question on its own ask.</li>
            </ul>
          </div>
        </div>
        <p class="small muted">Sources: <a href="../exams/index.html#format">exam format table</a> and <a href="../exams/index.html#papers">past-paper list</a>. Summer 2024 is a transition paper: read its own key note rather than assuming the older rule.</p>
      </section>

      <!-- ========================================================= TIMING -->
      <section id="timing">
        <h2>Timing planner — protect the easy marks</h2>
        <p>The December sitting is four hours and has recently had 24–26 items; the summer sittings were two hours with about 14–15 items. That is roughly <strong>8–10 minutes per item</strong>. Your job is not to spend ten minutes on every item—it is to finish the paper with time to check.</p>
        <div class="table-wrap">
          <table>
            <caption>Nominal time per item from the paper front matter. Check the actual time on the day.</caption>
            <thead><tr><th>Sitting</th><th class="num">Items</th><th class="num">Time</th><th class="num">Minutes/item</th></tr></thead>
            <tbody>
              <tr><td>December 2024</td><td class="num">26</td><td class="num">240 min</td><td class="num">9.2</td></tr>
              <tr><td>December 2025</td><td class="num">24</td><td class="num">240 min</td><td class="num">10.0</td></tr>
              <tr><td>Summer 2024</td><td class="num">14</td><td class="num">120 min</td><td class="num">8.6</td></tr>
              <tr><td>Summer 2025</td><td class="num">15</td><td class="num">120 min</td><td class="num">8.0</td></tr>
            </tbody>
          </table>
        </div>
        <div class="kit-card timing-tool" aria-label="Time per question calculator and exam timer">
          <h3>Your sitting</h3>
          <div class="inline-fields">
            <label>Questions <input type="number" id="tm-q" min="1" value="26" inputmode="numeric"></label>
            <label>Minutes <input type="number" id="tm-m" min="1" value="240" inputmode="numeric"></label>
            <output id="tm-out">9.2 min/item</output>
          </div>
          <div class="exam-clock" aria-label="Exam countdown timer">
            <span class="clock-readout" id="tm-clock" role="timer" aria-live="off">4:00:00</span>
            <div class="clock-actions">
              <button class="btn btn-sm btn-primary" type="button" id="tm-start">Start timer</button>
              <button class="btn btn-sm" type="button" id="tm-pause" hidden>Pause</button>
              <button class="btn btn-sm" type="button" id="tm-reset" hidden>Reset</button>
            </div>
            <p class="small muted clock-hint" id="tm-clock-hint">Start uses the minutes field above. The timer keeps running if you reload this page.</p>
          </div>
          <p class="small muted">Use 35–40% of the time on pass 1, 35–40% on pass 2, and keep the last 10 minutes for transfer and checks. Any remaining time is buffer.</p>
        </div>
        <div class="kit-grid">
          <div class="kit-card">
            <h3>Pass 1 — harvest</h3>
            <ul>
              <li>Answer the items you recognise immediately.</li>
              <li>Flag long calculations, multi-answer items and shared stems rather than sinking time into them.</li>
              <li>Write the question number and a one-word cue for each flag.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Pass 2 — earn</h3>
            <ul>
              <li>Return to flagged items in order of confidence.</li>
              <li>Decode each shared stem once, then answer its sub-items.</li>
              <li>Use the topic card triggers when you recognise the pattern but not the formula.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Last 10 minutes — check</h3>
            <ul>
              <li>Transfer every answer; a correct answer not transferred scores zero.</li>
              <li>Check units, signs, prefixes and the quantity actually asked for.</li>
              <li>For multi-answer, re-read “all that apply” and remove unsupported options.</li>
              <li>Do not change an answer unless you find a concrete reason.</li>
            </ul>
          </div>
        </div>
      </section>

      <!-- ========================================================= SHARED STEMS -->
      <section id="shared-stems">
        <h2>Shared-stem workflow — the cheapest marks in the paper</h2>
        <p>A shared stem is a scenario followed by three or four separate items. Decode the stem once and you have already done most of the work for the group. The largest stems in the corpus are August 2017 Q12–Q15, May 2019 Q1–Q4 and Q16–Q19, May 2020 Q7–Q10 and Q15–Q18, December 2025 Q16–Q18, Q21–Q22 and Q23–Q24, and the training set's Q15–Q17.</p>
        <ol class="kit-steps">
          <li><strong>Decode once.</strong> Write the givens, the geometry, the sign convention and the unknowns on your rough sheet.</li>
          <li><strong>Draw once.</strong> One diagram with labels serves the whole group.</li>
          <li><strong>Separate the asks.</strong> Each sub-item has its own requested quantity and its own answer; do not reuse the previous answer unless the physics genuinely does.</li>
          <li><strong>Check continuity.</strong> Shared quantities (mass, field, initial state) stay fixed across sub-items unless the stem says otherwise.</li>
          <li><strong>Do not let a wrong sub-answer contaminate the next.</strong> Re-derive from the stem if a later sub-item feels inconsistent.</li>
        </ol>
      </section>

      <!-- ========================================================= MULTI-ANSWER -->
      <section id="multi-answer">
        <h2>Multi-answer items — judge every option on its own</h2>
        <div class="kit-grid">
          <div class="kit-card">
            <h3>Do</h3>
            <ul>
              <li>Read the instruction: “select all that apply”, “which <em>can</em> be correct”, “which <em>must</em> be correct”.</li>
              <li>Mark each option T / F / special-case independently.</li>
              <li>Select every option you can justify and only those.</li>
              <li>Check units, signs and limiting cases in each option.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Do not</h3>
            <ul>
              <li>Stop after finding one correct option.</li>
              <li>Reject a statement just because it is unusual or conditional.</li>
              <li>Add a second option merely to avoid leaving it blank when there is no penalty; a wrong inclusion can lose partial credit.</li>
              <li>Assume a shared-stem multi-answer item uses the same key as its neighbour.</li>
            </ul>
          </div>
        </div>
        <div class="callout warning">
          <p class="co-title">“Can be correct” is not “must be correct”</p>
          <p>December 2025 Q14 sets this trap directly: statements that are only possible at a special value are still true answers to “which can be correct”. Judge the statement as written, not as a universal law.</p>
        </div>
      </section>

      <!-- ========================================================= ANSWER FORMAT -->
      <section id="answer-format">
        <h2>Answer format — make the option match the ask</h2>
        <p>A correct calculation in the wrong unit, precision or notation still matches a distractor. Check the requested form before you select an option.</p>
        <div class="table-wrap">
          <table>
            <caption>Format checks for numeric, uncertainty, vector, graph and symbolic answers.</caption>
            <thead><tr><th>If the answer is…</th><th>Check</th><th>Common distractor</th></tr></thead>
            <tbody>
              <tr><td>Numeric multiple choice</td><td>Same quantity asked, converted to the option's unit, with a plausible sign and magnitude; round only at the end.</td><td>Correct number in the wrong unit or prefix; unrounded intermediate used as the answer.</td></tr>
              <tr><td>Uncertainty / repeated data</td><td>Quote \\(x\\pm\\delta x\\) with matching decimal places; \\(\\delta x\\) to 1–2 significant figures; percentage only if asked.</td><td>More decimals than the uncertainty supports; quoting \\(\\sigma\\) instead of \\(\\sigma/\\sqrt N\\).</td></tr>
              <tr><td>Vector or direction</td><td>Magnitude and direction, or signed component, exactly as asked; state the angle reference and use degrees or radians as requested.</td><td>Magnitude only; a component with the wrong sign; radians mixed with degrees.</td></tr>
              <tr><td>Graph or table reading</td><td>Slope or intercept with units from the axis labels; area under the curve with the product of the axes' units.</td><td>Reading a point instead of the slope; dropping the axis multiplier or prefix.</td></tr>
              <tr><td>“Which is…” / multi-answer</td><td>Judge every option independently; select all and only defensible options; distinguish “can” from “must”.</td><td>Stopping at the first correct option; padding with an unsupported option.</td></tr>
              <tr><td>Formula / symbolic option</td><td>Dimensions, sign and limiting case match the setup; verify the direction of a ratio, not just its variables.</td><td>A dimensionally consistent expression that is inverted or misses a factor of 2.</td></tr>
              <tr><td>Scientific notation / prefixes</td><td>One leading digit unless the options show otherwise; exponent, sign and unit prefix included.</td><td>1 atm taken as 10⁵ Pa; 1 kWh converted as 10³ J instead of 3.6 × 10⁶ J; cm² vs m².</td></tr>
            </tbody>
          </table>
        </div>
        <div class="kit-grid">
          <div class="kit-card">
            <h3>Read the ask literally</h3>
            <ul>
              <li>Underline the noun: speed or velocity, energy or power, charge or current, magnitude or vector.</li>
              <li>Check “per unit length”, “per mole”, “per metre”, “per second” in the prompt and in the options.</li>
              <li>If two options differ only by a factor of 10, 2 or a sign, check prefixes and a limiting case first.</li>
              <li>When a question asks for a ratio, confirm whether it is larger/smaller or first/second before selecting.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Precision and notation</h3>
            <ul>
              <li>Keep extra digits through the calculation; round once at the end to match the data or the options.</li>
              <li>Uncertainty notation: \\(x = (a\\pm b)\\,\\text{unit}\\), with the last digit of \\(a\\) in the same decimal place as \\(b\\).</li>
              <li>Write negative numbers in brackets when substituting: \\((-2)^2=4\\), not \\(-2^2\\).</li>
              <li>For graph answers, units of slope are (y-unit)/(x-unit), even when the axes carry powers or prefixes.</li>
            </ul>
          </div>
        </div>
      </section>

      <!-- ========================================================= FINAL CHECK -->
      <section id="final-check">
        <h2>Final 60 seconds — the checklist</h2>
        <p>Tick these in the last minute; your ticks are saved on this device for the next paper.</p>
        <div class="checklist" id="ec-checklist">
          <label><input type="checkbox" data-ck="ask"> I answered the quantity the question asked for, not a related one.</label>
          <label><input type="checkbox" data-ck="units"> Units and prefixes: SI, requested unit, cm/mm, km/h, atm/L, eV/kWh.</label>
          <label><input type="checkbox" data-ck="sign"> Sign convention written before the equation and kept to the end.</label>
          <label><input type="checkbox" data-ck="angle"> Angles in degrees/radians as required; \\(\\omega\\) in rad/s; vector direction checked.</label>
          <label><input type="checkbox" data-ck="format"> Precision, uncertainty notation and option format match the request.</label>
          <label><input type="checkbox" data-ck="limit"> Limiting case, dimensions and order of magnitude are plausible.</label>
          <label><input type="checkbox" data-ck="multi"> Multi-answer: selected every correct option and only the correct options.</label>
          <label><input type="checkbox" data-ck="stem"> Shared stem: each part answered its own question; continuity checked.</label>
          <label><input type="checkbox" data-ck="transfer"> Every answer is transferred to the answer sheet and the numbering matches.</label>
        </div>
        <div class="checklist-actions">
          <button class="btn btn-sm" type="button" id="ec-checklist-reset">Reset checklist</button>
          <span class="checklist-status" id="ec-checklist-status" role="status" aria-live="polite">0 of 9 done</span>
        </div>
      </section>

      <!-- ========================================================= UNCERTAINTY -->
      <section id="uncertainty">
        <h2>Uncertainty card — decide before calculating</h2>
        <div class="table-wrap">
          <table>
            <caption>In-exam decision table for the uncertainty questions.</caption>
            <thead><tr><th>Situation</th><th>Use</th><th>Do not</th></tr></thead>
            <tbody>
              <tr><td>Two <strong>independent</strong> measured inputs</td><td>Add contributions in quadrature: \\(\\delta z_{\\rm ind}=\\sqrt{\\sum(\\partial f/\\partial x_i)^2\\delta x_i^2}\\).</td><td>Add absolute uncertainties linearly.</td></tr>
              <tr><td>Two outputs share a measured input</td><td>Errors are correlated; add signed contributions linearly: \\(\\delta z=\\sum(\\partial f/\\partial x_i)\\delta x_i\\).</td><td>Treat the shared input as two independent errors.</td></tr>
              <tr><td>Repeated measurements of one quantity</td><td>Scatter is \\(\\sigma\\); uncertainty of the mean is \\(\\sigma/\\sqrt N\\).</td><td>Quote \\(\\sigma\\) as the uncertainty of the mean.</td></tr>
              <tr><td>Compare with a reference or another result</td><td>\\(z=(x-\\mu)/\\delta x\\); |z| ≤ 2 consistent, 2–3 grey, &gt;3 reject.</td><td>Use the wrong uncertainty in the denominator.</td></tr>
              <tr><td>Random plus systematic</td><td>Combine standard uncertainties in quadrature; correct a known bias separately.</td><td>Average away a systematic offset by taking more readings.</td></tr>
              <tr><td>Quadratic equation gives two roots</td><td>List both, then discard the one the physical situation forbids.</td><td>Choose the negative root because it appears in the options.</td></tr>
              <tr><td>Rounding the final result</td><td>Quote uncertainty to 1–2 significant figures; round the value to match.</td><td>Overstate precision from a calculator display.</td></tr>
            </tbody>
          </table>
        </div>
        <p class="small muted">Related: <a href="../topics/uncertainties/index.html">Uncertainties topic</a> · <a href="../topics/uncertainties/index.html#formulas">formula cards</a> · <a href="../cheatsheets/uncertainties.html">formula sheet</a>.</p>
      </section>

      <!-- ========================================================= CONSTANTS -->
      <section id="constants">
        <h2>Constants, units and notation</h2>
        <div class="table-wrap">
          <table>
            <caption>Course constants. If the paper states a different value, use the paper's value.</caption>
            <thead><tr><th>Symbol</th><th>Value</th><th>Unit / note</th></tr></thead>
            <tbody>
              <tr><td>\\(g\\)</td><td>9.81</td><td>m/s² course default; some papers state 9.82 or 9.80665.</td></tr>
              <tr><td>\\(G\\)</td><td>6.674 × 10⁻¹¹</td><td>m³ kg⁻¹ s⁻²</td></tr>
              <tr><td>\\(k\\)</td><td>8.9876 × 10⁹</td><td>N m² C⁻² = \\(1/(4\\pi\\epsilon_0)\\)</td></tr>
              <tr><td>\\(\\epsilon_0\\)</td><td>8.854 × 10⁻¹²</td><td>F/m</td></tr>
              <tr><td>\\(\\mu_0\\)</td><td>4π × 10⁻⁷</td><td>T m/A = N/A²</td></tr>
              <tr><td>\\(e\\)</td><td>1.602176634 × 10⁻¹⁹</td><td>C, exact</td></tr>
              <tr><td>\\(k_B\\)</td><td>1.380649 × 10⁻²³</td><td>J/K, exact</td></tr>
              <tr><td>\\(N_A\\)</td><td>6.02214076 × 10²³</td><td>mol⁻¹, exact</td></tr>
              <tr><td>\\(R\\)</td><td>8.314462618</td><td>J/(mol K), gas constant</td></tr>
              <tr><td>\\(c\\)</td><td>2.99792458 × 10⁸</td><td>m/s, exact</td></tr>
              <tr><td>\\(h\\)</td><td>6.62607015 × 10⁻³⁴</td><td>J s, exact</td></tr>
              <tr><td>\\(\\sigma_{\\rm SB}\\)</td><td>5.670374419 × 10⁻⁸</td><td>W m⁻² K⁻⁴</td></tr>
            </tbody>
          </table>
        </div>
        <div class="kit-grid">
          <div class="kit-card">
            <h3>Conversions that appear in distractors</h3>
            <ul>
              <li>km/h → m/s: divide by 3.6.</li>
              <li>cm → m: ×10⁻²; mm → m: ×10⁻³; g → kg: ×10⁻³.</li>
              <li>rpm → rad/s: × 2π/60; degrees → radians: × π/180.</li>
              <li>L → m³: ×10⁻³; atm → Pa: ×101325; bar → Pa: ×10⁵.</li>
              <li>eV → J: ×1.602 ×10⁻¹⁹; kWh → J: ×3.6 ×10⁶; Ah → C: ×3600.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Symbols that change meaning by topic</h3>
            <ul>
              <li>\\(R\\): gas constant in thermodynamics; resistance in circuits; radius in geometry.</li>
              <li>\\(k\\): Coulomb constant; spring constant; Boltzmann constant; wave number.</li>
              <li>\\(E\\): energy; electric field; emf; Young's modulus.</li>
              <li>\\(W\\): work; weight; watt (unit).</li>
              <li>\\(\\omega\\): angular speed in rad/s; not frequency \\(f\\) in Hz.</li>
              <li>Always write the local symbol list before substituting.</li>
            </ul>
          </div>
          <div class="kit-card">
            <h3>Sign conventions</h3>
            <ul>
              <li><strong>Thermodynamics:</strong> \\(\\Delta E=Q-W\\), \\(Q\\) into gas positive, \\(W\\) by gas positive.</li>
              <li><strong>Fields:</strong> \\(\\vec E\\) points from high to low potential; force on a negative charge is opposite \\(\\vec E\\).</li>
              <li><strong>Mechanics:</strong> state which direction is positive before writing components.</li>
              <li><strong>Angles:</strong> right-handed; into page ⊗, out of page ⊙.</li>
              <li><strong>Uncertainty:</strong> \\(\\delta x\\ge0\\), but a signed difference can be negative.</li>
            </ul>
          </div>
        </div>
      </section>

      <!-- ========================================================= STUCK -->
      <section id="stuck">
        <h2>If you get stuck — a fixed ladder</h2>
        <ol class="kit-steps">
          <li><strong>Re-read the last sentence.</strong> Mark the exact quantity requested, including its unit.</li>
          <li><strong>Draw it.</strong> Free-body diagram, p–V diagram, field vectors or a number line. Label givens and unknowns.</li>
          <li><strong>Choose the system and the law.</strong> Newton, energy, momentum, first law, Faraday, or a direct definition. Write the law before substituting.</li>
          <li><strong>Check dimensions and units.</strong> A wrong dimension usually eliminates two options immediately.</li>
          <li><strong>Try a limiting case or symmetry.</strong> Set a mass, angle or distance to zero or infinity; does the answer behave physically?</li>
          <li><strong>Switch method.</strong> Forces stalled? Try energy. Energy stalled? Try momentum or kinematics.</li>
          <li><strong>Use the marking rule.</strong> Eliminate what you can; answer only if it beats the penalty, or attempt it if there is no penalty.</li>
        </ol>
      </section>

      <!-- ========================================================= CARDS -->
      <section id="cards">
        <h2>Topic exam cards</h2>
        <p>Each card is a single-screen working sheet: the question cues, the core formulas with their validity, the traps that make distractors plausible, and the check before you commit. The cards are ordered by exam frequency (the same order as the exam cockpit).</p>

        <div class="ec-toolbar" role="search" aria-label="Filter topic exam cards">
          <label class="ec-search-label" for="ec-search">Find a trigger, formula or trap</label>
          <input type="search" id="ec-search" placeholder="e.g. Carnot, rolling, Lenz, quadrature, momentum">
          <div class="seg" role="group" aria-label="Filter by exam evidence">
            <button type="button" class="on" data-band="all">All</button>
            <button type="button" data-band="revise-first">Revise first</button>
            <button type="button" data-band="standard">Standard</button>
            <button type="button" data-band="light">Light</button>
            <button type="button" data-band="syllabus">Syllabus only</button>
          </div>
          <span class="ec-count" id="ec-count" role="status" aria-live="polite">21 cards</span>
        </div>
        <p class="small muted ec-filter-note">Band meanings: %%BAND_HELP%% · Press <kbd>/</kbd> to jump to the search box, <kbd>Esc</kbd> to clear it.</p>

        <div id="ec-cards">
%%CARDS%%
        </div>
        <p class="small muted" id="ec-empty" role="status" hidden>No card matches that filter. Clear the search or choose “All”.</p>
      </section>

      <footer class="page-foot">
        <p>DTU 10060 Physics (PG) · <a href="../index.html">Home</a> · <a href="../exams/index.html">Exam cockpit</a> · <a href="../search.html">Search</a> · <a href="../glossary/index.html">Glossary</a></p>
      </footer>
    </div>
  </main>
</div>

<script src="../assets/vendor/katex/katex.min.js"></script>
<script src="../assets/vendor/katex/auto-render.min.js"></script>
<script src="../assets/js/physics.js"></script>
<script src="../assets/js/exam-mode.js"></script>
<script>
(function () {
  Phys.initChrome({ themeKey: "phys-theme" });
  Phys.renderMath(document.body);
  if (window.PhysExamMode) window.PhysExamMode.init();
})();
</script>
</body>
</html>
'''
    band_help = " ".join(
        f"<strong>{BAND_LABEL[b]}</strong> — {BAND_HELP[b]}"
        for b in ("revise-first", "standard", "light", "syllabus")
    )
    return (page
            .replace("%%SIDEBAR%%", sidebar)
            .replace("%%CARDS%%", cards_html)
            .replace("%%BAND_HELP%%", band_help))


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build_page(), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size:,} bytes, {len(CARDS)} cards)")


if __name__ == "__main__":
    main()
