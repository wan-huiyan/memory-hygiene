---
name: checkout-flow
description: The path an order takes from basket to dispatch
metadata:
  type: reference
---

This is the reference walk-through of checkout. Read it before changing any step.

## Basket

- Shoppers can add items without an account.
- The basket page shows each line, its quantity, the line total and the basket total.
- Changing a quantity updates the totals on the same page.
- Removing the last line shows the empty basket page with a link back to the shop.

## Details

- Guest checkout is the default. Creating an account is offered after the order, never required before it.
- The email address is asked for first, on its own.
- A signed-in customer sees their saved details filled in and can edit them.

## Delivery

- The delivery address is collected before the delivery option.
- The options are standard delivery and collect from the workshop.
- Choosing collection adds no delivery charge and shows the collection hours.
- The delivery charge is added to the total as soon as standard delivery is picked.
- A gift message is optional and is printed on the packing slip only.

## Payment

- Card details are typed into the payment provider's own form; the shop never sees or stores them.
- Stock is held for 30 minutes from the moment the shopper reaches the payment step.
- If the hold runs out, the stock goes back on sale and the basket is kept as it was.
- A declined card returns the shopper to the payment step with the basket intact.
- The page the provider sends the shopper back to is only a waiting page. It does not mark anything as paid.
- The order moves to Paid when the provider's webhook arrives and its signature checks out.

## Order states

| State | Meaning | Who moves it on |
|---|---|---|
| Awaiting payment | Reached the payment step | the provider's webhook |
| Paid | Money confirmed | staff, when packing |
| Packed | Boxed and labelled | staff, on handover |
| Dispatched | With the courier | nobody; final |
| Collected | Picked up at the workshop | nobody; final |
| Cancelled | Stopped by staff in the admin, before dispatch | nobody; final |

A collection order goes from Packed to Collected and never passes through Dispatched.

## When changing checkout

- Walk the whole path as a guest and as a signed-in customer.
- Try both delivery options.
- Try one successful card and one declined card using the provider's test cards.
