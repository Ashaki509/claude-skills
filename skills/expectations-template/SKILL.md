---
name: expectations-template
description: Create and coach expectations or performance-review documents using the ExpectationsTemplate structure. Use when the user wants to set expectations, write a performance review, fill an expectation card, generate a graded objectives sheet, prepare for a review conversation, or complete a self-assessment. Supports both managers and individual contributors. Always asks clarifying questions first, then coaches the conversation and produces a filled Google Sheet.
---

# Expectations Template

Build a filled expectations / performance card as a native Google Sheet, modeled exactly on the user's existing **ExpectationsTemplate**. Simultaneously coach the user through the conversation so the content is specific, balanced, and usable.

## Core rules

1. **Always gather inputs first.** Never invent person details, objectives, bullets, grades, or narrative text. Ask clarifying questions in a short batch before writing or uploading anything.
2. **Support both roles.** Detect (or ask) whether the user is a manager writing for a direct report or an IC preparing a self-assessment. Adjust language and coaching accordingly.
3. **Stay faithful to the template structure.** One sheet, header block + summary narrative + objectives table with the exact columns and rating scale (1 / 3 / 5). Preserve the weighted overall-grade formula.
4. **Produce a Google Sheet.** Build locally with openpyxl, then upload and convert to a native Google Sheet via the Drive connector. Name the file clearly (e.g. `Expectations - First Last - H1 2026`).

## Step 1: Clarify role and collect required inputs

Ask these questions in one concise batch (use the interactive question tool if available; otherwise a numbered list). Do not proceed to generation until the minimum set is answered.

**Always needed**
- Role of the user for this card (manager writing for someone else, or IC self-assessment)
- Full name of the person the card is about
- Title / role
- Review period (e.g. H1 2026, Q3 2025, last 6 months)
- Hire date (if known; otherwise leave blank)
- Last / previous grade (if known; otherwise leave blank)

**Summary narrative (three short sections)**
- Long-term: career start, background, trajectory on the team/company
- Recent: accomplishments in the period, what stood out, customer/user feedback, constructive feedback
- Next: 6-month focus areas and partnership goals

**Objectives (usually 2 to 5)**
For each objective collect:
- Letter label (A, B, C …) and short name/description
- Key Results (optional free text)
- 3 to 5 concrete bullets for **Below Expectations (1)**
- 3 to 5 concrete bullets for **At Expectations (3)**
- 3 to 5 concrete bullets for **Above Expectations (5)**
- Weight (percent; all weights must sum to 100 %)
- Self Grade (1 to 5 scale) and/or Mgr Grade (1 to 5 scale)
- Notes (optional)

If the user supplies incomplete bullets or unbalanced weights, coach them (see Step 2) rather than inventing content.

## Step 2: Coach the conversation

While gathering inputs (or after the first batch), actively help the user improve the quality of the card:

- Push for **specific, observable behaviors** instead of vague adjectives.
- Ensure Below / At / Above bullets form a clear progression (what “good enough” looks like vs. stretch).
- Check that weights reflect true priority; flag if they do not sum to 100 %.
- For managers: balance recognition with constructive feedback; avoid pure praise or pure criticism.
- For ICs: help articulate impact and evidence so the self-grade is defensible.
- Suggest tightening the Summary so Long-term / Recent / Next each stay to a short paragraph.
- If the user is stuck, offer 1 to 2 example phrasings drawn only from the structure of the original template (never from other people or fabricated company data).

Do not generate the final sheet until the user confirms the content is ready.

## Step 3: Build the Google Sheet

### Layout (single sheet named “Expectation Card”)

Mirror the original template as closely as practical:

```
Row 2:  B = "Name"          C = [Full Name]
Row 3:  B = "Title"         C = [Title]
Row 4:  B = "Last Grade"    C = [number or blank]
Row 5:  B = "Hire Date"     C = [date or blank]

Rows 7 to 9 (merged):
  B7:B9 = "Summary"
  C7:J9 = the full narrative text (Long-term / Recent / Next paragraphs)

Row 11 (header, bold, wrap):
  B = Objective
  C = Key Results
  D = Below Expectations (1)
  E = At Expectations (3)
  F = Above Expectations (5)
  G = Weight
  H = Self Grade
  I = Mgr Grade
  J = Notes

Rows 12+ : one row per objective (A, B, C …)
  - Weight stored as decimal (0.5 for 50 %)
  - Bullets kept as multi-line text with leading “- ”
  - Grades as numbers 1 to 5

Final row after objectives:
  H = =SUMPRODUCT(G12:G[last],H12:H[last])
  I = =SUMPRODUCT(G12:G[last],I12:I[last])
```

Use Arial throughout. Bold the label cells in column B and the header row. Enable wrap text on the Summary cell and the three expectation columns. Set reasonable column widths (B ≈ 18, C ≈ 20, D to F ≈ 22, G to I ≈ 10, J ≈ 15). Merge the Summary cells exactly as the original (B7:B9 and C7:J9).

### Technical build sequence

1. Create the workbook with openpyxl (see the xlsx skill for setup).
2. Populate every cell from the confirmed inputs; leave truly unknown fields blank rather than inventing.
3. Add the SUMPRODUCT formulas for the overall grades.
4. Save as a local .xlsx under `/home/workdir/artifacts/`.
5. Upload with the Google Drive connector:
   - `google_drive_upload_artifact`
   - `mime_type = "application/vnd.google-apps.spreadsheet"` so it becomes a native Google Sheet
   - Clear, human-readable `file_name` that includes the person’s name and the period
6. Return the resulting web_view_link to the user.
7. If the Drive upload fails, deliver the finished .xlsx and explain that the Sheet conversion could not be completed.

## What this skill does **not** do

- It does not pull in or reference the separate Stakeholder Expectations Conversation Guides (those remain out of scope).
- It does not invent performance content, grades, or feedback.
- It does not create multi-sheet workbooks or change the rating scale (1 / 3 / 5) without an explicit user request.
- It does not auto-share the finished Sheet with other people; the user controls sharing after the link is returned.

## Reference

Original template file_id (for re-download or comparison if needed):  
`19W95YKL9WSPjxlVVwkQ7JO9CBrQNHNRQoKsF3Tmw4fI`
