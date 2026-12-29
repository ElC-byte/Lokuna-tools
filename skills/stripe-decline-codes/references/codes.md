# Decline codes

Checked on December 29, 2026, against Stripe's lists of [decline codes](https://docs.stripe.com/declines/codes) and [network codes](https://docs.stripe.com/declines/network-codes). 63 codes: 50 from Stripe and 13 raw bank codes. The meaning of a bank code can vary by card network.

"Hard decline" means Stripe won't retry it automatically until there's a new payment method.

## Contents

- [Not enough money or over a limit](#not-enough-money-or-over-a-limit) (6)
- [The bank wants the customer to approve it](#the-bank-wants-the-customer-to-approve-it) (3)
- [The card has expired](#the-card-has-expired) (2)
- [Something was typed wrong](#something-was-typed-wrong) (10)
- [The bank said no without a clear reason](#the-bank-said-no-without-a-clear-reason) (15)
- [Don't tell the customer the reason](#dont-tell-the-customer-the-reason) (9)
- [A temporary problem](#a-temporary-problem) (6)
- [The card can't be used for this](#the-card-cant-be-used-for-this) (5)
- [A card reader or PIN problem](#a-card-reader-or-pin-problem) (4)
- [Something to check on your side](#something-to-check-on-your-side) (3)

## Not enough money or over a limit

- **Do next:** Give it a few days, and offer a way to pay with another card.
- **Retry?** Yes, but later. An immediate retry will usually fail for the same reason.
- **Tell the customer:** "Your payment didn't go through this time. Nothing has changed on your account. You can try again or use another card here: [payment link]"

| Code | Meaning |
| --- | --- |
| `insufficient_funds` | The card doesn't have enough money for this payment. |
| `card_velocity_exceeded` | The customer went over the balance, credit limit or amount limit on the card. |
| `withdrawal_count_limit_exceeded` | The customer went over the balance or credit limit on the card. |
| `51` (bank code) | Not enough money on the card. |
| `61` (bank code) | The payment is over the card's amount limit. |
| `65` (bank code) | The card was used more often than its limit allows. |

## The bank wants the customer to approve it

- **Do next:** Send the customer to a page where they can approve the payment with their bank.
- **Retry?** Not by itself. The customer has to approve it.
- **Tell the customer:** "Your bank would like you to approve this payment. It takes a moment, and you can do it here: [payment link]"

| Code | Meaning |
| --- | --- |
| `authentication_required` | The payment needs the customer's approval, such as 3D Secure. Hard decline. |
| `authentication_not_handled` | The customer tried to pay without the approval step, so the bank refused again. |
| `mobile_device_authentication_required` | The customer has to approve the payment on their phone. |

## The card has expired

- **Do next:** Ask for a new card or a new expiry date.
- **Retry?** No. The card has to be updated first.
- **Tell the customer:** "The card on your account has expired. You can add a new one here: [payment link]"

| Code | Meaning |
| --- | --- |
| `expired_card` | The card has expired. |
| `54` (bank code) | The card has expired. |

## Something was typed wrong

- **Do next:** Ask the customer to enter the card details again.
- **Retry?** Only after the details are corrected.
- **Tell the customer:** "Some of the card details didn't match. Could you enter them again here? [payment link]"

| Code | Meaning |
| --- | --- |
| `incorrect_cvc` | The security code is wrong. |
| `incorrect_number` | The card number is wrong. Hard decline. |
| `incorrect_zip` | The postal code is wrong. |
| `incorrect_address` | The billing address is wrong. |
| `invalid_cvc` | The security code is wrong. |
| `invalid_number` | The card number is wrong. |
| `invalid_expiry_month` | The expiry month is wrong. |
| `invalid_expiry_year` | The expiry year is wrong. |
| `14` (bank code) | The card number is invalid. |
| `82` (bank code) | The security code check failed. |

## The bank said no without a clear reason

- **Do next:** Ask the customer to call their bank, or to use another card. The bank usually keeps the reason to itself. If Stripe Radar blocked the payment, your Dashboard says so.
- **Retry?** One later retry can work. Repeating it many times won't.
- **Tell the customer:** "Your bank declined this payment and didn't tell us why. They can explain if you call the number on your card. You can also use another card here: [payment link]"

| Code | Meaning |
| --- | --- |
| `do_not_honor` | The bank refused the payment and gave no reason. |
| `generic_decline` | The bank refused without a reason, or Stripe Radar blocked the payment. |
| `transaction_not_allowed` | The bank refused the payment for an unknown reason. Hard decline. |
| `call_issuer` | The bank refused the payment for an unknown reason. |
| `no_action_taken` | The bank refused the payment for an unknown reason. |
| `not_permitted` | The payment isn't permitted. |
| `service_not_allowed` | The bank refused the payment for an unknown reason. |
| `security_violation` | The bank refused the payment for an unknown reason. |
| `stop_payment_order` | The bank refused the payment for an unknown reason. |
| `revocation_of_authorization` | The bank refused the payment for an unknown reason. Hard decline. |
| `revocation_of_all_authorizations` | The bank refused the payment for an unknown reason. Hard decline. |
| `do_not_try_again` | The bank refused for an unknown reason. Stripe marks this code as deprecated. |
| `invalid_account` | The card, or the account behind it, is invalid. |
| `new_account_information_available` | The card, or the account behind it, is invalid. |
| `05` (bank code) | Do not honor. The bank refused and gave no reason. |

## Don't tell the customer the reason

- **Do next:** Treat it as a general decline. The person in front of you may not be the cardholder.
- **Retry?** No. Ask for another card.
- **Tell the customer:** "Your payment didn't go through. You can use another card here: [payment link]"

| Code | Meaning |
| --- | --- |
| `lost_card` | The card was reported lost. Hard decline. |
| `stolen_card` | The card was reported stolen. Hard decline. |
| `fraudulent` | Stripe suspects the payment is fraudulent. |
| `pickup_card` | The card can't be used. It may have been reported lost or stolen. Hard decline. |
| `restricted_card` | The card can't be used. It may have been reported lost or stolen. |
| `merchant_blacklist` | The payment matches a value on your own Stripe block list. |
| `41` (bank code) | The card was reported lost. |
| `43` (bank code) | The card was reported stolen. |
| `59` (bank code) | The bank suspects fraud. |

## A temporary problem

- **Do next:** Try the payment again. If it keeps failing, the customer should call their bank.
- **Retry?** Yes. This one is worth retrying soon.
- **Tell the customer:** "There was a temporary problem with your payment. Could you try once more here? [payment link]"

| Code | Meaning |
| --- | --- |
| `processing_error` | Something went wrong while the card was being processed. |
| `issuer_not_available` | The bank couldn't be reached. |
| `try_again_later` | The bank refused for an unknown reason. Stripe marks this code as deprecated. |
| `reenter_transaction` | The bank couldn't process the payment, for an unknown reason. |
| `approve_with_id` | The payment couldn't be authorized. |
| `91` (bank code) | The bank or its network couldn't be reached. |

## The card can't be used for this

- **Do next:** Ask for another card, or ask the customer to check with their bank.
- **Retry?** No. The same card will give the same answer.
- **Tell the customer:** "This card can't be used for this payment. Another card should work, and you can add it here: [payment link]"

| Code | Meaning |
| --- | --- |
| `card_not_supported` | The card doesn't support this type of purchase. |
| `currency_not_supported` | The card doesn't support this currency. |
| `pin_try_exceeded` | The PIN was entered wrong too many times. |
| `57` (bank code) | The cardholder isn't allowed to make this kind of payment. |
| `62` (bank code) | The card isn't valid in this region or country. |

## A card reader or PIN problem

- **Do next:** Ask the customer to insert the card and enter the PIN, or to use another card.
- **Retry?** Yes, with the customer there.
- **Tell the customer:** "Could you insert your card and enter your PIN?"

| Code | Meaning |
| --- | --- |
| `incorrect_pin` | The PIN is wrong. |
| `invalid_pin` | The PIN is wrong. |
| `offline_pin_required` | The card needs a PIN. |
| `online_or_offline_pin_required` | The card needs a PIN. |

## Something to check on your side

- **Do next:** Look at the payment in your Stripe Dashboard before you contact the customer.
- **Retry?** Only after you've checked it.
- **Tell the customer:** nothing yet.

| Code | Meaning |
| --- | --- |
| `duplicate_transaction` | A payment with the same amount and card was made very recently. |
| `invalid_amount` | The amount is invalid, or higher than allowed. |
| `testmode_decline` | A Stripe test card was used. |
