"""Write the test cases twice: as JSON to use, and as AnTT theorems to check.

The answers worked out here are only proposals. `antt check` compares each one with
the proved definition, and refuses the whole file if any of them is wrong.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SPLIT = [
    (10000, 3, "Does not divide evenly"),
    (10000, 4, "Divides evenly"),
    (1, 2, "Fewer pennies than people"),
    (0, 3, "Nothing to pay"),
    (5, 1, "One person"),
    (9999, 10, "Nearly everyone pays the extra penny"),
    (2000, 7, "Several extra pennies"),
    (1999, 6, "A typical price"),
    (3, 3, "One penny each"),
    (12345678, 11, "A large bill"),
]

DISCOUNT = [
    (10000, [], "No codes"),
    (10000, [10], "One code"),
    (10000, [10, 20], "Two codes add together"),
    (10000, [50, 50], "Exactly free"),
    (10000, [50, 50, 10], "More than 100% must not go negative"),
    (999, [10], "The saving rounds down"),
    (1, [50], "Half a penny"),
    (0, [25], "Already free"),
    (1999, [100], "One code for 100%"),
    (4999, [33], "An awkward percentage"),
]

BOOKING = [
    ([], "No requests"),
    ([(10, 11)], "One request"),
    ([(10, 11), (11, 12)], "Back to back is allowed"),
    ([(10, 11), (10, 11)], "The same slot twice"),
    ([(10, 12), (11, 13)], "Starts during another"),
    ([(11, 13), (10, 12)], "Ends during another"),
    ([(9, 12), (10, 11)], "Inside another"),
    ([(10, 11), (9, 12)], "Completely covers another"),
    ([(9, 10), (11, 12), (10, 11)], "Fits exactly in the gap"),
    ([(9, 10), (9, 11), (10, 11)], "A refused request must not block a later one"),
]


def split(total, people):
    each, extra = divmod(total, people)
    return [each + 1] * extra + [each] * (people - extra)


def pay(price, codes):
    return price - price * min(sum(codes), 100) // 100


def book(requests):
    kept = []
    for start, end in requests:
        if all(end <= s or e <= start for s, e in kept):
            kept.append((start, end))
    return kept


def antt_list(items):
    return "(" + " ∷ ".join([*(str(item) for item in items), "[]"]) + ")"


def antt_slots(slots):
    return antt_list(f"record {{ start = {s}; end = {e} }}" for s, e in slots)


HEADER = """-- Written by tools/generate.py. Do not edit.
from answers.Booking use book
from answers.Discount use pay
from answers.Split use split
from std.List use [], ◌∷◌
from std.Path use refl, ◌≡◌
"""

theorems = [HEADER]
answers = {"splitBill": [], "applyDiscounts": [], "acceptBookings": []}


def add(name, theorem):
    theorems.append(f"pub {name} : {theorem}\n{name} = refl\n")


for number, (total, people, why) in enumerate(SPLIT, 1):
    result = split(total, people)
    add(f"split-{number}", f"split {total} {people} ≡ {antt_list(result)}")
    answers["splitBill"].append({"why": why, "input": [total, people], "answer": result})

for number, (price, codes, why) in enumerate(DISCOUNT, 1):
    result = pay(price, codes)
    add(f"discount-{number}", f"pay {price} {antt_list(codes)} ≡ {result}")
    answers["applyDiscounts"].append({"why": why, "input": [price, codes], "answer": result})

for number, (requests, why) in enumerate(BOOKING, 1):
    result = book(requests)
    # The proved version lists the newest booking first.
    add(f"booking-{number}", f"book {antt_slots(requests)} ≡ {antt_slots(result[::-1])}")
    answers["acceptBookings"].append({"why": why, "input": [requests], "answer": result})

(ROOT / "proofs/src/Cases.antt").write_text("\n".join(theorems), encoding="utf-8")
with open(ROOT / "answers/answers.json", "w", encoding="utf-8") as file:
    json.dump(answers, file, indent=2)
    file.write("\n")
print(sum(len(cases) for cases in answers.values()), "cases written")
