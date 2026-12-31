# Case-005: SSH BRUTE FORCE ATTACK

**Date:** 2026-12-30
**Analyst:** Muhammad Rohail
**Environment:** Home Lab (isolated - Kali + Ubantu VMs)
**Severity:** HIGH (Successful compromise)

## Summary
An SSH brute force attack was launched from 192.168.56.101 (Kali) against an 
Ubuntu server (192.168.56.102) on the same isolated network. The attacker targeted the user "rohail"
using the tool Hydra, guessed a week password, and gained full SSH access. The attack was detected 
through log analysis and a custome detection tool, then contained by blocking the attacker's IP and
terminating the session.

## Affected System
- Target: Ubuntu Server (192.168.56.102)
- Service: SSH (port 22) - open SSH 10.2p1
- Compromised account: Rohail

## Attacker
- Source Ip: 192.168.56.101 (Kali Linux)
- Tool used: Hydra
- Method: Dictionary-based password guessing

## Timeline
-23:29:02 - Successful login from 192.168.56.101 (Password cracked)
-23:29:04-23:29:05 - 5 failed password attempt from the same IP
- ( Note: Success and failure overlap because Hydra ran parallel tasks)

## Detection
The attack was identified by:
1. Reviewing /var/log/auth.log and spotting multiple "Failed password"
enteries from a single IP with in one second.
2. Running a custom python tool (brute force detector.py), which parsed the log and
flagged the source IP automatically.

##Analysis

A brute-force attack was detected from IP address 192.168.56.101, with 5 failed SSH login attempts recorded.
The investigation identified a successful SSH login following the failed attempts.
The compromised account was potentially exposed to unauthorized access, allowing the attacker to execute commands and access files based on the account's permissions.

##MITRE ATT&CK

Tactic: Credential Access
Technique: T1110 — Brute Force

##Impact

Severity: HIGH

The attacker successfully gained SSH access to the system using compromised credentials.
This could lead to unauthorized file access, command execution, and potential privilege escalation.

## Response Actions Taken

- Blocked the suspicious IP address using UFW.
- Terminated the unauthorized SSH session.
- Recommended an immediate password change for the affected account.
- Reviewed SSH authentication logs for additional suspicious activity.

## Recommendations

- Disable SSH password authentication and use SSH keys.
- Configure Fail2ban to automatically block repeated failed login attempts.
- Enforce strong password policies and unique credentials.
- Forward authentication logs to a centralized SIEM for monitoring and investigation.
- Monitor SSH login activity for suspicious access patterns.

## Analyst Conclusion

The incident highlights the importance of monitoring SSH authentication logs and implementing proper access controls.
Further monitoring is recommended to ensure the system remains secure.
