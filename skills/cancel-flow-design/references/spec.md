# What the system does on every path

Fill this in with the business's rules. An empty box is a decision nobody has made yet.

| Path | They read | Billing | Access | Email | Event |
| --- | --- | --- | --- | --- | --- |
| Cancels, monthly | "You can use it until March 14" | Ends at the end of the period | Until that date | Confirmation, now | `cancel_completed` |
| Cancels, yearly | The end date, and whether money comes back | Doesn't renew. Refund? | | Confirmation, now | `cancel_completed` |
| Accepts a pause | When charges restart | Paused, with a restart date | Yes, no or read-only? | Pause confirmation, and a reminder | `offer_accepted` |
| Accepts a smaller plan | New price and first date | Changes now, or at renewal? | Limits apply when? | Plan change | `offer_accepted` |
| Accepts a discount | Price, length, price after | Coupon with an end | No change | Offer confirmation, and a reminder | `offer_accepted` |
| Closes the window halfway | Nothing | No change | No change | None | `cancel_abandoned` |
| Goes back after cancelling | "Your plan continues" | Cancellation removed | No change | Confirmation | `cancel_undone` |
| Payment already overdue | What happens to the open invoice | Void or still owed? | | Dunning stops | `cancel_completed` |
| In a trial | "You won't be charged" | Ends at the trial's end | Until then | Confirmation | `cancel_completed` |
| Not the owner | Who can cancel | No change | No change | None | `cancel_not_allowed` |

Record with each event: reason, offer shown, offer accepted, plan, tenure and flow version. Leave out names and free text, unless the user has decided who may read it.

## Twelve checks before it goes live

1. The date on the confirm screen, in the email and in billing is the same, also for a customer in another time zone.
2. Pressing the last button twice makes one cancellation and one email.
3. If billing doesn't answer, the customer sees an error and a way to reach you. It never says "cancelled".
4. Going back doesn't lose the reason or repeat the offer.
5. Declining an offer leads straight to the confirm screen.
6. Someone who accepted the offer recently isn't shown it again.
7. A discount ends when the text says it does.
8. Skipping the question works, and is recorded as skipped.
9. It works with a keyboard only, and focus moves to each new screen.
10. It works at 390 px wide, with every button visible.
11. After cancelling, no "your payment failed" or "your trial is ending" email goes out.
12. The team can turn off an offer without a release.
