from pathlib import Path

# Revised for economy and stakes: one specific everyday waste (fridge
# videos), then the consequence — everything essential lives in the phone.
ENTRY = (
    "I'm at 3%: you spent the rest watching strangers organise fridges, "
    "and now your ticket, bank, and way home are dying with me."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
