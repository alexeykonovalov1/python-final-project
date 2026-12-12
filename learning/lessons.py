# CIS-117 Final Project - Numerical Integration Lab
# Two-part conceptual curriculum for the later quiz.

PART_ONE = "Part I - Integration techniques"
PART_TWO = "Part II - Limitations and exceptional cases"

LESSONS = {
    "01. Foundations": {
        "part": PART_ONE,
        "plot": "curve",
        "sections": [
            ("What are we approximating?", "A definite integral is signed area. Contributions above the x-axis are positive; contributions below it are negative."),
            ("Why numerical integration?", "Some integrals have no elementary antiderivative. Numerical methods estimate their values from samples of a function."),
            ("Accuracy", "Absolute error = |approximation - exact value|. An underestimate is numerically smaller than the exact integral; an overestimate is larger."),
            ("Our example", "For f(x) = x² on [0, 1], the exact integral is 1/3. We use this same example to learn the six methods."),
        ],
    },
    "02. Left Riemann sum": {
        "part": PART_ONE,
        "plot": "left",
        "sections": [
            ("How it works", "Divide [a, b] into n equal subintervals of width h = (b - a)/n. Each rectangle uses the height at its left endpoint. Add the signed rectangle areas."),
            ("Increasing versus decreasing", "For an increasing function the left sum underestimates; for a decreasing function it overestimates. Constant functions are exact."),
            ("Example", "For x² on [0, 1] with n = 2, sample at 0 and 0.5. The sum is 0.125, below 1/3."),
            ("Explore", "Increase n. The rectangles become thinner and fit this curve more closely."),
        ],
    },
    "03. Right Riemann sum": {
        "part": PART_ONE,
        "plot": "right",
        "sections": [
            ("How it works", "Use the right endpoint of each subinterval as the rectangle height."),
            ("Increasing versus decreasing", "For an increasing function the right sum overestimates; for a decreasing function it underestimates. Constant functions are exact."),
            ("Example", "For x² on [0, 1] with n = 2, sample at 0.5 and 1. The sum is 0.625, above 1/3."),
            ("Explore", "Compare this diagram with the left sum. For a monotonic function the two endpoint sums bracket the exact integral."),
        ],
    },
    "04. Midpoint Riemann sum": {
        "part": PART_ONE,
        "plot": "midpoint",
        "sections": [
            ("How it works", "Use the center of each subinterval as its rectangle height. Errors on opposite sides of a midpoint can balance."),
            ("Look at curvature", "For a convex (concave-up) function, midpoint underestimates. For a concave-down function, midpoint overestimates. Curvature matters rather than increasing or decreasing."),
            ("Example", "For x² on [0, 1] with n = 2, sample at 0.25 and 0.75. The approximation is 0.3125, below 1/3."),
            ("Strength", "Midpoint is exact for linear functions and often more accurate than endpoint sums for smooth curves."),
        ],
    },
    "05. Trapezoidal rule": {
        "part": PART_ONE,
        "plot": "trapezoid",
        "sections": [
            ("How it works", "Connect adjacent sample points with straight chords. Each signed trapezoid approximates the integral on its subinterval."),
            ("Look at curvature", "For a convex function chords lie above the curve, giving an overestimate. For a concave-down function chords lie below it, giving an underestimate."),
            ("Example", "For x² on [0, 1] with n = 2, the approximation is 0.375, above 1/3."),
            ("Strength", "Trapezoidal is exact for linear functions. Increasing n generally makes the chords better fit a smooth curve."),
        ],
    },
    "06. Simpson's rule": {
        "part": PART_ONE,
        "plot": "simpson_smooth",
        "sections": [
            ("How it works", "Fit a quadratic through three equally spaced sample points. Composite Simpson's rule uses pairs of subintervals, so n must be even."),
            ("Where the weights come from", "Integrating one quadratic gives weights 1, 4, 1. For n = 4, two panels share the middle endpoint. Its two weights add to 2, giving 1, 4, 2, 4, 1."),
            ("Using the weights", "Start and end with 1. Inside, alternate 4 and 2, starting and ending with 4. Multiply each height by its weight, add the results, then multiply by h/3, where h = (b - a)/n."),
            ("Why it is often accurate", "Quadratic panels capture curvature. Simpson's rule integrates polynomials of degree up to three exactly in exact arithmetic."),
            ("Example", "For x² on [0, 1] with n = 2, h = 1/2. The heights are 0, 1/4 and 1. Simpson's rule gives (1/6) × (0 + 4 × 1/4 + 1) = 1/3."),
            ("Explore", "Change n. The fitted panels continue to match x² exactly because the function is already quadratic."),
        ],
    },
    "07. Monte Carlo integration": {
        "part": PART_ONE,
        "plot": "monte",
        "sections": [
            ("How it works", "Draw independent uniform random x values from [a, b]. Multiply their average function value by the interval width."),
            ("Why it is different", "Unlike the other methods, sample locations are random. Different samples can produce different estimates."),
            ("Example", "For x² on [0, 1], suppose four samples are 0.10, 0.35, 0.70 and 0.90. Their mean function value is 0.358125, above 1/3."),
            ("Explore", "Reveal more points using the slider. The diagram uses a fixed illustrative sequence; it keeps earlier points in place."),
            ("Strength", "Monte Carlo is useful in higher-dimensional integration, where regular grids can become expensive."),
        ],
    },
    "08. Endpoint sums: changing direction": {
        "part": PART_TWO,
        "plot": "turning",
        "sections": [
            ("The limitation", "Left and right sums bracket the integral for monotonic functions. If a curve both rises and falls, neither general direction guarantee applies."),
            ("Counterexample", "Consider f(x) = 4x(1 - x) on [0, 1]. It increases then decreases. The exact integral is 2/3."),
            ("Observe the graph", "At n = 2, the left and right sums are both 0.5, below 2/3. The left sum is shown in orange; the right sum has the same total because the endpoint values agree."),
            ("Takeaway", "Equal endpoint sums do not imply an exact answer. Inspect the function's shape before predicting whether either sum overestimates or underestimates."),
        ],
    },
    "09. Midpoint and trapezoidal: changing curvature": {
        "part": PART_TWO,
        "plot": "curvature",
        "sections": [
            ("The limitation", "The usual midpoint and trapezoidal under/over rules require consistent convexity or concavity across the interval."),
            ("Counterexample", "Consider f(x) = 0.5 + 0.4 sin(2πx) on [0, 1]. Its curvature changes sign. The exact integral is 0.5."),
            ("Observe the graph", "The midpoint rectangles shown can lie above or below the curve. Symmetry makes positive and negative errors cancel. Both midpoint and trapezoidal rules are exact for this particular function on any uniform grid."),
            ("Takeaway", "Changing curvature removes the universal error-direction guarantee. It does not necessarily cause a large error; cancellation can even give an exact result."),
        ],
    },
    "10. Simpson's rule: sharp corners": {
        "part": PART_TWO,
        "plot": "simpson",
        "sections": [
            ("The limitation", "A higher-order method is not always better. Smoothness and alignment of sample locations can matter more than the method's usual convergence rate."),
            ("Counterexample", "For f(x) = |x - 0.5| on [0, 1], the exact integral is 1/4. The function is linear on each side of a sharp corner."),
            ("Compare equal sampling", "With n = 2, both methods use x = 0, 0.5 and 1. Trapezoidal is exact. Simpson's quadratic is 2(x - 0.5)², with integral 1/6 and absolute error 1/12."),
            ("Try n = 2, 4 and 6", "At n = 4 the corner lies on a Simpson panel boundary, so both methods are exact. At n = 6 a panel straddles the corner again. Increasing n does not guarantee a smaller error at every step."),
            ("Takeaway", "Splitting at a known corner can help. Sharp corners do not automatically make Simpson's worse. Its error direction is not determined by monotonicity or concavity alone."),
        ],
    },
    "11. Fixed grids: missed oscillations": {
        "part": PART_TWO,
        "plot": "oscillation",
        "sections": [
            ("The limitation", "A fixed sampling grid can completely miss narrow peaks or rapid oscillations, even for a smooth function."),
            ("Counterexample", "Consider f(x) = sin²(4πx) on [0, 1]. The exact integral is 1/2."),
            ("n = 4", "Every grid point lands at a zero. The left, right, trapezoidal and Simpson estimates are all 0. The midpoints land at the peaks, so the midpoint estimate is 1."),
            ("n = 8", "Grid heights alternate between 0 and 1. The left, right, midpoint and trapezoidal estimates are all 1/2. Simpson's rule gives 2/3 because each peak gets a weight of 4."),
            ("Try it", "Move the slider from 4 to 8. Watch the new points land on the peaks. Then try n = 16 in Experiment to see when Simpson's rule also gives 1/2."),
            ("Takeaway", "A smooth curve is not enough to guarantee accuracy on a coarse grid. Refine or change the sampling grid; split at known trouble spots. Random samples can also miss narrow features."),
        ],
    },
    "12. Monte Carlo: randomness and reliability": {
        "part": PART_TWO,
        "plot": "monte",
        "sections": [
            ("The limitation", "Monte Carlo has no guaranteed direction of error on a single run. More samples do not guarantee a more accurate individual estimate."),
            ("Statistical accuracy", "Uniform independent sampling gives an unbiased estimate for integrable functions. With finite variance, root-mean-square error decreases like 1/sqrt(n)."),
            ("Observe the graph", "The same fixed x² example reveals a growing sequence of sample points. Random samples can cluster or leave gaps. The sequence begins with four chosen teaching points; it is not a statistical experiment."),
            ("Takeaway", "Use repeated independent trials to assess reliability. Monte Carlo is often inefficient compared with deterministic methods for smooth one-dimensional integrals."),
        ],
    },
    "13. Choosing and comparing methods": {
        "part": PART_TWO,
        "plot": "simpson",
        "sections": [
            ("Monotonic or curved?", "For monotonic functions use endpoint sums to bracket the integral. Use curvature to predict the direction of midpoint and trapezoidal errors."),
            ("Smooth or piecewise-linear?", "Simpson's is often strong for sufficiently smooth curves. Trapezoidal is exact for piecewise-linear functions when all corners align with the grid."),
            ("Hard-to-sample functions", "Oscillations, narrow spikes and discontinuities can defeat coarse grids. Consider refinement or splitting at known trouble spots. Random sampling may help in some settings but can also miss features."),
            ("Fair comparison", "Compare at the same number of actual function evaluations. With shared endpoints reused, composite trapezoidal and Simpson use n + 1 evaluations; midpoint uses n."),
            ("Convergence", "Under suitable smoothness assumptions, typical error bounds scale as 1/n for endpoint sums, 1/n² for midpoint and trapezoidal, and 1/n⁴ for Simpson. Monte Carlo RMS error scales as 1/sqrt(n) with finite variance. These are not universal exact errors."),
            ("Ready for the quiz", "Explain why a method is appropriate, identify the assumptions behind each error rule, and recognize situations in which a different method can outperform it."),
        ],
    },
}


def get_lesson(method):
    """Return the lesson data for the selected topic."""
    return LESSONS[method]
