// Usage: node check.mjs path/to/your-code.mjs
// Your file exports any of: splitBill, applyDiscounts, acceptBookings.
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const answers = JSON.parse(readFileSync(new URL("./answers/answers.json", import.meta.url)));
const file = process.argv[2];
if (!file) {
  console.error("Usage: node check.mjs path/to/your-code.mjs");
  process.exit(2);
}
const code = await import(pathToFileURL(resolve(file)));

// Who pays the extra penny, and the order bookings are listed in, are up to you.
const sorted = (value) =>
  Array.isArray(value) ? value.map((item) => JSON.stringify(item)).sort() : value;
const same = (a, b) => JSON.stringify(sorted(a)) === JSON.stringify(sorted(b));

let wrong = 0;
let checked = 0;
for (const [name, cases] of Object.entries(answers)) {
  if (typeof code[name] !== "function") continue;
  console.log(name);
  for (const { why, input, answer } of cases) {
    checked += 1;
    let got;
    try {
      got = code[name](...structuredClone(input));
    } catch (error) {
      got = `error: ${error.message}`;
    }
    if (same(got, answer)) {
      console.log(`  ok     ${why}`);
    } else {
      wrong += 1;
      console.log(`  WRONG  ${why}`);
      console.log(`         input:    ${input.map((part) => JSON.stringify(part)).join(", ")}`);
      console.log(`         expected: ${JSON.stringify(answer)}`);
      console.log(`         got:      ${JSON.stringify(got)}`);
    }
  }
}
if (!checked) {
  console.error("Found none of: " + Object.keys(answers).join(", "));
  process.exit(2);
}
console.log(`\n${checked - wrong} of ${checked} right`);
process.exit(wrong ? 1 : 0);
