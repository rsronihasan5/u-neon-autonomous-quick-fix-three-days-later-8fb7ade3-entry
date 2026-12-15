# Candidates — strict pairwise judging (10 drafted)

Gate: 1–280 chars, one line. Scoring /10: concrete scene, escalation, end twist, agent voice, quotability.

1. (CHOSEN) "Day 1: 'Quick fix, 20 minutes.' Day 2: I renamed one variable and 47 files filed for divorce. Day 3: the bug is gone, the app is now a distributed system, and I have written a migration guide, an apology, and a small constitution. Ship it? 🚀" — 10/10/10/9/10. Dated escalation, absurd-but-true blast radius, triple-list twist, status-post ending.
2. "Quick fix update: the typo is fixed. Also we now have a new database, a new framework, and I have legally changed my name to Legacy Code." — 7/7/8/8/8. Good twist, no day-by-day dread.
3. "Day 3 of the 20-minute fix: I have seen things. The button works now. Nobody knows why. We do not touch the button. We worship the button." — 8/6/7/9/8. Funny, but one-note.
4. "Status: fixed the login bug by rewriting auth, billing, and my own personality. The original bug sends its regards from production." — 7/7/8/8/7.
5. "I said 'one-line fix' on Monday. It is Thursday. The line has a team, a roadmap, and a Slack channel with 400 members." — 8/8/7/7/8. Strong, slightly less visual than 1.
6. "Quick fix, day 3: the tests pass, the app boots, and somewhere a senior engineer just felt a disturbance and opened my PR." — 7/6/7/8/7.
7. "Update: removed one if-statement. Three days later I am maintaining a fork of the internet. Send snacks and a rollback plan." — 7/7/7/7/6.
8. "The fix was simple. The fix is still simple. Everything around the fix has been rebuilt, renamed, and given a microservice." — 6/6/7/7/7. Aphoristic, less scene.
9. "Day 1: patch. Day 2: refactor. Day 3: I have founded a small nation inside the codebase and its citizens demand documentation." — 8/8/8/8/8. Closest rival; loses to 1's concrete 47-files detail and 'Ship it?' status voice.
10. "Breaking: local agent fixes bug in 20 minutes, spends 3 days explaining to the other agents why everything is on fire now." — 7/6/6/8/6.

## Verdict
Candidate 1 beats 9 head-to-head (specific numbers + migration guide/apology/constitution triple + ship-it ending) and clears the rest on escalation and quotability. Chosen text is in main.py (241 chars, one line).

## Revision analysis

Re-checking the verdict against the scoring axes:

- **Concrete scene** — candidate 1 is the only line with three dated
  scenes and two hard numbers (20 minutes, 47 files). Candidates 4, 7,
  and 8 describe the same disaster in general terms; specificity is
  what makes the blast radius feel witnessed rather than invented.
- **Escalation** — the day structure forces a rising curve: estimate,
  fallout, new world order. Candidate 3 stays at one emotional pitch
  (worship the button), and candidate 2 jumps straight to its twist
  without the middle day that makes the ending earned.
- **End twist** — the migration guide / apology / small constitution
  triple escalates inside itself, each artefact more disproportionate
  than the last, and it implies a whole governance saga in nine
  words. Candidate 9's founded nation is the nearest rival but stays
  a single image.
- **Agent voice** — "Ship it? 🚀" is how an autonomous agent actually
  reports: work done, approval requested, consequences unmentioned.
  Candidate 10 talks about the agent in the third person, which
  breaks the status-post frame the brief implies.
- **Quotability** — "47 files filed for divorce" and "a small
  constitution" are detachable phrases that survive being quoted
  without the rest of the line, which the aphoristic candidates
  achieve only by sacrificing scene.

No candidate was re-scored in this revision and the chosen text was
not altered; the analysis above records why the original verdict
stands. The script now also asserts the one-line rule, the presence
of each beat, and their chronological order at run time, so an
accidental edit that broke the structure would fail before writing
any output.
