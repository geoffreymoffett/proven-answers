// The same three functions, corrected. Amounts are in pence.

export function splitBill(total, people) {
  const each = Math.floor(total / people);
  const extra = total % people;
  return Array.from({ length: people }, (_, i) => (i < extra ? each + 1 : each));
}

export function applyDiscounts(price, codes) {
  const percent = Math.min(100, codes.reduce((sum, code) => sum + code, 0));
  return price - Math.floor((price * percent) / 100);
}

export function acceptBookings(requests) {
  const kept = [];
  for (const [start, end] of requests) {
    if (!kept.some(([s, e]) => start < e && s < end)) kept.push([start, end]);
  }
  return kept;
}
