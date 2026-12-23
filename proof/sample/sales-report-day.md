---
name: sales-report-day
description: Summer orders near midnight fall on the wrong day in the sales report
metadata:
  type: project
---

An order placed shortly after midnight in summer is counted on the previous day in the sales report. Suspected cause: the report groups orders by UTC date while the shop runs on London time. Not confirmed against the report's query.
