# Development journal

A dated record of mathematical derivations, experiments, observations, and open issues. This journal documents the CIS-117 Python final project.

## 2026-11-30 — Project initiation

- Established the Numerical Integration Lab repository and a Python application scaffold.
- Planned methods: left, right, and midpoint Riemann sums; trapezoidal rule; composite Simpson's rule; Monte Carlo integration.
- Proposed comparison criteria: approximation, absolute error, convergence, computational time, and number of integrand evaluations.
- At this stage, the numerical algorithms and experiments were still planned.

## 2026-12-01 — Educational application scope

- Planned four modes: Learn, Experiment, Quiz and History.
- Central learning sequence: predict a mathematical result, run an experiment, then explain the outcome.
- Gemini-generated questions are planned, with mathematical answers independently verified before grading.
- No numerical integration methods were completed in this design update.

## 2026-12-01 — Conceptual learning and a classical counterexample

- Added conceptual teaching material on monotonicity, curvature, method selection and sampling limitations.
- Illustrative case: for f(x) = |x - 0.5| on [0,1] with two subintervals, the exact integral and trapezoidal approximation are both 1/4, while Simpson's rule gives 1/6. Both methods use the same three sample locations.
- Teaching goal: demonstrate how alignment of corners with sampling panels changes error and method rankings.
- The example is an analytical teaching case; no general integration algorithms or computational experiments have been implemented.

## 2026-12-01 — Interactive visual learning design

- Keep each example integrand and interval fixed; vary only the subdivision or sample count.
- For the V-shaped teaching case, an even n divisible by four places the corner at a Simpson panel boundary, so both Simpson and trapezoidal are exact. When n = 2 modulo 4, a Simpson panel straddles the corner. This explains the behavior of the fixed teaching example.
- Diagrams visualize sampling and alignment without calculating general numerical integrals. Future experiments will measure the resulting errors.

## 2026-12-01 — Separate techniques from limitations

- Organized the learning curriculum into seven introductory lessons and six lessons on limitations and exceptional cases.
- Added established teaching examples of nonmonotonic endpoint sums, curvature cancellation, and missed oscillations. For f(x) = sin²(4πx) on [0,1], the exact integral is 1/2, yet at n = 4 the endpoint samples are zero and midpoint samples are one. The sampling grid can dominate accuracy even for smooth functions.
- These are analytical teaching examples, not results from completed computational experiments.

## 2026-12-01 — Coursework approval

- The student confirmed instructor approval of the alternative Python final project.

## 2026-12-01 — Quiz and AI implementation plan

- Next milestone: a five-question conceptual quiz aligned with both curriculum parts, using verified mathematical scenarios and explanatory feedback.
- Gemini will help vary question wording and explain locally computed experiment results. Python will control trusted answers and grading; invalid or unverifiable API responses will fall back to verified offline questions.
- Updated the development roadmap with implementation order and validation requirements. No quiz, numerical algorithm, API, or database implementation was changed in this documentation update.

## Entry template

### YYYY-MM-DD — Topic

- **Question or objective:**
- **Derivation or approach:**
- **Experiment and reproducibility details:**
- **Observation or result:**
- **Limitations / unresolved issues:**
- **Next step:**
- **Sources / code commit:**

Record substantive progress as it occurs. Distinguish teaching examples, verified reference results, and computational evidence. Do not include private correspondence, credentials, or personal information in this public repository.
