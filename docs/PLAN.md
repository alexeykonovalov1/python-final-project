# Development roadmap

Initial release: CIS-117 final project. Instructor approval confirmed by the student on December 1, 2026. Course submission deadline: December 11, 2026 at 11:59 PM Pacific.

## Next implementation — conceptual quiz and AI

The 13-lesson curriculum and interactive diagrams are prepared; local GUI testing is still pending. Keep the current application scope unchanged.

### Step 1 — Offline conceptual quiz

- [ ] Create a small verified question/scenario bank linked to the two curriculum parts.
- [ ] Cover monotonicity (left/right under- and overestimation), curvature (midpoint/trapezoidal), exactness, sharp corners, missed oscillations, and Monte Carlo reliability.
- [ ] Emphasize reasoning and method selection over repetitive arithmetic. Include the function, interval, and sampling count wherever the answer depends on them.
- [ ] Add topic selection (Part I, Part II, or both), difficulty selection, and a five-question session.
- [ ] Implement question navigation, answer selection, explanatory feedback, and final scoring in Python.
- [ ] Test scoring and the offline fallback before introducing API calls.

### Step 2 — Gemini integration

- [ ] Load the Gemini API key and model from local environment configuration; never commit credentials.
- [ ] Select relevant lessons and verified scenarios locally. Send Gemini the selected topic, difficulty, scenario facts, and constraints.
- [ ] Request a structured JSON response containing five question variants with scenario identifiers and answer choices.
- [ ] Keep mathematical facts, canonical answers, and trusted explanations under Python's control. Gemini may vary wording and distractors; do not let its proposed answer key override the verified key.
- [ ] Validate response structure, known scenario identifiers, unique choices, answer mapping, and question count. Reject unsupported mathematical changes or ambiguous variants; schema validation alone cannot establish semantic correctness. Use verified offline questions whenever reliable validation is not possible.
- [ ] Keep the GUI responsive during requests and handle missing keys, API/network errors, and malformed output with a clear offline fallback.
- [ ] Test with sample responses before testing the live API.

### Step 3 — Remaining application work

- [ ] Derive and implement the six numerical methods independently, then test them with known integrals.
- [ ] Connect numerical methods to Experiment and compare accuracy, timing, function evaluations, and convergence.
- [ ] Add Gemini explanations grounded in locally computed experiment results; no AI-generated numerical answers are used as the source of truth.
- [ ] Implement SQLite persistence for experiment results and quiz attempts, and connect History.
- [ ] Complete local end-to-end testing, documentation, demonstration video, and course submission.

AI's main role is the quiz tutor; the numerical engine and grading remain deterministic Python code. AI-based history analysis is optional and deferred. No new feature is considered implemented until it has been added and tested.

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

Open `quiz.py` and `lessons.py`. Start with verified conceptual scenarios, then build the five-question offline quiz. After that, connect Gemini using the validation and fallback plan above. The general integration function bodies in `integration.py` remain deliberately unfinished for independent implementation.
