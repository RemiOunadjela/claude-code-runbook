# How I ship with AI coding agents

This is the runbook I actually use, not a tutorial I bookmarked. It also ships one real workflow you can clone and run: `cv-kit/`, a spec-driven document generator with a hard guardrail and a verify loop.

**The short version:** I treat the agent like a fast junior who has read everything and remembers nothing. So I don't prompt it, I hand it a spec, a guardrail it cannot override, and a deterministic check that tells us both when the work is actually done. Then I let sub-agents fan out on the parts that are search, not judgment.

## The setup

- **Primary agent:** Claude Code, in the terminal. No IDE-centric flow. The repo is the interface, git is the undo button.
- **Second opinion:** OpenAI Codex CLI as an adversary, not a co-author. I ask it to break the thing Claude just built, or to review a diff cold. Two models disagreeing surfaces more than one model agreeing with itself.
- **Browser agent:** a headless browser the agent drives directly for QA (open the page, walk the flow, screenshot before and after). Bugs get filed with evidence, not vibes.
- **Context routing:** a `CLAUDE.md` at the root and inside each subtree. The agent reads the one nearest the files it is touching. That is how it knows the rules for this folder without me repeating them.
- **Skills as specs:** reusable workflows live as skills (a folder plus a markdown playbook), so "tailor my CV" or "review this PR" runs the same steps every time instead of a fresh improvised prompt.
- **File-based memory:** durable facts live in plain markdown the agent reads at the start of a session. Not a vector database. Files I can also read and edit.
- **Headless on a schedule:** a cron job runs the agent headless to keep a file-based knowledge base current (pull sources, enrich, commit). The boring maintenance happens while I sleep.

## The six patterns that do the work

1. **Spec before prompt.** A one-shot prompt gets a one-shot answer. A spec (a checklist the agent follows) gets the same quality on run 20 as on run 1. `cv-kit/INSTRUCTIONS.md` is a real one.
2. **A guardrail the model cannot override.** For the CV kit that is `skills_truth.md`: a hard list of what I can and cannot claim. The spec says, in writing, "this file overrides the JD." So when a job asks for a skill I do not have, the agent reports a gap instead of inventing one. The guardrail matters more than the prompt.
3. **A deterministic verify loop.** The agent's opinion that the work is done is worth little. A script that returns pass or fail is worth a lot. `render.py` renders the CV to PDF and shrinks it until it fits one page, or it fails loudly and tells the agent to cut content. Same idea as tests for code: the loop closes the task, not the vibe.
4. **Sub-agents for fan-out, not for judgment.** When the work is "read 60 things and bring back the 4 that matter," I spin up parallel sub-agents and keep only their conclusions, not the raw dumps. Search fans out. Decisions stay with me.
5. **Two models, adversarially.** Build with one, break with the other. The Codex pass catches the plausible-but-wrong output that a single model waves through.
6. **Everything is a file in git.** The knowledge base, the specs, the guardrails, the memory. If the agent goes sideways I can read exactly what it saw and `git diff` exactly what it changed.

## The worked example: `cv-kit/`

A spec-driven workflow that tailors a one-page CV to a specific job, honestly. It is small on purpose: markdown and one script.

- `INSTRUCTIONS.md` - the spec the agent follows: read the JD, mine real evidence, build a hit/partial/gap table, write, render, report.
- `skills_truth.example.md` - the guardrail (SAFE to claim / NEVER claim). Copy to `skills_truth.md` and fill in your own truth.
- `master_cv.example.html` - the honest full superset you tailor down from. Copy to `master_cv.html`.
- `sources.example.md` - where your deeper evidence lives, so the agent pulls real numbers instead of generic phrasing. Copy to `sources.md`.
- `render.py` / `render.sh` - the verify loop: HTML to a one-page PDF, auto-shrinking from scale 1.00 down to a readable floor of 0.85, or it fails and tells you to trim.
- `style.css` - the layout plus the one-page auto-fit knob.

Run it:

```bash
# one-time: copy the examples to their real names, then fill in your own content
cp cv-kit/skills_truth.example.md cv-kit/skills_truth.md
cp cv-kit/master_cv.example.html cv-kit/master_cv.html
cp cv-kit/sources.example.md    cv-kit/sources.md

# per job: drop the posting in a role folder
mkdir -p cv-kit/acme-role && pbpaste > cv-kit/acme-role/jd.md
# then, in Claude Code: "tailor my CV for cv-kit/acme-role using cv-kit/INSTRUCTIONS.md"

# render and verify one page (needs Chrome + uv)
./cv-kit/render.sh cv-kit/acme-role
```

The point is not the CV. The point is the shape: **spec, plus a guardrail it cannot override, plus a verify loop, plus a report of what did not fit.** That shape ports to almost any "produce a correct artifact from messy inputs" task.

## What this is not

- Not a framework. Nothing to install beyond Chrome and `uv` for the render step. It is markdown and one script.
- Not autonomous. The agent fans out and drafts, I make the calls. The guardrail exists precisely because I do not trust unsupervised generation on anything that gets checked against reality.
- Not finished. This is how I work today. It changes every few weeks as the tools change.

Note: parts of this repo were drafted by Claude Code and checked by me. That is the whole idea.
