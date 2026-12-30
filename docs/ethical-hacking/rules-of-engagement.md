---
title: "Rules of engagement"
day: 9
date: 2026-12-30
description: "Learn what must be agreed in writing before anyone is allowed to test a system's security."
tags: [penetration-testing, basics]
---

## The idea

**Rules of engagement** are the written limits of a security test. They say what the testers may do, where, when, and who gave permission.

## How it works

Think of hiring a locksmith to check the locks in your shop. You tell them which doors to try, when to come, and whom to call if something breaks. You don't expect them to try the neighbour's door.

A **penetration test** is a planned, permitted attack on a system to find weak points before criminals do. The tools and actions can look the same as a real attack. **Permission** is what makes the difference, so it is agreed before the testing starts.

The most important part is the **scope**: the list of what may be tested. A good document also names what must not be touched. The drawing shows the scope of a test for a small shop.

<!-- diagram:test-scope -->

The rules usually answer these questions:

- **Who?** The names of the testers, and contacts on both sides.
- **What?** The systems in scope, and the ones that are excluded.
- **How?** The actions that are allowed and the ones that are forbidden. For example, may testers create or change files?
- **When?** The dates and hours. Testing at a quiet time can reduce harm.
- **Data?** How test results and any private data are stored, sent and deleted.
- **Trouble?** When to stop, and whom to call.
- **Report?** What the client will receive at the end.

The people responsible sign it. They must have the right to say yes. If another company owns part of the system, that company usually must agree in writing too.

### When something goes wrong

Testing can break things, even with care. A tester may also find signs that a real attacker is already inside. The rules should say what happens then. Usually the testers stop working on the affected systems, tell the contact person, and wait for approval to continue.

If you find something interesting outside the scope, don't test it. Tell your contact, who can decide whether to change the scope in writing.

## Example

A shop owner hires a tester to check the shop website. During the work, the tester notices that the website sends mail through an email service run by another company.

The email service is not in scope. The tester writes down what they noticed and tells the owner. They don't probe it. The owner can then ask the email company, or leave it out and note in the report that it was not tested.

## Try it

Write rules of engagement for checking your own computer. You only need paper or a text editor, and you don't run any test.

1. Write which device is in scope, such as "my laptop".
2. List what is out of scope, such as your home router if your internet company owns it, and other people's devices.
3. Write what you may do, such as "check for updates and look at my settings".
4. Add when you will do it, and what you back up first.
5. Sign and date it.

It feels formal for one laptop, but it builds the habit of asking "am I allowed?" before doing anything.

## Remember

- **No written permission, no test.**
- The **scope** says what is in, and what is out.
- Agree on when to **stop** and whom to **call** before you start.

## Read more

- [NIST SP 800-115: security testing guide, with a rules of engagement template in Appendix B](https://csrc.nist.gov/pubs/sp/800/115/final)
- [NCSC: penetration testing guidance](https://www.ncsc.gov.uk/guidance/penetration-testing)
- [CISA BOD 20-01: what a vulnerability disclosure policy must say](https://www.cisa.gov/news-events/directives/bod-20-01-develop-and-publish-vulnerability-disclosure-policy)

??? question "Quick check: your friend says \"sure, hack our company website\". Is that enough?"
    **No.** Your friend may have no right to give that permission. You need a written agreement from someone who does, with a clear scope.
