---
name: sku-sort-order
description: Sorted SKU lists come out in a surprising order
metadata:
  type: project
---

When a list of SKUs is put through `sort`, SKU-10 comes out above SKU-9, because `sort` compares the lines as text, character by character.

Re-check: `printf 'SKU-9\nSKU-10\n' | sort | head -1` prints `SKU-10`.
