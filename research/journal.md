# Research journal

A dated record of mathematical derivations, experiments, observations, and open issues. This is research groundwork, separate from the CIS-117 coursework. An observation is not a proved result.

## 2026-11-30 — Project initiation

- Established the Numerical Integration Lab repository and a Python application scaffold.
- Planned methods: left, right, and midpoint Riemann sums; trapezoidal rule; composite Simpson's rule; Monte Carlo integration.
- Proposed comparison criteria: approximation, absolute error, convergence, computational time, and number of integrand evaluations.
- Potential extension: investigate how properties of the integrand affect numerical performance, rather than only comparing established algorithms.
- Status: no algorithms, derivations, experiments, or original results completed yet. Alternative coursework topic and future Honors arrangement require instructor approval.

## 2026-12-01 — Educational application scope

- Planned four modes: Learn, Experiment, Quiz and History.
- Central learning sequence: predict a mathematical result, run an experiment, then explain the outcome.
- Gemini-generated questions are planned, with mathematical answers independently verified before grading.
- The educational application is coursework infrastructure; future Honors work will investigate mathematical properties, error and convergence.
- No numerical integration methods or original research findings were completed in this design update.

## 2026-12-01 — Conceptual learning and a classical counterexample

- Added conceptual teaching material on monotonicity, curvature, method selection and sampling limitations.
- Illustrative case (established quadrature mathematics, not an original research finding): for f(x) = |x - 0.5| on [0,1] with two subintervals, the exact integral and trapezoidal approximation are both 1/4, while Simpson's rule gives 1/6. Both methods use the same three sample locations.
- Motivation for later research: investigate when alignment of corners with sampling panels changes error and method rankings.
- The example is an analytical teaching case; no general integration algorithms or computational experiments have been implemented.

## 2026-12-01 — Interactive visual learning design

- Keep each example integrand and interval fixed; vary only the subdivision or sample count.
- For the V-shaped teaching case, an even n divisible by four places the corner at a Simpson panel boundary, so both Simpson and trapezoidal are exact. When n = 2 modulo 4, a Simpson panel straddles the corner. This is mathematical reasoning for the fixed teaching case, not an original research result.
- Diagrams visualize sampling and alignment without calculating general numerical integrals. Future experiments will measure the resulting errors.

## 2026-12-01 — Separate techniques from limitations

- Organized the learning curriculum into seven introductory lessons and six lessons on limitations and exceptional cases.
- Added established teaching examples of nonmonotonic endpoint sums, curvature cancellation, and missed oscillations. For f(x) = sin²(4πx) on [0,1], the exact integral is 1/2, yet at n = 4 the endpoint samples are zero and midpoint samples are one. The sampling grid can dominate accuracy even for smooth functions.
- Future research can investigate the relationship between sampling grids, integrand properties, and numerical error. These are teaching examples, not novel findings or completed computational experiments.

## 2026-12-01 — Coursework approval

- The student confirmed instructor approval of the alternative Python final project.
- This approval covers the Python coursework; separate Math Honors mentorship and program approval remain pending.

## Entry template

### YYYY-MM-DD — Topic

- **Question or objective:**
- **Derivation or approach:**
- **Experiment and reproducibility details:**
- **Observation or result:**
- **Limitations / unresolved issues:**
- **Next step:**
- **Sources / code commit:**

Record substantive progress as it occurs. Distinguish independently derived mathematics, established results from references, computational evidence, and untested conjectures. Do not include private correspondence, credentials, or personal information in this public repository.
