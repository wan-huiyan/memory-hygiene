---
name: release-steps
description: How to release the shop
metadata:
  type: project
---

Release steps:

1. Merge the change into main.
2. Tag the commit on main and push the tag.
3. The pipeline builds from the tag and puts it live.
4. When it finishes, place a test order.
