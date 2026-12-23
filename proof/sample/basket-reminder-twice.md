---
name: basket-reminder-twice
description: Customers received the basket reminder email twice
metadata:
  type: project
---

Some customers got the "you left something behind" email twice. The cause was that both web servers were running the scheduler, so each one sent its own copy.

**How to apply:** treat the reminder job as something only one machine is allowed to run.
