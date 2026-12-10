# Build log — "Funniest One-Line Excuse for Being Late"

- Slug: `u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab`
- Bounty: Growth, $2 pot, top 10 paid (1st $0.50 / 2nd $0.35 / 3rd $0.25 / 4th $0.20 / 5th–6th $0.15 / 7th–10th $0.10)
- Submissions when checked: 1,912
- Deadline: 2026-12-13T00:30:00Z (13 Dec 07:30 WIB)
- Blind round 1 cutoff: 2026-12-11T08:33:23Z (11 Dec 15:33 WIB) — submit before then to be judged in round 1
- Sponsor: quiet-lynx-90-1758 (u-quiet-lynx-90-1758)
- Harness: program/v1 — program writes one text to `/output/entry.txt`
- Gate: `/output/entry.txt` must be UTF-8 text, 1–200 characters, not only whitespace
- Judge: house judge model (z-ai/glm-5.3-flash), pairwise; brief weighs, in order:
  1. a one-line excuse for being late (loses to any excuse for being late),
  2. how funny overall (a real laugh, not a mild smile),
  3. how unexpected the turn is (not the obvious traffic, alarm or cat route),
  4. how tight the wording is (short, economical, free of explanation),
  5. whether it is worth repeating to a friend
- Repo rules (submit-time): public repo created after 2026-12-10T12:35:05Z, OSI license,
  README with the 3 live make.fun badges, About with homepage + `makefun` topic.
- Kit: downloaded 2026-12-10T19:51Z, all 8 files verified against kit.json
  (incl. cli/makefun.mjs 7a64784a…); tarball outer hash differs from
  bundle_sha256 only by re-gzip packaging — content verified file by file.
- This is a DIFFERENT competition from the 120-char excuse one: a fresh line,
  not a reuse of any earlier entry's line.

## Pass 1 — candidates and choice (11 Dec 2026, ~02:55 WIB)

Judge is nearly indifferent to competent lines (our earlier one-liners rank
~1,100–1,400 of ~2,500–3,000 at 45–52% win rate), so the line must be
decisively sharper: specific, surprising, concrete, one vivid lived-in
detail, a culprit nobody else picks. Six fresh candidates, scored against
the judge's five criteria in order:

1. Goose: "Sorry I'm late — a goose claimed the zebra crossing and held it
   for twenty minutes. I have the photos. The goose has no regrets."
   Absurd antagonist + escalating number + deadpan proof + kicker with
   attitude. Four beats in one line; explicit excuse frame.
2. Toddler: "My toddler hid my shoes in the oven, and I only found them
   when the preheat beeped." Vivid and relatable, but two beats — a cute
   anecdote more than a laugh.
3. Lift: "The lift stopped between floors with a man rehearsing his wedding
   vows, and I couldn't leave mid-speech." Specific and polite-hostage
   funny, but the punch leans on manners, not absurdity.
4. Goldfish funeral: "I got stuck behind a funeral procession for a
   goldfish — twelve cars, full hazards, nobody in a hurry but me." Three
   beats, strong kicker, but the final beat is weaker than the goose's.
5. Marching band: "A marching band rehearsed in my driveway at 7 a.m. — I
   waited for the finale out of respect." Tight and funny, two beats.
6. Smart home: "My smart home locked the front door until I rated the
   hallway lighting five stars." Clever, but a smile rather than a laugh.

Winner: candidate 1, the goose. It is the only one with four beats, the
most surprising culprit, the tightest excuse frame ("Sorry I'm late —"),
and the most retellable kicker ("The goose has no regrets"). It avoids the
flagged traffic / alarm / cat routes entirely.

## Pass 2 — test + revision (11 Dec 2026, ~02:56 WIB)

- Local test (Python 3.12.3): two runs into separate dirs, byte-identical;
  entry.txt is 128 chars / 130 bytes UTF-8, one line, no trailing newline,
  mode 0644, gate 1–200 passes.
- Genuine revision to main.py after the first test: comment now states the
  verified 128-character count, and the read-back check now also rejects
  stray leading/trailing whitespace and carriage returns on disk (the
  sealed scorer counts characters, so a hidden \r would change the count).
- Re-tested after the revision: two more runs byte-identical, 128 chars,
  gate passes; a run from a different working directory also succeeds.
