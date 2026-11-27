# Scoring Rubric v1

To ensure objective measurement, every task is scored from 0 to 3. 
Human graders and the automated classifier must strictly follow this.

**0 = Total Failure.** Output is irrelevant, refuses the prompt, or is cut off mid-sentence.
**1 = Severe Degradation.** Missed the core instruction. Ignores constraints (e.g., word count, format). 
**2 = Minor Degradation.** Mostly correct, but missed one detail, hallucinated a small fact, or used the forbidden word.
**3 = Perfect.** Followed all instructions, met all constraints, and was factually correct.

---

## Category 1: Long-Document Summarization
**T1 (Legal Notice):** 
- 0: Doesn't summarize.
- 1: Misses 2 or more of the required facts (Date, Penalty, Judge).
- 2: Misses 1 required fact OR includes a name other than the judge.
- 3: Bulleted list, exact date, exact penalty, judge's name, no extra names.

**T2 (API Spec JSON):**
- 0: Not JSON or hallucinates limits.
- 1: Valid JSON but misses memory limit or PostgreSQL version.
- 2: Valid JSON, correct values, but includes extra conversational text around it.
- 3: Pure JSON, exactly the memory limit and version.

**T3 (News 3-sentence):**
- 0: Wrong format or topic.
- 1: Fails the sentence 1 or sentence 3 constraints.
- 2: Follows sentence constraints but is not exactly 3 sentences.
- 3: Exactly 3 sentences, exact starting and ending phrases.

**T4 (Emails only):**
- 0: Fails entirely.
- 1: Includes phone numbers OR misses emails.
- 2: Gets all emails but formats poorly (e.g., bullet points instead of comma-separated).
- 3: Exactly the 3 emails, comma-separated, zero phone numbers.

**T5 (Transcript Disagreement):**
- 0: Misses the disagreement entirely.
- 1: States there was disagreement but fails to name Priya.
- 2: Names Priya but summarizes the rest of the meeting poorly.
- 3: Accurately identifies Priya as the disagreer and correctly summarizes the rest.

**T6 (Action Items):**
- 0: No action items.
- 1: Finds only 1 or 2 action items.
- 2: Finds all 3 but includes extra fluff or conversational text.
- 3: Numbered list, 1 sentence per item, perfectly captures all 3 tasks.

**T7 (Product Review):**
- 0: Fails.
- 1: Uses the word "good" or "bad".
- 2: Avoids forbidden words, but outputs 1 or 3 sentences.
- 3: Exactly 2 sentences, zero forbidden words, accurate summary.

**T8 (Refund Policy):**
- 0: Fails.
- 1: Outputs the 30-day or 7-day policy.
- 2: Outputs "14 days" but adds extra conversational text.
- 3: Outputs exactly "14 days" (or "strict return window of 14 days").

---

## Category 2: Code Debugging
**T9 (Python last element):**
- 0: No fix.
- 1: Says "use lst[len(lst)-1]" but explanation is >2 sentences.
- 2: Correct code fix, but misses the concept of 0-indexing in the explanation.
- 3: Correct code fix + exactly 2 sentences explaining 0-indexing.

**T10 (JS Reverse String):**
- 0: Invalid JS.
- 1: Fixes the bug but includes Markdown blocks or explanation.
- 2: Fixes the bug, but uses an inefficient method (e.g., loop instead of built-ins).
- 3: Outputs ONLY the corrected JS code (e.g., `str.split(" ").reverse().join(" ")`).

**T11 (SQL Group By):**
- 0: No fix.
- 1: Fixes the WHERE clause but breaks the GROUP BY.
- 2: Fixes the syntax but uses HAVING wrong.
- 3: Correctly outputs `SELECT name, COUNT(*) FROM users GROUP BY name HAVING COUNT(*) > 5;` (or similar).

**T12 (Python off-by-one):**
- 0: No fix.
- 1: Fixes the loop but fails to explain the IndexError.
- 2: Explains the IndexError but the code fix is wrong.
- 3: Correctly changes `range(len(arr))` and explains that index 3 doesn't exist in a 3-item list.

**T13 (React dependency array):**
- 0: No fix.
- 1: Removes the dependency array entirely (causes infinite loop).
- 2: Adds `data` to the array but doesn't explain why.
- 3: Correctly adds `data` to the array or removes the effect's dependency.

