---
title: "Cookies and sessions"
day: 6
date: 2026-12-27
description: "Learn how a website remembers that you signed in, and how to protect that memory."
tags: [web, basics]
---

## The idea

A website uses a **cookie** to remember your browser. After you sign in, that cookie often works like a ticket that says "this is still you".

## How it works

Your browser and a website talk in **requests** and **responses**. You ask for a page, and the site sends it back. By itself, the site does not remember your last request.

Think of a coat check. You hand over your coat and get a numbered ticket. The ticket says nothing about you, but whoever shows it gets the coat.

A website does something similar. When you sign in, it starts a **session**, which is its memory of your visit. It gives the session a long random number called a **session ID**, and sends it to your browser in a cookie. A cookie is a small piece of text that the browser keeps and sends back to the same site. The drawing shows the exchange.

```mermaid
sequenceDiagram
    participant B as Your browser
    participant S as Website
    B->>S: Name and password
    Note over S: Creates a session
    S-->>B: Cookie with session ID
    B->>S: Next page, plus the cookie
    S-->>B: Your private page
```

You typed your password only once. After that, the cookie speaks for you.

### Why attackers want it

Someone who copies your session ID may be able to use your account without knowing your password. This is called **session hijacking**. So the ticket needs protection.

### How websites protect it

A site can add labels to the cookie that tell the browser to be careful:

| Label | What it does |
| --- | --- |
| `Secure` | Send it only over HTTPS, the encrypted kind of connection |
| `HttpOnly` | Scripts in the page can't read it |
| `SameSite` | Limit when it is sent with requests that come from other sites |

These labels help, but they are not enough alone. A good site also:

- makes session IDs long and impossible to guess,
- gives you a **new** ID when you sign in,
- ends a session after a time limit,
- cancels the session on the server when you sign out.

### What you can do

Sign out when you finish on a shared computer. Never send anyone your cookies, even if they say they are "support". Keep your browser updated, and don't install add-ons you don't trust.

## Example

You check your email on a library computer and only close the tab. The session may still be open, so the next person could visit the same site and find your inbox.

If you press **Sign out** first, the site cancels the session, and the old ticket stops working. If you forgot, look in your account's security settings. Many services let you sign out other devices from there.

## Try it

Look at your own cookies with Chrome on your computer.

1. Open a website that you use and sign in.
2. Press `F12` to open the developer tools.
3. Open the **Application** tab. You may need the `>>` button to find it.
4. Under **Storage**, open **Cookies** and choose the site.
5. Look at the columns **HttpOnly**, **Secure** and **SameSite**. Which cookies have them?

Don't copy, share or take a screenshot of the values. One of them may be your ticket. When you finish, sign out of the site.

## Remember

- A **session** is the site's memory of you, and a cookie carries its ID.
- A stolen session ID can work **without your password**.
- **Sign out** on shared computers, and keep your cookies to yourself.

## Read more

- [MDN: using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies)
- [OWASP: session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [Chrome: view and delete cookies](https://developer.chrome.com/docs/devtools/application/cookies)

??? question "Quick check: you have a strong password. Can someone who steals your session ID still get in?"
    **Often, yes.** The site sees a valid ticket and does not ask for the password again. That is why the cookie must be protected, and why signing out matters.
