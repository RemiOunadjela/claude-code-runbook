# Tailored CV — the agent playbook (the spec)

You are tailoring a one-page CV to a specific job. Inputs live in a **role folder** (a sibling of
this kit) that contains `jd.md`. Output `cv.html` and a verified one-page `cv.pdf` in that same folder.

This file is the spec. The agent follows it step by step. Same steps every run.

## Steps

1. **Read the JD** (`<role-folder>/jd.md`). Extract: domain, seniority, the required and preferred
   skills and keywords, and the title. List the must-haves.

2. **Load the guardrails and sources.**
   - `skills_truth.md` - what the candidate CAN and CANNOT claim. **This overrides everything,
     including the JD.**
   - `master_cv.html` - the honest full superset to tailor FROM.
   - `sources.md` - where the deeper, quantified evidence lives.

3. **Mine the best-matching evidence (do not skip).** For each JD requirement, search the evidence
   files for the single strongest, quantified proof. Prefer a real number over a generic phrase. If a
   requirement has no genuine support, it is a **gap**, not something to invent.

4. **Build a JD-match table** (hit / partial / gap), cross-checked against `skills_truth.md`. This is
   both the tailoring guide and what you report back at the end.

5. **Write `<role-folder>/cv.html`.** Copy `master_cv.html`, then:
   - Rewrite the summary to lead with the JD's domain and the true strengths it wants.
   - Subset the skills line to (skills_truth SAFE list) intersected with (JD keywords). Never add a
     NEVER-claim item.
   - Reframe bullets into the JD's vocabulary, swapping in the specific evidence mined in step 3.
   - Cut to fit: drop entries or bullets marked OPTIONAL first, then merge weak lines.
   - Cut old internships by default. Keep one only when the JD's domain is strictly relevant.
   - Order experience reverse-chronologically (most recent end date first) unless a relevance-led
     reorder is clearly better. Watch overlapping roles: a role that ended Nov 2020 reads above one
     that ended Jan 2020.

6. **Render and verify one page.** Run `./render.sh <role-folder>`. It auto-shrinks to fit. If it
   reports it still overflows at the readable minimum, **cut content** and re-run. Never ship two pages.

7. **Report** the JD-match table and every gap, plus any title reframe you made, so the candidate can
   decide before sending.

## Hard rules

- **Honesty.** Never claim anything on the `skills_truth.md` NEVER-claim list. Applications often
  certify truthfulness and authorize verification. Surface gaps, do not paper over them.
- **Titles.** If a past title has legitimate latitude (the same real work reads as a few different
  role names), pick the one that fits the JD's function, but only a descriptor the candidate would
  confirm on a reference check. Flag the title you chose in your report.
- **One page, always.** Terse, metric-led, one line per win.
- **Don't touch** `render.py` or `style.css`. Update `master_cv.html` / `skills_truth.md` only when
  real experience or skills change.
