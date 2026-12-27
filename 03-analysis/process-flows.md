# Process flows

## As-is: a late reversal
The case drawn is a late reversal; an on-time reversal needs no action. P1 to P4 are hypothesised pain points.

```mermaid
flowchart TD
    A[Customer pays by UPI] --> B[Bank debits payer]
    B --> C{Payment completes?}
    C -- Yes --> Z1[Done]
    C -- "No: debited but failed" --> D["App shows 'Failed' or 'Pending'<br/>P1: no deadline, no live status"]
    D --> E[Customer waits, unsure how long]
    E --> F[Contacts payment app]
    F --> G[Contacts own bank]
    G --> H["Contacts merchant or receiver<br/>P2: three contacts, no single trail"]
    H --> I{"Reversed by T+1 or T+5?"}
    I -- Yes --> Z2[Money returned]
    I -- No --> J["Deadline passes silently<br/>P3: no automatic escalation"]
    J --> K["Compensation not shown or explained<br/>P4"]
    K --> L[Customer chases NPCI or the RBI Ombudsman]
```

## To-be: one case, one place
Each note lists the stories behind the step.

```mermaid
flowchart TD
    A[Payment debited but fails] --> B["App opens a case card<br/>US-01, US-10: deadline T+1 or T+5"]
    B --> C["Live status: Pending<br/>US-02, US-09 rule explanation"]
    C --> D["Reminder before deadline<br/>US-03"]
    D --> E{"Outcome by the deadline?"}
    E -- "Reversed" --> F["Status: Reversed then Closed<br/>US-02, US-11 alert"]
    E -- "Nothing yet" --> G["Status: Overdue + alert<br/>US-04<br/>Card shows ₹100 × days accrued so far,<br/>payable only if reversed (US-07)"]
    G --> H["One-tap escalate, details prefilled<br/>US-05, reference number"]
    G --> O{"How does the case end?"}
    O -- "Money returned to the payer" --> I["Compensation due: ₹100 × full days late<br/>US-07"]
    O -- "Payment completes late to the payee" --> P["Closed as completed<br/>No payer compensation (payee is compensated)<br/>UAT-17"]
    I --> K["Compensation credited, case Closed<br/>US-08"]
    H --> J["One timeline of all contacts<br/>US-06, US-14 agent view"]
    J --> L{"Still unresolved?"}
    L -- Yes --> M["How to file with RBI Ombudsman<br/>US-12"]
    K --> N["Export case summary<br/>US-13"]
```
