---
title: "Hashing and encryption are different things"
day: 3
date: 2026-12-24
description: "Learn which one you can undo, which one you can't, and when to use each."
tags: [basics, data]
---

## The idea

**Encryption** hides data so that you can get it back later with a key. **Hashing** makes a fingerprint of data, and there is no way to turn it back.

## How it works

Think of encryption as a locked box. You put a letter inside and lock it. Anyone with the right **key** can open the box and read the letter again. The locked, unreadable form of the data is called **ciphertext**.

A hash is more like a fingerprint. It helps you recognise a person, but you can't build the person from it.

The drawing shows the difference. The top path goes both ways. The bottom path only goes forward.

<!-- diagram:hash-vs-encrypt -->

A good **hash function** has these habits:

- The same input always gives the same hash.
- The output has a fixed length, for a short word or a huge file.
- A small change in the input gives a very different hash.
- It is practically impossible to work backwards from the hash to an input.
- It is practically impossible to find two inputs with the same hash.

Older functions such as MD5 and SHA-1 are no longer considered secure. SHA-256 is a common choice for checking files.

### Which one do I need?

Ask one question: **will I need to read the original again?**

| Job | Use | Why |
| --- | --- | --- |
| Send a private file | Encryption | The other person must read it |
| Keep a customer's home address | Encryption | The shop must see it to deliver |
| Check that a download did not change | Hashing | You only compare fingerprints |
| Store login passwords | Slow, salted hashing | The site only checks for a match |

### Passwords need special care

A website does not need to know your password. It can store a hash, then hash what you type at login and compare the two.

A hash can't be reversed, but it can be **guessed**. An attacker who steals the hashes can hash millions of likely passwords and look for matches. SHA-256 is very fast, which helps the attacker.

The defence is a slow function made for passwords, such as **Argon2id**. It also adds a **salt**: a random value, different for each user. Then two people with the same password get different hashes. As a user, choose long, unique passwords and turn on MFA.

## Example

A shop keeps its customers' passwords encrypted, and the key sits on the same server. A thief breaks in and takes both. Now every password can be unlocked.

If the shop had stored slow, salted hashes, there would be no key to steal. The thief would have to guess each password, and strong ones could stay safe.

## Try it

Lock a message, then unlock it. On Windows, open PowerShell and run:

```powershell
$locked = ConvertTo-SecureString "Meet at 9" -AsPlainText -Force | ConvertFrom-SecureString
$locked

$back = ConvertTo-SecureString $locked
[System.Net.NetworkCredential]::new("", $back).Password
```

The long line of characters is the ciphertext. Windows looks after the key for your user account. The last line shows your message again.

On Linux or a Mac, use this. It asks you to make up a password, then asks for it again to unlock:

```bash
echo "Meet at 9" | openssl enc -aes-256-cbc -pbkdf2 -a -out secret.txt
cat secret.txt
openssl enc -d -aes-256-cbc -pbkdf2 -a -in secret.txt
```

Delete `secret.txt` when you finish.

Now try to "unhash". You won't find a command for that. The [Day 1 lesson](../foundations/cia-triad.md) shows how to make a file hash and watch it change.

## Remember

- **Encryption** can be undone with the right key.
- **Hashing** can't be undone. You compare one hash with another.
- Passwords need a **slow, salted** hash, not a fast one.

## Read more

- [OWASP: Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [NIST glossary: hash function](https://csrc.nist.gov/glossary/term/hash_function)
- [Microsoft: Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash)

??? question "Quick check: an app must show you your saved bank number again. Hash it or encrypt it?"
    **Encrypt** it. The app needs the original back, and a hash can't give it. The key must be kept apart and protected.
