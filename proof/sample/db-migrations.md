---
name: db-migrations
description: How schema changes reach the live database
metadata:
  type: project
---

The release pipeline applies pending database migrations by itself as part of each release. Do not run them by hand against the live database.
