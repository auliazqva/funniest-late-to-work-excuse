#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Workshop -- 15 candidates, each scored 0-10 on humor / originality /
clarity. Stock late excuses (traffic, alarm, dog) are penalised hard
on originality unless twisted genuinely fresh. The winner must land
instantly on first read, be specific, carry exactly one joke with a
setup and a punchline, and be harmless enough to say to a manager:
ridiculous, yet just believable enough to get you off the hook.

  #  candidate (short form)                              H   O   C
  1  traffic was terrible this morning                   2   0   9  stock
  2  my alarm didn't go off                              2   0   9  stock
  3  my dog hid one shoe as a negotiation tactic         7   6   8  dog, twisted
  4  five alarms unionized, negotiated a later start     9   9   8  alarm, twisted
  5  traffic was fine, I was the traffic                 8   6  10  traffic, twisted
  6  cat asleep on my lap: legally a hostage situation   9   7   9
  7  neighbor asked how I was, I answered honestly       9   8  10
  8  left early, spent 20 min proving door was locked   8   7   9
  9  looked for my glasses while wearing them            7   6   9
 10  smartwatch congratulated my sleep, stayed for award 8   8   8
 11  waved back at nobody, had to relocate emotionally   8   7   8
 12  GPS 'faster route' toured everywhere I don't work   8   7   9
 13  shower playlist hit the good song, leaving was rude 7   7   9
 14  toddler called an emergency meeting about a sock    8   8   8
 15  keys exactly where I left them, last place I looked 7   6   9

Playoff (top four, head to head):
  - #5 is the tightest line here, but "I am the traffic" is a known
    phrase, so its originality ceiling is low and it paints no scene.
  - #4 has the freshest twist on a stock excuse, yet five alarms
    unionizing is pure absurdity: funny, but no manager believes a
    word of it, and the brief rewards ridiculous AND believable.
  - #6 is vivid and relatable, but the cat-on-lap detention is a
    well-worn meme; the hostage framing only partly refreshes it.
  - #7 beats them on balance: an everyday setup everyone recognises,
    a punchline that implies a whole oversharing monologue in one
    word ("honestly"), zero stock ingredients, and it is exactly
    the kind of sheepish confession a manager forgives with a laugh.

Revision pass on #7:
  - Draft 1: "my neighbor asked how I was, and I answered honestly"
    scored clarity 8: a reader can miss why honesty costs time.
  - Draft 2 adds the expected script it replaced -- instead of just
    saying "fine" -- which makes the detour obvious and lands the
    punchline on the final word. Clarity 8 -> 10, humor holds.
  - "Sorry I'm late:" up front frames it as an excuse actually
    delivered to a boss, not a caption about one.
  - US spelling "neighbor"; ASCII quotes; one sentence, one joke.
"""

import os

LINE = (
    "Sorry I'm late: my neighbor asked how I was, "
    'and I answered honestly instead of just saying "fine".'
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.endswith(".")
    assert LINE.count(".") == 1  # one sentence, one joke
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
