# Networks, routers and home labs

Read when the task is about switches, routers, VLANs, BGP, VPNs, DNS filtering, or automation over SSH.

A wrong line can cut off a whole site, including your own access. Read first, change only with the user's yes, a window, and a way back.

## Diagnose from the bottom up

1. Scope: who, since when, what changed. 2. Link: status, speed, duplex, error counters (compare two readings; totals alone mean little). 3. VLAN and trunk. 4. Address, gateway, ARP. 5. Routes both ways. 6. Filters and NAT. 7. DNS. 8. The application. Give the evidence for the first layer that fails.

- CRC errors on one side: cable, optic or port. Late collisions: duplex mismatch. Output drops: congestion or bursts.
- BGP: session state first, then prefixes received, filtered, chosen and advertised. Stuck in Active: reachability, address, AS number or password. Read only; clearing a session is a change.

## Review a config before a change

- Address overlaps, wrong masks, duplicate addresses, VLANs used but not created.
- Access lists: order, the hidden final deny, wildcard masks, and applied to the right side. References that point to nothing.
- Management: SSH only, an allowed source list, central login with a local fallback, no default community strings, time sync and logging.
- Dangerous lines: `no router`, `default interface`, `switchport trunk allowed vlan` without `add`, `debug all`, `reload`.
- Save the current config, set a timed rollback, apply in small steps, verify, then save.

## Automation (Netmiko and similar)

Inventory in a file, credentials from the environment or a vault. Set timeouts, limit parallel sessions, start with one device, show the diff, check errors in the output, and stop on the first failure. Structured parsing beats regular expressions.

## Design

Start with needs (sites, users, uptime, growth, budget, skills). Segment by trust. Plan addresses so they summarize. Name each single point of failure and whether it is accepted.

## Home lab

- Write down gear, addresses and passwords' location, back up the router config, and keep a wired way in.
- Order: working internet, then VLANs (trusted, guests, smart devices, servers), then DNS filtering, then VPN. One change at a time.
- Deny from smart devices to trusted, allow the reverse; discovery across VLANs needs an mDNS relay.
- Pi-hole: fixed address, a second resolver plan, and a way to turn it off fast, since the house loses names if it stops.
- WireGuard: one key pair per device, narrow `AllowedIPs`, one UDP port open, no management pages on the internet.
