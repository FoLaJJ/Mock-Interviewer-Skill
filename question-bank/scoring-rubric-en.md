# Interview Scoring Rubric

Score only observable answers and evidence from this session. A single-question drill, short sprint, or narrow interview may receive a **provisional total**, but always report coverage and confidence. Mark untested dimensions as “not assessed”; do not silently score them as zero or invent evidence. Never present a narrow sample as a complete role judgment. If the user asks only for feedback, a numeric total is optional.

## Dimensions and weights

Rate each assessed dimension from 0 to 5, then apply its weight.

| Dimension | Weight | Evidence to assess |
| --- | ---: | --- |
| Technical correctness and fundamentals | 25 | Correct concepts, algorithms, or system behavior; sound explanation of the mechanism |
| Reasoning structure and communication | 15 | Defines the goal and assumptions, reasons in clear steps, states a clear conclusion |
| Complexity and edge-case awareness | 15 | Complexity, input limits, boundary cases, failure conditions, and counterexamples |
| Ownership and evidence | 15 | Individual responsibility; baselines, measurement, attribution, and reproducible evidence |
| Trade-offs | 10 | Compares viable alternatives and explains fit, cost, and benefit |
| Engineering judgment | 10 | Testing, observability, capacity, reliability, cost, security, or maintainability when relevant |
| Honesty and learning ability | 10 | Separates facts, assumptions, and unknowns; proposes useful verification or a learning path |
| **Total** | **100** | |

## Calculation and coverage

Normalize over assessed dimensions so untested areas are not silently treated as zero:

assessed weight = sum(weight of assessed dimensions)

provisional total = sum(score / 5 * dimension weight) / assessed weight * 100

coverage = assessed weight / 100 * 100%

The provisional total describes performance on the observed sample, not overall role readiness. Always report coverage. If assessed weight is below 50, or only one question was scored, label the result “insufficient evidence; provisional”; do not use the number alone for a pass/fail decision. You may also show the unnormalized weighted points for comparison, but do not call that the candidate’s final percentage score.

## Anchors

| Score | Anchor |
| ---: | --- |
| 5 | Complete and accurate, well supported, and anticipates a key boundary, alternative, or failure mode |
| 4 | Core answer is correct and solid, with one minor omission that does not change the conclusion |
| 3 | Direction is mostly right, but a key step needs prompting or evidence/boundaries are incomplete |
| 2 | Some useful understanding, but a key mechanism, reasoning step, or evidence is missing |
| 1 | Scattered terms or guesses; core conclusion is wrong and not self-corrected |
| 0 | The dimension was directly assessed, but there was no usable answer or the answer contradicted a core fact |

“Not assessed” is not a zero. Saying “I don’t know” does not automatically lower honesty: a candidate may score well by accurately bounding the unknown and proposing a sound way to verify it.

## Oral and coding interviews

For an oral interview, score correctness, reasoning, complexity and boundaries, relevant trade-offs and engineering judgment, plus ownership/evidence or learning ability only when the prompt actually elicits them. **Do not require code or deduct for not writing, compiling, or running code.**

Only when implementation actually occurred, add evidence about implementation quality and test coverage, such as interface handling, readability, error handling, and test choice. Map this evidence to existing dimensions; do not add duplicate points. Team-project ownership is evidence within “Ownership and evidence,” not an extra score.

## Score bands

Use these only when coverage is sufficient. With narrow coverage, explain the observed dimensions instead of mechanically assigning a broad label.

- **90–100**: Broad evidence is strong; handles constraints, counterexamples, and trade-offs.
- **75–89**: Solid fundamentals with a few specific, addressable gaps.
- **60–74**: Handles common questions, but is inconsistent on evidence, trade-offs, or complex cases.
- **40–59**: Several important gaps require focused fundamentals and project-evidence work.
- **0–39**: The answers provide little relevant evidence or show serious misunderstandings.

## Worked example: one oral Softmax question

The candidate says to subtract the maximum logit along the class axis, exponentiate, and normalize. They explain shift invariance and overflow protection, give O(C) time and O(C) output space, and note that an all-masked row needs a defined policy. They write no code.

| Dimension | Score | Evidence |
| --- | ---: | --- |
| Technical correctness and fundamentals | 5/5 | Formula, shift invariance, and stability are correct |
| Reasoning structure and communication | 4/5 | Clear steps followed by the reason for stabilization |
| Complexity and edge-case awareness | 4/5 | Correct complexity and all-masked case; empty-input policy omitted |
| Ownership and evidence | Not assessed | No project claim was part of the prompt |
| Trade-offs | 3/5 | Mentions stability but not alternatives such as fused log-sum-exp |
| Engineering judgment | 3/5 | Spots the mask failure mode; dtype and batch behavior are not discussed |
| Honesty and learning ability | 4/5 | Labels the all-masked policy as an assumption and proposes validating downstream behavior |

Assessed weight is 85. The weighted points are `25×5/5 + 15×4/5 + 15×4/5 + 10×3/5 + 10×3/5 + 10×4/5 = 69`, so `69/85 ≈ 81.2`; the provisional normalized total is about **81/100**, coverage is **85%**, and confidence is **low (one question, one topic)**. Implementation quality is “not assessed”; no code deduction applies. The supported conclusion is “solid oral Softmax answer,” not a claim about overall ML ability.

## Debrief template

Scope: oral / implementation / project deep dive / mixed
Provisional total: __/100 (label if evidence is insufficient)
Coverage: __% (assessed weight __ / 100)
Confidence: high / medium / low; why: ...

Dimensions: score / maximum / concrete evidence; mark untested dimensions “not assessed”
Strongest signal: cite a specific answer or judgment
Largest risk: incorrect knowledge / weak evidence / unclear attribution / unclear communication / missing boundaries
Next steps: 2–3 actions, including at least one retry question
Implementation quality and test coverage: include only when coding occurred
