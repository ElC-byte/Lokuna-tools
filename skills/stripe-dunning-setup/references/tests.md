# Ten tests for a Stripe sandbox

Use a sandbox with a [test clock](https://docs.stripe.com/billing/testing/test-clocks), so weeks pass in minutes, and Stripe's [test cards](https://docs.stripe.com/testing). Write the business's answer in the brackets **before** you run a test.

| # | Do this | Stripe should show | The app should | The customer should get |
| --- | --- | --- | --- | --- |
| 1 | Renewal fails, and the retry works | Invoice paid, subscription `active` | Never lock them out | [first notice], then nothing |
| 2 | Renewal fails until the last retry | [canceled / unpaid / past_due] | [close access on the promised date] | [each email, once] |
| 3 | New card saved while an invoice is open | The open invoice gets paid with the **new** card | Clear the warning | A receipt, no reminder |
| 4 | Payment needs 3D Secure | Invoice `open` until they confirm | Say that the bank needs them | A link to confirm |
| 5 | Cancels while past due | [open invoice void or still owed] | [end date] | A cancellation notice. No more reminders. |
| 6 | The same webhook arrives twice | One record | No second email or credit | One email |
| 7 | `invoice.paid` arrives before `payment_failed` | Paid | Stay open | Nothing about a failure |
| 8 | Expired card on the first try | A decline code, no blind retries | Ask for a new card at once | Text that fits an expired card |
| 9 | Yearly plan fails | The longer retry period, if you set one | [longer grace period] | A personal note, if that's the plan |
| 10 | Paid by hand or marked paid outside Stripe | Invoice paid | Restore access | No more reminders |

For each one, write what happened, a link to the event, and pass or fail. When one fails, fix it and run 1, 2 and 3 again as well, because retries, access and emails affect each other.

Test 3 fails most often. If the card is saved on the customer while the subscription has its own default, Stripe keeps charging the old one.
