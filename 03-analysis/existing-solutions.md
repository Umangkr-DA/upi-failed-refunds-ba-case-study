# What already exists

Before proposing a case card I checked what is already offered. Only NPCI's UPI Help has been read from a source; the apps' own help screens have not been tested, so every "not shown" below is a gap to check, not a finding.

| Solution | What it does | Deadline by payment type | Overdue flag | Accrued compensation | Complaint reference and tracking | Check status |
|---|---|---|---|---|---|---|
| NPCI **UPI Help** (AI assistant, pilot) | Check status of failed, pending or delayed payments; raise and track complaints through UDIR; for merchant payments, complaint status and settlement timelines. Reached through participating banks, chatbots and NPCI's DigiSaathi portal; integration into UPI apps via API was expected later | Not mentioned in the source read | Not mentioned | Not mentioned | Yes: complaints are raised and tracked | Source: BW Businessworld, 31 Oct 2025. Not tested by me; the current rollout may be wider |
| Payment apps' help and complaint screens (Google Pay, PhonePe, Paytm) | Failure messages and help flows | In-app message audit found generic windows, not a deadline by payment type | Not checked | Not checked | Not checked | Message audit only ([in-app-messages.md](../02-evidence/in-app-messages.md)). Help flows not reviewed |
| **This proposal: case card** | Deadline, live status, overdue flag, accrued compensation and one-tap escalation on the payment itself | Yes | Yes | Yes (conditional) | Yes | Design only, untested |

## What this changes
- The gap is not "customers have no complaint channel". UPI Help suggests the complaint and tracking part is being built.
- The possible gap is **proactive visibility on the payment itself**: the right deadline for the payment type, an overdue flag, and what compensation is accruing. This needs checking against UPI Help and each app before it is claimed.
- The case card should **build on UPI Help / UDIR as its status source** rather than compete with it. That also supports the main dependency (live status from banks).

Source: [BW Businessworld, "AI Steps In To Fix Payment Complaints As NPCI Unveils UPI Help"](https://www.businessworld.in/article/ai-steps-in-to-fix-payment-complaints-as-npci-unveils-upi-help-577706).
