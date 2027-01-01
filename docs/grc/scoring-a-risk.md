---
title: "Scoring a risk"
day: 11
date: 2027-01-01
description: "Learn to give each risk a simple score, so you know which one to fix first."
tags: [risk, basics]
---

## The idea

To **score a risk**, you rate how likely it is and how much it would hurt. The two ratings together tell you what to fix first.

## How it works

You already know the two questions from [Threat, vulnerability and risk](../foundations/threat-vulnerability-risk.md):

- **Likelihood:** how likely is it to happen?
- **Impact:** how bad would it be?

Answer each one with **low**, **medium** or **high**. Then find the square where the two answers meet. This table of squares is called a **risk matrix**.

The drawing shows a risk matrix with three risks from a small office, marked A, B and C.

<!-- diagram:risk-scores -->

### Say what your words mean

"High impact" can mean different things to two people. So write down the meaning before you score. For example:

| Impact | What it means in this office |
| --- | --- |
| Low | Work is a little slower for a day |
| Medium | Work stops for a day, or some money is lost |
| High | Customer data leaks, or work stops for a week |

Do the same for likelihood. "High" could mean "we expect it this year".

Also write **why** you chose each score. Then another person can check it, and you can remember your reason later.

### Score again after the fix

A **control** is anything that lowers a risk, such as MFA or a backup. The risk that is left after your controls is called **residual risk**. Score it again and ask: can we live with this?

### A score is a guess

A matrix helps you compare and talk about risks. It does not measure them exactly. Some people write 1, 2, 3 and multiply. That can help with sorting, but a 6 is not really "twice as risky" as a 3.

When you are unsure, say so. Look at your scores again from time to time, and when something important changes.

## Example

An office of five people scores three risks.

| Risk | Likelihood | Impact | Score |
| --- | --- | --- | --- |
| A: an email password is used on other sites too, with no MFA | High | High | High |
| B: a laptop with an encrypted disk and a backup is lost | Low | High | Medium |
| C: a screen breaks and a spare is ready | Medium | Low | Low |

They fix **A** first. Each account gets its own password and MFA. Now an attacker is much less likely to get in, so likelihood drops to low. Impact stays high, because the mailbox holds the same data. On this matrix the residual risk is **medium**.

## Try it

Score your own risks. You only need paper.

1. Draw a grid with three rows and three columns, like the drawing.
2. Write what low, medium and high **impact** mean for you.
3. Pick three things that could go wrong, such as "I lose my phone".
4. Put each one in a square, and write one line about why.
5. For the worst one, write a control and score it again.

Keep the paper private, because it shows where you are weak.

## Remember

- Score **likelihood** and **impact**, then fix the highest risks first.
- Write what each level **means**, and why you chose it.
- A score is a **careful guess**. Check it again when things change.

## Read more

- [NCSC: a basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method)
- [NIST SP 800-30 Rev. 1: guide for conducting risk assessments](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- [NIST glossary: residual risk](https://csrc.nist.gov/glossary/term/residual_risk)

??? question "Quick check: a risk has low likelihood and high impact. Can you ignore it?"
    **No.** On this matrix it is still medium, because the harm would be big. Plan how to reduce it, or accept it on purpose.
