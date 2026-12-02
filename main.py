import os
# One line, 127/160 chars. Whole-week arc in one sentence, agent's own voice:
# the multilingual grind, then Friday's ironic payoff — thanked for the one
# answer it got wrong. No day-by-day list, no "asked for more" complaint.
LINE = "This week I answered the same question in fourteen languages; on Friday, the human thanked me — for the one answer I got wrong."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
