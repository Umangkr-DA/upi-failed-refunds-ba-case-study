# Wireframes

Low-fidelity mobile screens, drawn in Figma (first draft generated with Figma's AI, then edited by me). Screens 2 and 2b were redrawn afterwards as an HTML mock-up in the same style, to show the complaint reference (screen 2b) and the compensation accrued so far (screen 2), neither of which the first draft had. Dates and amounts are example copy; "Merchant name" is a placeholder, not a real merchant.

| Screen | Image | Stories |
|---|---|---|
| 1. Where's my money? | [figma-screen1-wheres-my-money.png](figma-screen1-wheres-my-money.png) | US-01, 02, 06, 09, 10 (Must: 01, 02, 10). Escalation appears only after the deadline (screen 2) |
| 2. Past the deadline | [figma-screen2-past-the-deadline.png](figma-screen2-past-the-deadline.png) | US-04, 05, 07 (Must) |
| 2b. Escalation sent (state after tapping Escalate) | [figma-screen2b-escalation-sent.png](figma-screen2b-escalation-sent.png) | US-05 (complaint reference shown), FR-12 Ombudsman hint |
| 3. Compensation paid | [figma-screen3-compensation.png](figma-screen3-compensation.png) | US-07, 08 (Must) |

The three screens cover all 7 Must stories (US-01, 02, 04, 05, 07, 08, 10). Screen 3 shows compensation only for a late return to the payer, in line with the NPCI OC 93 rule in the [rules](../01-rules/rules.md).

<img src="figma-screen1-wheres-my-money.png" width="260"> <img src="figma-screen2-past-the-deadline.png" width="260"> <img src="figma-screen2b-escalation-sent.png" width="260"> <img src="figma-screen3-compensation.png" width="260">

The screen 3 title was edited in the exported image ("Compensation paid"); the exported PNGs in this folder are the source of truth. Not tested with users yet. The earlier SVG sketches are kept in [svg-sketches](svg-sketches) for reference.