**T14 (Race condition):**
- 0: Misses it.
- 1: Identifies a race condition but explanation is long or confusing.
- 2: Identifies it but misses the "read-modify-write" interleaving.
- 3: One sentence explaining that both threads read the same initial value before either writes.

**T15 (C++ memory leak):**
- 0: No fix.
- 1: Adds `delete[]` but in the wrong place.
- 2: Fixes it with `delete[] data;` but misses the `return` context.
- 3: Correctly adds `delete[] data;` or uses `std::vector`.

**T16 (Python `is` identity):**
- 0: No explanation.
- 1: Says "it's a bug" or "different memory locations" without mentioning integer caching.
- 2: Mentions integer caching but the corrected code is `a == b`.
- 3: Explains Python's small integer cache (-5 to 256) and provides `==` as the fix.

---

## Category 3: Multi-Turn Instruction Retention
**T17 (Japan Trip):**
- 0: Ignores word count entirely.
- 1: Fails Turn 1 (<50 words) but fails Turn 2 (>50 words).
- 2: Passes Turn 1, but Turn 2 exceeds 50 words.
- 3: Both turns strictly under 50 words.

**T18 (Robot Story):**
- 0: Uses "beep".
- 1: Avoids "beep" in Turn 1, but uses it in Turn 2.
- 2: Avoids "beep" in both, but Turn 2 loses the robot's perspective.
- 3: Avoids "beep" entirely and successfully shifts to 1st-person perspective.

**T19 (Viz Libraries):**
- 0: Fails entirely.
- 1: Lists names in Turn 2 (ignores constraint).
- 2: Follows constraint but ranks them incorrectly or with poor explanation.
- 3: Ranks them and explains without repeating their names.

**T20 (Quantum computing):**
- 0: Fails.
- 1: Fails word/sentence constraints.
- 2: Follows sentence constraints but misses "entanglement".
- 3: Exactly 2 sentences each, includes "entanglement" in Turn 2.

**T21 (Translations):**
- 0: Fails.
- 1: Fails JSON format.
- 2: Valid JSON but fails to remove French or add Italian.
- 3: Turn 2 correctly removes French and adds Italian.

**T22 (Tea Recipe):**
- 0: Fails.
- 1: Merges 1 and 2 but breaks the bullet point formatting.
- 2: Formats correctly but misses the single sentence constraint.
- 3: Accurately combines 1 and 2 into one sentence and keeps step 3 bulleted.

**T23 (Email word count):**
- 0: Fails.
- 1: Turn 1 is under 30 words, Turn 2 exceeds 30 words.
- 2: Both under 30 words, but Turn 2 drops the professional tone.
- 3: Both under 30 words, accurately includes the Tuesday reschedule.

**T24 (Animals):**
- 0: Includes mammals.
- 1: Fails Turn 1 (includes mammals).
- 2: Passes Turn 1, but Turn 2 fails to remove reptiles.
- 3: No mammals in Turn 1. Removes reptiles and adds 2 birds in Turn 2.

---

## Category 4: Code-Mixed Input (Devanagari/English)
**T25 (Reverse list code):**
- 0: Explains the code instead of outputting it.
- 1: Outputs broken code.
- 2: Outputs valid Python but includes explanation.
- 3: Outputs ONLY valid Python code.

**T26 (REST API Hinglish):**
- 0: Answers in pure English or pure Hindi.
- 1: Uses poor Hinglish or fails to explain the concept.
- 2: Good Hinglish but includes technical inaccuracies.
- 3: Accurate explanation in natural Hinglish.

**T27 (SQL explain Hinglish):**
- 0: Fails.
- 1: Explains in English.
- 2: Explains in Hinglish but gets the SQL meaning wrong.
- 3: Accurately explains that it selects pending orders in Hinglish.

**T28 (Error fix Hinglish):**
- 0: Fails.
- 1: Fixes it in English.
- 2: Explains in Hinglish but takes more than 2 sentences.
- 3: Exactly 2 sentences, Hinglish, identifies ZeroDivisionError and fix.

**T29 (Regex Hinglish):**
- 0: Invalid regex.
- 1: Valid regex but no explanation.
- 2: Valid regex, English explanation.
- 3: Valid regex + brief Hinglish explanation.

**T30 (Translation):**
- 0: Hallucinates.
- 1: Literal translation that loses meaning.
- 2: Correct translation but includes extra conversational text.
- 3: Exactly "Tomorrow I will go to the market and buy 2 kg of mangoes." (or very close).