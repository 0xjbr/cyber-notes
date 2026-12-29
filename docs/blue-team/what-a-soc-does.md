---
title: "What a SOC does all day"
day: 8
date: 2026-12-29
description: "Learn how a security team turns a flood of computer records into a few things that need action."
tags: [soc, basics]
---

## The idea

A **security operations centre (SOC)** is a team that watches for attacks and responds to them. Its job is to find the few things that matter among a huge number of normal ones.

## How it works

Think of a guard in a shopping mall with many camera screens. Most of what they see is normal. They watch for the unusual thing, check it, and call for help if needed.

A SOC does this with computers. Its main raw material is the **log**, a record that a system writes when something happens. "A user signed in" and "a program was installed" are examples of **events** that can be logged.

No person can read every log. So many teams use a **SIEM**, a system that collects logs in one place and applies rules to them. When a rule matches, it raises an **alert**. A rule might say: "tell us about many failed sign-ins, followed by a successful one".

The drawing shows what happens next.

```mermaid
flowchart TD
    A["Systems write logs"] --> B["SIEM checks rules"]
    B --> C["Alert"]
    C --> D{"Analyst: is it<br/>a real problem?"}
    D -->|"No"| E["Close it and<br/>improve the rule"]
    D -->|"Yes"| F["Respond to<br/>the incident"]
    F --> G["Learn and<br/>improve"]
```

### Triage: what comes first?

Many alerts can arrive at once. **Triage** means checking them and deciding which one is most urgent. A strange sign-in to the payroll system usually matters more than the same thing on a test machine.

The analyst asks simple questions. Who did this? From where? Is it normal for them? What happened just before and after?

Many alerts turn out to be harmless. These are **false positives**. The team adjusts noisy rules, because people who see too many false alarms may miss the real one. A rule that is too quiet is also a risk, since it can miss an attack.

### When it is real

An **incident** is an event that harms security, or is about to. The team then works to limit the damage, for example by locking a stolen account or cutting an infected computer off the network. Many teams write **playbooks**, which are step-by-step plans for common cases, so nobody has to invent the steps under pressure.

After that, they ask what to improve. A SOC may also look for attackers that no rule caught. This is called **threat hunting**.

## Example

At 3 a.m., an alert shows that one staff account failed to sign in many times and then succeeded from an unusual place.

The analyst checks the logs and calls the owner through a known phone number. The owner was asleep and did not sign in. The team ends the account's sessions, resets the password, checks what was opened, and makes sure **MFA** (a second proof at sign-in) is on.

If the owner had said "that was me, I'm travelling", the alert would be a false positive.

## Try it

Look at your own Windows computer's logs. Only look, and don't change or clear anything.

1. Press the Start button, type `Event Viewer` and open it.
2. On the left, open **Windows Logs**, then choose **System**.
3. Look at the **Level** and **Date and Time** columns.
4. Click one event and read its description.

You may see warnings or errors even when the computer works well. That is the analyst's problem in small: a record needs context before you call it an attack. Don't share your logs, because they can contain details about your computer.

## Remember

- A SOC **watches, checks and responds**.
- An **alert** is a question to answer, not proof of an attack.
- Good **logs** and tuned rules make real problems easier to see.

## Read more

- [NCSC: building a security operations centre](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre)
- [NIST SP 800-61 Rev. 3: incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [Microsoft: system tools in Windows, including Event Viewer](https://support.microsoft.com/en-us/windows/experience/system-configuration-tools-in-windows)

??? question "Quick check: the SIEM raises an alert. Does that mean an attack happened?"
    **Not yet.** It means a rule matched. Someone has to check it. It may be a false positive, or it may be a real incident.
