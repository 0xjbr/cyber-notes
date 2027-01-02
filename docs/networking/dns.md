---
title: "DNS, the phone book of the internet"
day: 12
date: 2027-01-02
description: "Learn how a name like example.com turns into an IP address, and how that answer can be protected."
tags: [networking, basics]
---

## The idea

**DNS**, the Domain Name System, turns names that people remember into [IP addresses](ip-addresses-and-ports.md) that computers use.

## How it works

Your phone has a contact list, so you tap a name and don't need to remember the number. DNS does a similar job for a **domain name** such as `example.com`.

No single computer holds every name. The work is split into levels, and each level knows where to send you next.

Your device asks a **resolver**. This is a server that finds answers for you, often run by your internet company. The drawing shows what the resolver does when it has no saved answer.

```mermaid
sequenceDiagram
    participant Y as Your device
    participant R as Resolver
    participant T as Root server
    participant C as .com server
    participant D as example.com server
    Y->>R: Where is example.com?
    R->>T: Where is example.com?
    T-->>R: Ask the .com servers
    R->>C: Where is example.com?
    C-->>R: Ask this domain's server
    R->>D: Where is example.com?
    D-->>R: Here is the IP address
    R-->>Y: Here is the IP address
```

The last server is called **authoritative**. It holds the official records for that domain. One common record is the **A record**, which gives an IPv4 address.

### Saved answers

The resolver keeps each answer for a while. This is called **caching**. Every answer comes with a **TTL** (time to live), the number of seconds it may be kept. While the answer is saved, the resolver can reply at once.

### Where it can go wrong

If DNS gives a wrong address, you may reach the wrong server even though you typed the right name.

- **Forged answers:** an attacker may try to slip a fake reply to the resolver. If the resolver saves it, many users get the fake address. This is **cache poisoning**.
- **Stolen accounts:** an attacker who signs in to the account that manages a domain can change its records.

The defences:

- Domain owners protect that account with a unique password and MFA, and check their records.
- **DNSSEC** adds a digital signature to records. A resolver that checks it can reject changed data. The domain must be signed too. It does not hide your questions.
- **Encrypted DNS**, such as DNS over HTTPS, protects the trip between you and the resolver from people watching or changing it. The resolver still sees what you ask.

Some resolvers also refuse to answer for names known to be dangerous. This is called **protective DNS**.

## Example

A small company has its website and email under one domain. Someone guesses the password of the account that manages it, which has no MFA. They change one record, and visitors now reach the attacker's server.

The company's own servers were never touched. The fix is to take back the account, correct the records, turn on MFA and check for certificates the company did not ask for. A certificate is what lets a server use HTTPS for a name.

## Try it

Ask DNS a question yourself. On Windows, open PowerShell and run:

```powershell
Resolve-DnsName example.com -Type A
```

Look for the IP address and the TTL column. Run it again after a few seconds. If the answer is saved, the TTL is usually lower.

On Linux or a Mac, try `nslookup example.com`. It shows which server answered and the addresses.

## Remember

- DNS turns a **name** into an **IP address**.
- A resolver asks level by level, then **saves** the answer until the TTL ends.
- Protect the account that controls your domain, because **whoever controls DNS controls where the name leads**.

## Read more

- [RFC 1034: domain names, concepts and facilities](https://www.rfc-editor.org/rfc/rfc1034.html)
- [ICANN: DNSSEC, what is it and why is it important](https://www.icann.org/resources/pages/dnssec-what-is-it-why-important-2019-03-05-en)
- [CISA: DNS infrastructure hijacking campaign](https://www.cisa.gov/news-events/cybersecurity-advisories/aa19-024a)

??? question "Quick check: a website moved to a new IP address, but you still reach the old one. Why might that be?"
    Your resolver or your device may still have the **old answer saved**. It asks again when the TTL ends.
