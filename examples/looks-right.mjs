// Believable code with three mistakes in it. Amounts are in pence.

export function splitBill(total, people) {
  return Array(people).fill(Math.floor(total / people));
}

export function applyDiscounts(price, codes) {
  const percent = codes.reduce((sum, code) => sum + code, 0);
  return price - Math.floor((price * percent) / 100);
}

export function acceptBookings(requests) {
  const kept = [];
  for (const [start, end] of requests) {
    const clash = kept.some(([s, e]) => (start >= s && start < e) || (end > s && end <= e));
    if (!clash) kept.push([start, end]);
  }
  return kept;
}
