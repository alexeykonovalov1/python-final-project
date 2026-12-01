# Development roadmap

Initial release: CIS-117 final project. Instructor approval confirmed by the student on December 1, 2026. Course submission deadline: December 11, 2026 at 11:59 PM Pacific.

## Phase 1 — Mathematics

- [ ] Derive the formula for each numerical integration method.
- [ ] Implement left, right and midpoint Riemann sums.
- [ ] Implement trapezoidal rule and Simpson's rule.
- [ ] Implement Monte Carlo integration.
- [ ] Validate bounds and subdivision/sample counts.
- [ ] Test against analytically known definite integrals.

## Phase 2 — Experiments

- [ ] Select a small collection of functions with known exact integrals.
- [ ] Compare approximation, absolute error and elapsed time.
- [ ] Count actual function evaluations for fair comparisons.
- [ ] Study error against increasing sample counts.
- [ ] Repeat Monte Carlo trials and report RMS error or uncertainty.
- [ ] Plot results and convergence.

## Phase 3 — Application

- [ ] Connect the numerical methods to Tkinter controls.
- [ ] Organize results using lists and dictionaries.
- [ ] Save and retrieve experiment history using SQLite.
- [x] Create Learn, Experiment, Quiz and History tabs.
- [x] Add introductory lesson content and an offline quiz demo.
- [x] Add conceptual lessons, diagrams, worked examples and lesson navigation.
- [x] Add adjustable subdivision/sample controls and contextual diagram feedback.
- [x] Separate 13 lessons into techniques and limitations/exception cases, with dedicated navigation and visual counterexamples.
- [ ] Test the Learn tab locally and refine the explanations.
- [ ] Derive general formulas independently when implementing the methods.
- [ ] Design conceptual quiz questions tied to lessons: under/overestimation, curvature, method selection, and sampling limitations.
- [ ] Implement the predict → experiment → explain workflow.
- [ ] Integrate Gemini for practice problems, explanations and at least five quiz questions per session.
- [ ] Validate generated question structure and independently verify answer keys.
- [ ] Grade complete quizzes in Python and display answers, explanations and scores.
- [ ] Store and retrieve quiz attempts, individual answers and scores in SQLite.
- [ ] Run quiz tests and test GUI interaction.
- [ ] Test invalid input, missing API key and API failure handling.

## Phase 4 — Submission

- [ ] Review header comments and docstrings.
- [ ] Run the program locally and test all features.
- [ ] Record a short demonstration and add it to README.
- [ ] Confirm the public repository contains no credentials.
- [ ] Submit the repository link by December 11 at 11:59 PM.

## Optional portfolio polish (after core functionality is complete)

- [ ] Add actual application screenshots and a concise demonstration to the README.
- [ ] Include reproducible example comparisons showing smooth functions, sharp corners and missed oscillations.
- [ ] Document mathematical assumptions, known limitations, and the distinction between deterministic error and Monte Carlo uncertainty.
- [ ] Make installation and offline learning/quiz behavior clear for external users.
- [ ] Publish a tagged release once the application has been tested.
- [ ] Consider an appropriate open-source license before inviting reuse.

These are presentation and usability improvements, not prerequisites for course submission. Do not expand the scope before the core application is working.

## Start here next time

Open `integration.py`. Begin with the left Riemann sum, then test it before moving to the right and midpoint methods. The function bodies have deliberately been left unfinished.
