# CIS-117 Final Project — Numerical Integration Lab
# Conceptual lessons for the later quiz. Examples are fixed teaching cases.

LESSONS = {
    "1. Foundations": {
        "plot": "curve",
        "sections": [
            ("What are we approximating?", "A definite integral is the signed area between a curve and the x-axis. Above the axis contributes positively; below contributes negatively."),
            ("Why numerical integration?", "Some integrals are difficult or impossible to express with elementary antiderivatives. Numerical methods estimate their values from function samples."),
            ("Accuracy", "Absolute error = |approximation - exact value|. An underestimate is numerically smaller than the exact integral; an overestimate is larger. A small absolute error means a more accurate result."),
            ("What determines the best method?", "The shape and smoothness of the function, sample locations, and the number of function evaluations all matter. More sophisticated does not always mean more accurate."),
            ("Example", "For f(x) = x² on [0, 1], the exact integral is 1/3. We will use this same example to compare several methods."),
        ],
    },
    "2. Left Riemann sum": {
        "plot": "left",
        "sections": [
            ("How it works", "Divide [a, b] into n equal subintervals of width h = (b - a)/n. Use the left endpoint to choose each rectangle's height. Add the signed rectangle areas."),
            ("When is it an underestimate?", "For an increasing function, the left endpoint is the smallest function value in each subinterval. The rectangles give an underestimate (strict if the function is strictly increasing)."),
            ("When is it an overestimate?", "For a decreasing function, the left endpoints are the largest values. The sum overestimates the integral. Constant functions are integrated exactly."),
            ("Example", "For x² on [0, 1] with n = 2, the sample locations are 0 and 0.5. The sum is 0.125, below the exact 1/3."),
            ("Limitation", "If a function increases and decreases within the interval, there is no general guarantee about the direction of the error. Individual errors can cancel."),
        ],
    },
    "3. Right Riemann sum": {
        "plot": "right",
        "sections": [
            ("How it works", "Use the right endpoint of each equal subinterval for the rectangle height instead of the left endpoint."),
            ("Increasing versus decreasing", "For an increasing function, the right sum overestimates the integral. For a decreasing function, it underestimates. For a constant function it is exact."),
            ("Example", "For x² on [0, 1] with n = 2, use x = 0.5 and x = 1. The right sum is 0.625, above the exact 1/3."),
            ("Compare with the left sum", "For an increasing function, the left and right sums bracket the exact integral. This does not mean that either endpoint method is always closer than the other."),
        ],
    },
    "4. Midpoint Riemann sum": {
        "plot": "midpoint",
        "sections": [
            ("How it works", "Use the center of each subinterval for the rectangle height. This often balances the error on opposite sides of the midpoint."),
            ("Look at curvature", "For a convex (concave-up) function, midpoint rectangles underestimate the integral. For a concave-down function, they overestimate it. This is about curvature, not whether the function increases or decreases."),
            ("Example", "For x² on [0, 1] with n = 2, use x = 0.25 and x = 0.75. The approximation is 0.3125, below the exact 1/3."),
            ("Strengths and limits", "Midpoint is exact for linear functions and often more accurate than endpoint sums for smooth curves. If curvature changes sign, a universal under/over rule is unavailable."),
        ],
    },
    "5. Trapezoidal rule": {
        "plot": "trapezoid",
        "sections": [
            ("How it works", "Connect adjacent sample points with straight lines. Each signed trapezoid approximates the integral on its subinterval."),
            ("Look at curvature", "For a convex (concave-up) function, the chord lies above the curve, so the trapezoidal rule overestimates. For a concave-down function, it underestimates."),
            ("Example", "For x² on [0, 1] with n = 2, the trapezoidal approximation is 0.375, above the exact 1/3."),
            ("When is it especially useful?", "It is exact for linear functions and piecewise-linear functions when every corner lies on a subdivision boundary. A sharp corner inside a subinterval can still cause error."),
        ],
    },
    "6. Simpson's rule": {
        "plot": "simpson",
        "sections": [
            ("How it works", "Instead of rectangles or straight chords, fit a quadratic through three equally spaced sample points. Composite Simpson's rule uses pairs of subintervals, so n must be even."),
            ("Why is it often accurate?", "For sufficiently smooth functions it can capture curvature well. It integrates polynomials of degree up to three exactly in exact arithmetic. For x² on [0, 1] with n = 2 it gives exactly 1/3."),
            ("Important limitation: a sharp corner", "Consider f(x) = |x - 0.5| on [0, 1]. It is V-shaped. The function is linear on either side of x = 0.5, but it is not differentiable there."),
            ("A concrete counterexample", "With n = 2, both methods sample x = 0, 0.5 and 1. Trapezoidal is exact: 1/4. Simpson's fitted quadratic is 2(x - 0.5)², whose integral is 1/6. Simpson's absolute error is 1/12; trapezoidal error is zero."),
            ("Try the slider", "Compare n = 2, 4 and 6. With n = 4, the corner is a Simpson panel boundary and both methods are exact. With n = 6, a Simpson panel straddles the corner again. More subdivisions do not guarantee a smaller error at every step."),
            ("Takeaway", "A higher-order method is not always better. When a known corner is a panel boundary, splitting at it can help. Sharp turns do not automatically make Simpson's worse; the location and sampling matter. Simpson's has no general under/over rule based only on increasing/decreasing or concavity."),
        ],
    },
    "7. Monte Carlo integration": {
        "plot": "monte",
        "sections": [
            ("How it works", "Draw independent uniform random x values from [a, b]. Estimate the integral as the interval width multiplied by the average of the sampled function values."),
            ("Why is it different?", "Unlike the other methods, sample positions are random. Different random samples can give different estimates of the same integral."),
            ("Example", "For x² on [0, 1], suppose four samples are 0.10, 0.35, 0.70 and 0.90. Their mean function value is 0.358125. The exact integral is 1/3. This particular estimate is too high, but another run could be too low."),
            ("Strengths and limits", "Monte Carlo is unbiased for integrable functions under uniform sampling, and with finite variance its root-mean-square error decreases like 1/sqrt(n). It is often inefficient for smooth one-dimensional functions but useful in higher-dimensional problems."),
            ("Takeaway", "Increasing the sample count reduces typical statistical error, not necessarily the error of every individual run. Use repeated trials to assess reliability. The diagram reveals a fixed illustrative sequence, so increasing n does not replace the previous sample points."),
        ],
    },
    "8. Choosing a method": {
        "plot": "simpson",
        "sections": [
            ("Smooth functions", "For smooth one-dimensional curves, Simpson's is often a strong choice. Midpoint and trapezoidal are simpler alternatives. No method is guaranteed to be most accurate for every function."),
            ("Monotonic functions", "Left and right sums can bracket the integral if a function is monotonic. This is useful when the direction of the error matters."),
            ("Linear or piecewise-linear functions", "Trapezoidal is exact on straight segments. If all corners align with subdivision boundaries it can beat Simpson's, as in the V-shaped example."),
            ("Oscillations, spikes and discontinuities", "Fixed sampling grids can miss narrow peaks or oscillations. Refining the grid or splitting at known trouble spots can help. Random sampling can also miss rare narrow features."),
            ("Fair comparisons", "Compare methods at the same number of actual function evaluations, not just the same n. Midpoint uses n evaluations, while composite trapezoidal and Simpson use n + 1 when shared endpoints are reused."),
            ("Convergence", "For sufficiently smooth functions on a fixed interval, typical error bounds are proportional to 1/n for endpoint sums, 1/n² for midpoint and trapezoidal, and 1/n⁴ for Simpson. Monte Carlo RMS error scales like 1/sqrt(n) with finite variance. These bounds are not exact error formulas; non-smooth functions may behave differently."),
        ],
    },
}


def get_lesson(method):
    """Return the lesson data for the selected topic."""
    return LESSONS[method]
