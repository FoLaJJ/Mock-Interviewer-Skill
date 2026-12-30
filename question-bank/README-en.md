# Question Bank Directory

This directory owns reusable questions, reference implementations, resume-signal indexes, and scoring rules. `../SKILL-en.md` owns the interview interaction and workflow. Do not duplicate the full interview loop here. Candidates should normally explain their reasoning; code files are optional references for requested implementation, coaching, or debrief.

## File map

| File | Purpose | Coverage and limits |
| --- | --- | --- |
| `leetcode_hot100_manifest.json` | Metadata, tags, weights, and solution keys for 100 Hot 100 entries | Python 100/100; C++ coverage is recorded by `cpp_covered` |
| `leetcode_hot100_questions.md` | Chinese question index | Index, not a complete worked solution for every entry |
| `leetcode_hot100_questions-en.md` | English question index | Keep the same question set as the Chinese index |
| `leetcode_hot100_python.py` | Hot 100 Python function references | Standard library first; verify each manifest key |
| `leetcode_hot100_cpp.cpp` | Hot 100 C++ STL references | Partial coverage; see the manifest |
| `leetcode_hot100_acm.md` | ACM input/output conventions and prompts | Includes a complete Two Sum program example and a Meeting Rooms II prompt; not a complete ACM solution set |
| `leetcode_hot100_acm_python.py`, `leetcode_hot100_acm_cpp.cpp` | ACM example entry points | Currently implement the Two Sum example |
| `ml_manifest.json`, `ml_questions.md`, `ml_questions-en.md` | 27 ML/DL questions, weights, focus points, and answer keys | Python 27/27; C++ coverage is recorded by `cpp_covered` |
| `ml_solutions.py`, `ml_solutions.cpp` | ML/DL reference implementations | NumPy in Python; STL and standard math functions in C++ |
| `ai_adapted_manifest.json`, `ai_adapted_questions.md`, `ai_adapted_questions-en.md` | 15 AI engineering adaptations | Python 15/15; C++ coverage is recorded by `cpp_covered` |
| `ai_adapted_solutions.py`, `ai_adapted_solutions.cpp` | AI adaptation references | System questions can be answered orally; these are supporting algorithms, not complete production systems |
| `direction-keywords.md`, `direction-keywords-en.md` | Chinese and English role/technology signals and resume-claim prompts | The language-specific sources for resume-claim analysis |
| `scoring-rubric.md`, `scoring-rubric-en.md` | Chinese and English scoring rules and worked examples | The language-specific sources for concrete scoring dimensions |

`solution_key` points to a callable Python reference; `cpp_solution_key` points to a C++ callable. If C++ code is absent, set `cpp_covered` to `false`. Never promise an implementation that is not present.

## Formats and selection

Formats include LeetCode Hot 100 function questions, ACM-format adaptations, AI adaptations, ML/DL questions, and resume-derived project or scenario questions. Start with oral modeling and reasoning. Only request code when the user or agreed interview format calls for it. ACM describes complete-program input/output; it does not automatically require live coding or execution.

Each fixed-answer question has a `weight` from 1 to 5. Filter by the requested format, role, and resume signals, then sample using the question weight, direct resume relevance, and a bonus for uncovered topics. Do not repeat a question in the same session. Weight controls selection frequency, never the candidate's score. KMeans, Softmax, stable Sigmoid, Self-Attention, and Multi-Head Attention are high-frequency ML topics with weight 5; preserve opportunities to assess the other topics.

Language conventions: standard-library Python for Hot 100, NumPy by default for ML, and STL for C++. The manifests record per-question implementation availability. An oral answer does not have to reproduce reference code.

## Using reference answers

In a live interview, ask first and consult the answer only after the candidate has tried or requests it. Use references to calibrate concepts, complexity, and edge cases while accepting other correct approaches. Assess reasoning for oral answers; assess code quality and test coverage only when implementation actually took place.
