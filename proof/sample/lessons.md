# Lessons

Things to remember from working on the shop.

## Prices are integers
Store and add up money in pence. Format it as pounds at the very last step.

## Gift card codes stay out of logs
Mask all but the ending of a code in anything written to a log. See [gift card rules](gift-cards.md).

## Escape product descriptions
Treat description text as untrusted, including in the admin preview.

## Test keys on laptops
Local development uses the payment provider's test keys. Live keys never go on a laptop.

## Ask before rewording
Show me any change to customer-facing wording before making it.

## British English for shoppers
Customer-facing text uses British spelling: colour, favourite, post.

## Migrations before release
Before every release, run pending database migrations against the live database by hand. The pipeline does not apply them.

## Erasure requests
Do not delete customer rows. Replace the personal fields with blanks and keep the order history.

## Field errors
Show a form error beside the field it belongs to, as well as in the summary at the top.

## Quantity boxes
Refuse zero, negative numbers and fractions on the server, not only in the browser.

## Postcodes
Accept postcodes with or without the space and in either case; tidy them after input.

## One change per pull request
If a diff mixes a tidy-up with a fix, split it before asking for review.

## Secrets
Environment files are never committed. Add new variable names to the example file with empty values.

## Admin pages
Every new admin page gets its own permission check; hiding the menu link is not enough.

## Checkout errors are traceable
Include the order number in every error logged from checkout.

## Discount codes
Match codes without regard to upper or lower case, and trim spaces.

## API timestamps
The shop's JSON API returns timestamps as Unix seconds, as integers. Clients parse them as numbers.

## Hidden products
A product marked hidden must be left out of the sitemap, search and related items.

## Buttons
Use the shared button component. Do not add one-off button styles.

## Bug first, then fix
For a checkout bug, write a test that fails before touching the code.

## Made-up seed data
Seed customers use invented names and addresses at example.com.

## Outside scripts
Ask before adding any third-party script to a checkout page.

## Refunds
Issue refunds from the shop admin, not the provider's dashboard.

## Format before commit
Run `make format` before committing.

## Answering where-is questions
Give the file and line, then one sentence on what it does.
