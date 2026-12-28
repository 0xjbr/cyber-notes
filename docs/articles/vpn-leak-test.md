---
title: "Is your VPN leaking? How to test it in two minutes"
date: 2026-12-28
description: "A VPN can be on and still show your real address. Test your IP address, WebRTC and time zone, and learn what each result means."
---

A VPN app shows a green button that says "Connected". That tells you the app is working. It does not tell you what websites see. Those are two different questions, and only the second one matters for your privacy.

You can test it yourself. The idea is simple: look at what sites see with the VPN **off**, then with it **on**, and compare.

## The test

1. Turn your VPN **off**.
2. Open [Ghost Check](https://0xjbr.github.io/ghost-check/) and press **Check my connection**. This is your real address and provider.
3. Turn your VPN **on**, in the same browser.
4. Check again, and read the result.

I made Ghost Check for this, and it is free. When you press the button, it sends your address to a public lookup service called GeoJS and opens a test connection to a Cloudflare server. Nothing is sent before that.

## Check 1: did your address change?

Every website sees your **IP address**, because it needs somewhere to send the page.

- **The address is the same:** the VPN is not covering this browser. Look for a setting called split tunneling, or a browser that was left out.
- **The address is new, but the provider is the same:** your connection probably restarted. That is not the VPN.
- **New address and new provider:** good. Continue to the next check.

## Check 2: does WebRTC give you away?

**WebRTC** is the part of the browser that makes video calls work. To connect two people directly, it looks for every address your device can use. A page can ask for that list, even when you are not in a call.

If your real address is on the list while the VPN is on, any site can find it. This is called a **WebRTC leak**. It is a known issue, and the internet standards group wrote [RFC 8828](https://www.rfc-editor.org/rfc/rfc8828) about how browsers should handle it.

To fix it:

- Turn on WebRTC or leak protection in your VPN, if it has it.
- Or use a browser that limits WebRTC. Brave and Firefox have settings for this.
- Then run the test again. Don't trust the setting until you see the result.

Also look at **IPv4 and IPv6**. These are two kinds of address, and many connections have both. Some VPNs only cover the first.

## Check 3: does your clock agree?

Your browser tells every site your time zone. If your address says Germany and your clock says Riyadh, a site can guess that you use a VPN or that you are travelling.

This does not reveal your address. For most people it is not a problem, but it is good to know that it is visible.

## What this test does not cover

- **DNS leaks.** Your device may still ask your own provider to look up site names. Testing this needs a special server, so Ghost Check does not do it.
- **Your browser's details.** Screen size, language and system can be combined to recognize you without cookies. This is called **fingerprinting**, and [Cover Your Tracks](https://coveryourtracks.eff.org/) from the EFF shows how it works.
- **Your accounts.** If you sign in, the site knows who you are. No VPN changes that.

So a VPN that passes is not "anonymous". It hides your address from websites, and your browsing from the network you are on. In exchange, the VPN company can see which sites you connect to. Choose one you trust more than the network.

## When to test again

Test after you install a VPN, after a big update to your browser or system, and before you rely on it somewhere important, such as hotel or airport Wi-Fi.

## Read more

- [RFC 8828: WebRTC IP address handling](https://www.rfc-editor.org/rfc/rfc8828)
- [W3C: guidance on browser fingerprinting](https://www.w3.org/TR/fingerprinting-guidance/)
- [IP addresses and ports](../networking/ip-addresses-and-ports.md), a short lesson on this site
