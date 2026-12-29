# Worked examples — vibe-coded-app-audit

## Example 1: a service-role key in the browser bundle

**Found by:** the outside scan, step 2, searching the served JavaScript for `sk_` and `service_role`.

**What was observed:** the bundle contained a backend service key, because it had been read through a public environment prefix (`NEXT_PUBLIC_...`). The key bypasses every row-level policy.

**Report shape:**

> **Critical — `lib/db.ts:3`, backend service key exposed in the client bundle.**
> The key bypasses row-level security. Anyone can extract it from the bundle and read, change or delete every row.
> Fix: rotate the key now; use the public anon key on the client; keep the service key in server-only code.

**Proof:** a request to the data API with that key and no user session returned rows belonging to other users. That is the difference between a suspicion and a finding.

## Example 2: price taken from the request body

**Found by:** the code audit, step 3, payment section.

```ts
// before: the amount comes from the client
const session = await payments.checkout.create({ line_items: [{ amount: body.amount }] });

// after: look the product up server-side and use its stored price id
const product = await db.products.findUnique({ where: { id: body.productId } });
const session = await payments.checkout.create({ line_items: [{ price: product.priceId }] });
```

**Impact to state in the report:** an attacker can pay any amount, including the smallest the processor allows. Severity 9.

## Example 3: an object-level authorisation hole

**Found by:** the proof test, step 4, with two accounts.

```bash
curl -s https://app.example.com/api/items/ITEM_OF_B -H "Cookie: session=A"
```

**Observed:** B's record returned in full to A. **Expected:** 403. **Fix:** check ownership in the query (`where: { id, ownerId: session.userId }`) rather than filtering after the fetch.

## Example 4: a clean scan that proves nothing

The outside scan passed every check. The code still allowed any signed-in user to read every row, because the database policy was "authenticated users may select". The report says: outside scan clean, code audit found a critical, and the clean scan is not evidence about access control.
