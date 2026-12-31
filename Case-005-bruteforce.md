```markdown
# CASE-005: SSH Brute Force Attack (Detected, Contained & Remediated)

**Date:** 2026-12-30
**Analyst:** Muhammad Rohail
**Environment:** Home Lab (isolated — Kali + Ubuntu VMs)
**Severity:** HIGH (successful compromise, now remediated)

## Summary
An SSH brute force attack was launched from 192.168.56.101 (Kali) against an
Ubuntu server (192.168.56.102) on the same isolated network. The attacker
targeted the user "rohail" using Hydra, guessed a weak password, and gained
full SSH access. The attack was detected through log analysis and a custom
detection tool, contained by blocking the attacker, and permanently remediated
by hardening the SSH service.

## Affected System
- Target: Ubuntu Server (192.168.56.102)
- Service: SSH (port 22) — OpenSSH 10.2p1
- Compromised account: rohail

## Attacker
- Source IP: 192.168.56.101 (Kali Linux)
- Tool used: Hydra
- Method: Dictionary-based password guessing

## Timeline
- 23:29:02 — Successful login from 192.168.56.101 (password cracked)
- 23:29:04–23:29:05 — 5 failed password attempts from the same IP
- (Note: success and failures overlap because Hydra ran parallel tasks)

## Detection
The attack was identified by:
1. Reviewing /var/log/auth.log and spotting multiple "Failed password"
   entries from a single IP within one second.
2. Running a custom Python tool (bruteforcedetector.py), which parsed the
   log and automatically flagged the source IP.

## Evidence
Log entries from /var/log/auth.log:
```

23:29:04 sshd: Failed password for rohail from 192.168.56.101 port 40440 ssh2\
23:29:05 sshd: Failed password for rohail from 192.168.56.101 port 40446 ssh2\
23:29:02 sshd: Accepted password for rohail from 192.168.56.101 port 40468 ssh2
```
Detection tool output:
```

\====== Analysis =======\
Brute Force: 192.168.56.101 - 5 Failed attempts
```

## MITRE ATT&CK
- T1110 — Brute Force

## Impact
HIGH. The attacker successfully cracked the password and gained full SSH
access to the system, enabling file access and command execution as the user.

## Response Actions (Immediate Containment)
1. Blocked the attacker's IP using the firewall (ufw deny from 192.168.56.101).
2. Terminated the active malicious SSH session.
3. Changed the compromised account password.

## Remediation Implemented (Permanent Fix)
To prevent recurrence, a layered defense was applied:
1. Installed and configured fail2ban to automatically ban any IP after 3
   failed login attempts (bantime 10m).
2. Replaced the weak password with a strong one.
3. Disabled SSH password authentication entirely
   (PasswordAuthentication no), allowing key-based login only.

## Validation (Testing the Defense)
The attack was re-attempted from Kali after remediation:
- fail2ban automatically banned 192.168.56.101 during the attempt.
- With password authentication disabled, Hydra could not proceed:
```

[ERROR] target ssh://192.168.56.102:22/ does not support password authentication
```
Result: brute force is no longer possible against this host.

## Lessons Learned
- A single defense is not enough. Hydra's fast parallel attempts cracked a
  weak password before fail2ban's ban threshold triggered.
- Layered defense (fail2ban + strong password + disabled password auth) is
  required for real protection.
- An open port does not mean login is allowed — disabling password auth keeps
  the service running while blocking password-based brute force.

## Recommendations
1. Enforce SSH key-only authentication on all servers.
2. Deploy fail2ban (or equivalent) across the fleet.
3. Enforce strong password policies.
4. Forward logs to a central SIEM so evidence cannot be deleted by an attacker.

