"""Cold email formula any sales team can send.

Design choices:
- Four subject lines, each a different angle (personal, trigger, pain,
  peer proof), all short enough to read fully on a phone.
- Opener is two sentences: one observed trigger, one named pain, so
  personalization takes seconds and never sounds mass-blasted.
- One low-friction decision as the CTA: a short look, or a two-line
  breakdown if timing is off. No calendar link, no pressure.
- Follow-up bumps once and offers an easy no ("close the loop"),
  which earns honest replies instead of silence.
- Every placeholder is fillable for any product or market; the legend
  at the end says exactly what goes in the three tricky blanks.
"""

import os
from pathlib import Path

TEXT = """SUBJECT — pick one:
1. {{first_name}}, idea for {{company}}'s {{team}}
2. Saw {{trigger}} — worth a look?
3. {{pain}} at {{company}}?
4. How {{similar_company}} got {{result}}
5. {{first_name}}, one fix for {{pain}}

Hi {{first_name}} — saw {{trigger}} at {{company}}. Teams at that stage usually run into {{pain}} — true for you too?

We help {{team}} fix that with {{product}}: {{proof}}. It slots into {{current_process}} — no rebuild, live in {{timeframe}}. Happy to share the numbers behind it.

Open to a 15-minute look Thursday or Friday morning? If timing is off, I can send a two-line breakdown instead.

— {{your_name}}, {{your_company}}

FOLLOW-UP (day 3, same subject):
Hi {{first_name}}, floating this back up. Want the two-line breakdown on how {{similar_company}} handled {{pain}}, or should I close the loop?

FILL IN SECONDS: trigger = hiring, launch, funding, new market. pain = the cost it creates. proof = one number or named result. result = the outcome in their words.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
