---
name: repeated-order-rows
description: The same order occasionally appears twice in the admin
metadata:
  type: project
---

Now and then one payment shows up as two order rows. Suspected cause: the payment provider sends its webhook again when our reply is slow. Not confirmed; nobody has caught it in the logs yet.
