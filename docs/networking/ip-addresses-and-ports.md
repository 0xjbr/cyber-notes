---
title: "IP addresses and ports"
day: 2
date: 2026-12-23
description: "Learn how data finds the right computer, and then the right program on it."
tags: [networking, basics]
---

## The idea

An **IP address** says which computer on a network you want. A **port** says which program on that computer you want.

## How it works

Think of a big office building. The IP address is the street address of the building. The port is the office number inside. A letter needs both to reach the right desk.

An IP address is a number that a network gives to a device. The older kind, **IPv4**, looks like `192.168.1.20`. The newer kind, **IPv6**, is much longer, because the world needs many more addresses.

A port is a number from 0 to 65535. A program that waits for connections is **listening** on a port. We also say the port is **open**. Some ports have usual jobs:

| Port | Usual service |
| --- | --- |
| 22 | SSH, remote control by typing commands |
| 80 | HTTP, web pages without encryption |
| 443 | HTTPS, web pages with encryption |
| 3389 | RDP, remote desktop for Windows |

These are habits, not locks. A program can listen on a different port.

The drawing shows a laptop opening a website. The request goes to the server's address and port 443. The laptop also uses a port of its own, picked for a short time, so the reply comes back to the right program.

<!-- diagram:ip-and-ports -->

### Private and public addresses

Some IPv4 addresses are **private**. They are used inside homes and offices, and the internet does not route them. They are:

- `10.0.0.0` to `10.255.255.255`
- `172.16.0.0` to `172.31.255.255`
- `192.168.0.0` to `192.168.255.255`

Your router usually has one **public** address for the internet, and your devices share it.

### Why security people care

Every open port is a way in. An attacker may check which ports answer, then look for weak programs behind them. The defence is simple:

- Know which ports are open and why.
- Turn off services you don't need.
- Use a firewall to block the rest.
- Keep the programs that must listen up to date.

## Example

A small shop sets up a computer for its cameras and turns on remote desktop to fix a problem from home. The job ends, but the service stays on and can be reached from the internet. Now strangers can try passwords on it at any hour. The fix is to turn it off, or allow it only through a protected connection such as a VPN, a private encrypted tunnel.

## Try it

Look at your own computer. On Windows, open PowerShell and run:

```powershell
ipconfig
Get-NetTCPConnection -State Listen | Sort-Object LocalPort | Select-Object LocalAddress, LocalPort
```

The first command shows your IP address. The second lists the TCP ports that are listening. TCP is one common way programs send data.

On Linux, use `ip address` and `ss -tln`. On a Mac, use `ifconfig` and `lsof -nP -iTCP -sTCP:LISTEN`.

A port on `127.0.0.1` or `::1` can only be reached from your own computer. Don't close things you don't recognise before you find out what they do.

## Remember

- The **IP address** finds the computer, and the **port** finds the program.
- An **open port** means a program is waiting for connections.
- Fewer open ports means fewer ways in.

## Read more

- [IANA: service names and port numbers](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [RFC 1918: private IP addresses](https://www.rfc-editor.org/rfc/rfc1918.html)
- [CISA: disable unauthorized open ports](https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0157)

??? question "Quick check: two programs run on one server. How does data reach the right one?"
    By the **port number**. Both share the server's IP address, but each one listens on its own port.
