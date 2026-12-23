---
name: going-live
description: Getting a change onto the live site
metadata:
  type: reference
---

Nothing goes live from a feature branch. Once a change is on main, make a release tag there and push it; the pipeline deploys whatever the tag points at. Finish by putting a test order through the live shop.
