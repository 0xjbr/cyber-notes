---
title: "Shared responsibility in the cloud"
day: 7
date: 2026-12-28
description: "Learn which security jobs belong to the cloud company and which ones stay with you."
tags: [cloud, basics]
---

## The idea

When you use the **cloud**, you use computers that another company runs. The company protects some things and you protect others. This split is called **shared responsibility**.

## How it works

Think of renting a flat. The owner looks after the walls and the roof. You still lock your door and choose who gets a key.

The company that runs the cloud is called the **provider**. It looks after the buildings, the power and the physical machines. You look after what you put there and who can reach it.

Where is the line between you and the provider? That depends on what you rent. There are three common kinds of service:

- **IaaS** (infrastructure as a service): you rent a **virtual machine**, a computer made by software. You install updates on its operating system and set its firewall rules.
- **PaaS** (platform as a service): you bring your own app, and the provider runs the operating system under it.
- **SaaS** (software as a service): you use ready software, such as online email.

The drawing shows who looks after each layer. Read one column from top to bottom.

<!-- diagram:shared-responsibility -->

The provider takes more layers as you move to the right. But the top two rows stay with you: **your data** and **accounts and access**.

This is a simple picture. The exact line changes between services, and some jobs are shared. For example, on a rented virtual machine the provider runs the real network, but you still choose which connections may reach your machine. So read the provider's documentation for each service you use.

### Where mistakes happen

A provider can protect its building very well, and your files can still leak. It may happen like this:

- a private file is shared with "anyone with the link",
- an account has a weak or reused password,
- a person who left the team can still sign in,
- a rented virtual machine is never updated.

The defence is to check your own part. Turn on **MFA** (a second proof when you sign in). Give each person only the access they need, and remove it when they no longer need it. Check what is public. Keep your own backup of important data.

## Example

A school club keeps its member list in an online spreadsheet. To save time, someone sets it to "anyone with the link" and posts the link in a large chat group.

Nobody broke into the provider. The spreadsheet did what it was told to do. The fix is the club's job: change the access to named people only, and check the list of who can open it. Anyone who already copied the data still has it, so it is better to check before sharing.

## Try it

Check one file of your own in Google Drive on a computer. Use a personal file that only you manage.

1. Open Google Drive and select a file that you once shared.
2. Click **Share**.
3. Look at the people in the list. Do they all still need access?
4. Look under **General access**. **Restricted** means only the people added can open it.
5. If it says **Anyone with the link** and you don't need that, choose **Restricted**.

People who used the link may lose access, so make sure that is what you want. If you use OneDrive, open **Shared** to review your files in the same way.

## Remember

- The provider protects **the cloud itself**. You protect **what you put in it**.
- The more ready-made the service, the **less** you manage.
- Your **data** and **access** are still your job.

## Read more

- [Microsoft: shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility)
- [AWS: shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [NIST SP 800-145: the definition of cloud computing](https://csrc.nist.gov/pubs/sp/800/145/final)

??? question "Quick check: you use online email, which is SaaS. Whose job is it to turn on MFA for your account?"
    **Yours** (or your organization's, for a work account). The provider offers the tool, but your account is your part.
