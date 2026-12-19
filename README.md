# Proven Answers

**Find out in one minute whether your code gets money and bookings right.**

AI tools write this kind of code all the time, and it usually looks right. Proven Answers gives you 30 tricky questions to run it against. The answers were checked by the proof checker in [Rattle](https://github.com/anthropics/rattle), the research language Anthropic published in December 2026.

Your own code can be in any language. You don't need to install Rattle.

## What it catches

| Code | Looks right | What goes wrong |
|---|---|---|
| Splitting a bill | Divide the total, charge everyone the same | £100.00 between 3 people comes to £99.99 |
| Discount codes | Add up the percentages | 50% + 50% + 10% off £100.00 charges -£10.00 |
| Bookings | Refuse a start or end inside another booking | 9:00-12:00 is accepted over 10:00-11:00 |

## Use it

**With an AI coding tool.** Add [`answers/answers.json`](answers/answers.json) to your project, then paste this:

> Use answers.json to test my code. Match each group to the function in my project that does that job, and skip any group I don't have. Amounts are in pence. Write a test that runs every case, and show me each wrong answer in plain English. Don't change the answers to make a test pass. If my app follows a different rule on purpose, ask me.

**With JavaScript.** Export `splitBill`, `applyDiscounts` or `acceptBookings` from a file, then run:

```sh
node check.mjs path/to/your-code.mjs
```

**See it fail first.** This example contains all three mistakes:

```sh
node check.mjs examples/looks-right.mjs
```

```text
  WRONG  Completely covers another
         input:    [[10,11],[9,12]]
         expected: [[10,11]]
         got:      [[10,11],[9,12]]
```

## The rules behind the answers

Change your code only if you want these rules too.

- **Bills:** shares add up to the total, and differ by a penny at most. Who pays the extra penny is up to you.
- **Discounts:** percentages add together, up to 100%. The saving is rounded down to a whole penny.
- **Bookings:** first come, first served. Back-to-back bookings are fine. Each one is `[start, end]`.

## What Rattle does here

Rattle has two parts: a programming language, and a proof checker called AnTT. This project uses AnTT. The files in [`proofs/src`](proofs/src) define the three calculations and prove, for every whole-number input:

- **[Bills](proofs/src/Split.antt):** the shares add up, everyone gets one, and none differ by more than a penny, whenever there is at least one person.
- **[Discounts](proofs/src/Discount.antt):** the saving never exceeds the price, and 100% or more makes it free.
- **[Bookings](proofs/src/Booking.antt):** no moment is ever booked twice, and a request that overlaps nothing is accepted.

[`LostPenny.antt`](proofs/src/LostPenny.antt) proves that the obvious way to split a bill is wrong. [`Cases.antt`](proofs/src/Cases.antt) checks all 30 answers against the proved definitions.

To recheck everything on Linux, with [rustup](https://rustup.rs), Python 3 and a C compiler:

```sh
./check-proofs.sh
```

The first run downloads Rattle and builds AnTT, which can take 20 minutes or more and needs about 8 GB of memory. The proofs themselves take seconds.

## Limits

- **The proofs cover the definitions here, not your code.** Passing all 30 questions is good evidence, not a guarantee.
- It doesn't use Rattle's compiler, and there is no compiled Rattle program here.
- Rattle is an unaudited research preview with known gaps.
- Tax, currencies, time zones and simultaneous bookings aren't covered.

Built with AI assistance. Corrections and new questions are welcome. Not affiliated with or endorsed by Anthropic. Released under the [MIT License](LICENSE).
