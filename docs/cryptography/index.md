---
title: Cryptography
---

# Cryptography

Cryptography keeps data secret, shows if it was changed, and proves who sent it.

## The big picture

<!-- diagram:encryption -->

This is **symmetric** encryption: one key locks and unlocks. It is fast, but both sides need the same key. **Asymmetric** encryption solves that with a pair of keys, one public and one private.

## Three tools, three jobs

| Tool | Job | Can you undo it? |
| --- | --- | --- |
| Encryption | Keep data secret | Yes, with the key |
| Hashing | Show if data changed | No |
| Digital signature | Prove who signed it | You check it instead of undoing it |

## Lessons

<!-- lessons -->
