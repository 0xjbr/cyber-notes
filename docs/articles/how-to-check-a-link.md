---
title: "Is this link safe? 8 signs of a phishing link you can see before you click"
date: 2026-12-28
description: "Learn to read a web address like a security tool does: find the real owner, spot fake brand names, and know what a link can hide."
---

A phishing link has one job: to make you believe it belongs to someone you trust. The good news is that a link cannot hide everything. The address itself often gives it away, and you can read it without opening it.

I built a free [Phishing Link Checker](https://0xjbr.github.io/phishing-link-checker/) that reads addresses this way. These are the main signs it looks for, so you can also do it by eye.

The bad examples here are written with `hxxps` and `[.]` so that nobody can click them by accident. Security people do this too. It is called **defanging**.

## First: find the real owner

Everything depends on this step. Look at the part between `https://` and the next `/`. Then read it **from the end**.

```text
hxxps://paypal[.]com[.]account-check[.]top/login
                       └──────────────────┘
                          the real owner
```

The owner is `account-check.top`. The word "paypal" at the start is decoration. Anyone who owns a domain can put any words in front of it.

For most addresses, the owner is the last two parts, like `example.com`. Some countries use three, like `example.com.sa` or `example.co.uk`.

## The 8 signs

### 1. A famous name in the wrong place

If the name of a bank or a shop is in the address, but the owner is something else, stop. This is the most useful sign of all.

### 2. A famous name with a small mistake

`rnicrosoft[.]com` starts with an **r** and an **n**, not an **m**. On a phone screen they look almost the same. Other tricks are `0` for `o` and `1` for `l`.

### 3. Letters from another alphabet

The Cyrillic letter `а` and the English letter `a` look the same, but they are different characters. In its raw form, an address with such letters begins with `xn--`. For example, `xn--pple-43d[.]com` shows as "аpple", with a Cyrillic first letter.

Many honest sites use other alphabets, including Arabic. The problem is mixing them to copy an English name.

### 4. An @ sign before the address

In `hxxps://www.paypal[.]com@203.0.113[.]7/`, everything before the `@` is treated as a user name. The browser really goes to `203.0.113.7`.

### 5. Numbers instead of a name

A company sends you to its name, not to an address like `203.0.113.7`.

### 6. A short link, or a link inside a link

`bit.ly` and similar services hide the destination until you open it. A long address can also contain a second one, like `?url=https://...`, that sends you somewhere else. Both have honest uses, but you cannot see where you will end up.

### 7. A free page that claims to be a company

Services such as `pages.dev`, `web.app` or `github.io` let anyone publish a page in minutes. A bank would use its own address.

### 8. A file that runs

If the address ends in `.exe`, `.apk`, `.msi` or `.scr`, it is a program. `invoice.pdf.exe` is not a PDF.

## What does not prove a link is safe

- **The padlock.** It means the connection is encrypted. A scam site can have one too.
- **A friend sent it.** Their account may be stolen.
- **A checker found nothing.** Mine reads the address, not the page. A new scam on an ordinary address will pass. No warning signs does not mean safe.

## The habit that beats every trick

Do not use the link. If a message says there is a problem with your account, open the app, or type the address yourself. If the problem is real, you will see it there.

If you already typed a password on a page you don't trust:

1. Change that password on the real site.
2. Change it everywhere else you used it.
3. Turn on two-step verification.
4. If it was a bank or a card, call the number on the back of the card.

## Try it

Take the last three links you received in messages. Don't open them. For each one, say out loud who owns the address. Then paste it into the [checker](https://0xjbr.github.io/phishing-link-checker/) and see if you agree. It runs in your browser, and the link is not sent anywhere.

## Read more

- [CISA: recognize and report phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing)
- [NCSC (UK): how to spot and report scams](https://www.ncsc.gov.uk/collection/phishing-scams)
- [Unicode: security mechanisms for look-alike letters](https://www.unicode.org/reports/tr39/)
- [Phishing, step by step](../malware-forensics/phishing-step-by-step.md), a short lesson on this site
