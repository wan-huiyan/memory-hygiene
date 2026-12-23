# Memory

Notes on the shop: storefront, admin and checkout.
One line per note. Open the file before relying on it.

## The shop

- Sells candles, soap and small home goods, sent from one workshop.
- Storefront and admin live in one codebase.

## Working with me

- [PR size](pr-size.md) — how I like changes cut up
- [Lessons](lessons.md) — grep this before starting a task
- Ask before anything that would email real customers.
- Say which parts you plan to touch before a large change.
- A screenshot helps me more than a description.

## Checkout and payments

- [Checkout flow](checkout-flow.md) — basket to dispatch, read before editing
- [Money](money-in-pence.md) — how amounts are represented
- [Sale errors](sale-checkout-errors.md) — spring sale error page
- [Repeated order rows](repeated-order-rows.md) — same order twice in admin
- [VAT rules](vat-rules.md) — which items are zero rated
- [Phone orders dip](phone-orders-dip.md) — the slow week in March

## Email

- [Order confirmation](email-order-confirmation.md) — sent on payment
- [Basket reminder](basket-reminder-twice.md) — went out twice
- [Dispatch notice](email-dispatch-notice.md) — sent when the parcel leaves

## Catalogue, photos, search

- [Catalogue](catalogue-size.md) — how much is in the shop
- [Photo uploads](photo-upload-limits.md) — what the admin will take
- [Search and sold out](search-sold-out.md) — sold-out items in results
- [SKU order](sku-sort-order.md) — sorting a list of product codes
- [Alt text](photo-alt-text.md) — how to write it

## Delivery

- [Delivery zones](shipping-zones.md) — where we post to

## Code and data

- Run the shop locally with `make dev`.
- Run the tests with `make test`.
- [Releasing](release-steps.md) — the steps
- [API dates](api-timestamps.md) — date and time fields
- [Migrations](db-migrations.md) — schema changes
- [shopkit](shopkit-version.md) — our helper package
- [Signed out](random-signouts.md) — sessions dropping
- [Sales report](sales-report-day.md) — midnight orders
- [Going live](going-live.md) — from main to the site

## Admin

- The admin is staff only and sits under the /admin route.
