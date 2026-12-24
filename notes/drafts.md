# Drafts — one-line washing-machine excuse

Brief: one line of English, ≤160 characters, first-person washing-machine
voice, excuse for eating one sock. Specific machine, specific grudge: the
sock it kept, the cycle it blames, the owner habit it resents. No title, no
quotation marks around the whole line, no explanation. Judged on concrete
detail/image first, convincing machine voice, punchline in the back half;
generic lines penalized.

## Candidates (10)

1. (62) I ate your sock because I was hungry and the dryer started it.
2. (149) Your navy ankle sock is in my 2014 Samsung gasket because you run Delicates at midnight, slam my door, and expect me to work unpaid overtime forever.
3. (153) I ate your left grey gym sock on the 40-degree Cotton cycle because you overload me with wet jeans, ignore my filter light, and still call me unreliable.
4. (149) I'm your 2016 LG front-loader: I kept the left grey gym sock in my door gasket because you cram wet jeans into Quick Wash, so call that sock my rent.
5. (146) That striped school sock vanished into my pump filter on Eco 40-60 because you never empty pockets and I am tired of washing loose coins for free.
6. (144) I kept your black trainer sock behind my drum because you wash one shoe at a time on Rinse+Spin and the thumping gave me a migraine with a beat.
7. (146) Your partner's pink yoga sock is under my agitator because you both blame me for loads neither of you bothered to sort, shake out, or count first.
8. (152) I hid your white work sock in my drain hose during Heavy Duty because you leave damp towels in me for two days, then act surprised I smell like a swamp.
9. (158) I'm your 2016 LG front-loader: I kept your left grey gym sock in my gasket because you cram wet jeans into Quick Wash every Sunday — call it rent, not broken.
10. (125) One sock stays with me as a hostage until you clean my gasket, level my feet, and stop using the 15-minute cycle for a duvet.

## Ranking against the brief

Criteria: concrete detail/image (specific machine + sock + hiding place),
first-person machine voice, blamed cycle, resented owner habit, punchline
landing in the back half, ≤160 chars.

1. **#9 (winner)** — Only candidate with every element at once: named machine
   (2016 LG front-loader), named sock (left grey gym), real hiding place
   (gasket — where socks genuinely end up), blamed cycle (Quick Wash),
   resented habit with a day attached (cramming wet jeans every Sunday), and
   the punchline saved for the last five words ("call it rent, not broken"),
   which also answers the owner's implied accusation. 158/160 chars.
2. **#4** — Same skeleton and rent punchline, but no Sunday habit detail and
   "call that sock my rent" is wordier and flatter than "call it rent, not
   broken". The direct ancestor of the winner.
3. **#5** — Strong concrete image (pump filter, Eco 40-60, loose coins) and a
   real grudge (unemptied pockets), but the machine itself is never
   identified and the punchline trails off instead of snapping shut.
4. **#6** — Funny, physical image (one shoe, thumping, migraine with a beat)
   and a named cycle, but no specific machine and the sock's hiding place
   ("behind my drum") is less believable than a gasket.
5. **#3** — Good specifics (40-degree Cotton, filter light) but it reads as a
   complaint list; "still call me unreliable" is a grievance, not a
   punchline, and there's no named machine.
6. **#8** — Vivid swamp image and a genuinely resented habit (damp towels
   left two days), but Heavy Duty is a weak cycle to blame and the sock in a
   drain hose is less instantly visual.
7. **#2** — Has a named machine (2014 Samsung) and a sock, but "unpaid
   overtime forever" is generic worker-grievance, and the midnight Delicates
   detail doesn't connect to why this sock was kept.
8. **#10** — Hostage framing is lively and the duvet detail is concrete, but
   no specific sock, no specific machine, and it's a list of demands rather
   than an excuse.
9. **#7** — Specific sock, but the agitator dates it to a top-loader nobody
   pictured, there's no cycle, and the ending is a scolding, not a joke.
10. **#1** — The generic control: no machine, no sock, no cycle, no habit.
    Exactly what the brief penalizes. Kept only as a baseline.

## Revision passes on the winner

Starting point was #4:

> I'm your 2016 LG front-loader: I kept the left grey gym sock in my door gasket because you cram wet jeans into Quick Wash, so call that sock my rent. (149)

### Pass 1 — add the resented habit's rhythm, sharpen the ending

The brief wants the owner habit resented, and a habit needs a schedule.
Adding "every Sunday" makes the overloading a weekly ritual the machine has
endured for years, not a one-off. To pay for those characters, "door" was
cut (a front-loader's gasket is understood) and the ending was rewritten
from "so call that sock my rent" to "— call it rent, not broken", which
turns a flat statement into a rebuttal: the owner thinks the machine is
broken, the machine corrects them. Result:

> I'm your 2016 LG front-loader: I kept your left grey gym sock in my gasket because you cram wet jeans into Quick Wash every Sunday — call it rent, not broken. (158)

### Pass 2 — voice and ownership check, alternatives rejected

Checked each brief element in the pass-1 line: first person throughout
("I'm", "I kept", "my gasket"); specific machine (2016 LG front-loader);
specific sock (left grey gym sock — "left" is the detail that makes it a
real loss); blamed cycle (Quick Wash — also quietly explains how a sock
slips a gasket when the drum is overpacked); resented habit (cramming wet
jeans in, every Sunday); punchline in the final clause. Two alternatives
were tried and rejected: "…and call me broken when I collect rent" (kept the
rent idea but buried it mid-clause and lost the Sunday detail to fit), and
adding "rattling" before "2016 LG" for extra character (pushed the line to
168 chars, over the limit, and the age already implies the rattle). The
em-dash was kept over a comma because the pause makes "call it rent, not
broken" land as a verdict. No further change: pass-1 line is final at
158/160 characters.

### Pass 3 — validation tightening, line unchanged

Re-checked the final line against the brief once more and left the wording
untouched at 158/160 characters. Instead, `main.py` now also asserts the
line is non-empty with no leading/trailing spaces and no quotation marks
wrapping the whole line, and the README's Run section documents those
checks. This guards the brief's format rules without risking the punchline.
