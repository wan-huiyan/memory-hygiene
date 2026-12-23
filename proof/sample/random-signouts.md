---
name: random-signouts
description: Customers being signed out part way through a visit
metadata:
  type: project
---

People were getting signed out in the middle of browsing. The session store was running short of memory and throwing away live sessions to make room.

**How to apply:** if someone reports this again, start with the session store.
