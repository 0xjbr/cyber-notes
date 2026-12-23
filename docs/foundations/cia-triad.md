---
title: The CIA triad
day: 1
date: 2026-12-23
description: Three simple questions that explain almost every security problem.
tags: [basics, data]
---

## The idea

Security protects three things about your data: **confidentiality**, **integrity** and **availability**. Together they are called the CIA triad. It has nothing to do with the spy agency.

<!-- diagram:cia-triad -->

## What each one means

**Confidentiality: who can see it?**
Only the right people should be able to read the data. Passwords, permissions and encryption help here.

**Integrity: is it still correct?**
Nobody should change the data without you knowing. Hashes, digital signatures and change logs help here.

**Availability: can I use it now?**
The data should be there when you need it. Backups, spare servers and protection from overload help here.

## Example: your bank account

| What happens | What is broken |
| --- | --- |
| A stranger reads your balance | Confidentiality |
| Someone changes 100 to 10,000 | Integrity |
| The bank app is down on payday | Availability |

One attack can break more than one. Ransomware locks your files, so you lose **availability**. If the attackers also steal a copy, you lose **confidentiality** too.

## They pull against each other

```mermaid
flowchart LR
    A[Add more locks] --> B[Better confidentiality]
    A --> C[Slower to get in]
    C --> D[Worse availability]
```

A hospital is a good example. Patient records are private, but a doctor in an emergency needs them within seconds. Good security finds the balance that fits the situation.

## Try it

See integrity with your own eyes. Open PowerShell on Windows and run this:

```powershell
"I owe you 100" | Out-File note.txt
Get-FileHash note.txt

"I owe you 900" | Out-File note.txt
Get-FileHash note.txt
```

One character changed, and the whole hash is different. That is how you can tell that a file was touched. Delete `note.txt` when you finish.

## Remember

- **Confidentiality**: only the right people see it.
- **Integrity**: nobody changed it secretly.
- **Availability**: it works when you need it.

??? question "Quick check: someone deletes the only copy of a report. Which one is broken?"
    Mainly **availability**, because the report is gone when you need it. A backup would have helped.
