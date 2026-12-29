# Case #003: Phishing Email — Prize Scam (Brand Impersonation)

**Analyst:** Muhammad Rohail Majid  
**Date:** 2026-12-29  
**Severity:** High (Malicious)  
**MITRE ATT&CK:** T1566.001 — Spearphishing Attachment / T1566.002 — Spearphishing Link (Phishing link)

## 🚨 Alert

An email claiming "You have won a YETI Bundle" and impersonating Ace Hardware was found in the spam folder. The email was investigated for potential phishing activity.

## 🔍 Investigation

- Extracted email headers using the "Show Original" feature.
- Reviewed SPF, DKIM, and DMARC authentication results.
- Examined sender domain and display name.
- Inspected the embedded URL.
- Checked available indicators of compromise (IOCs) using AbuseIPDB and VirusTotal.

## 📋 Evidence

| Field | Value | Assessment |
|---|---|---|
| Display Name | Ace Hardware® | Brand impersonation |
| From Domain | fluxchannel.pp.ua | Not an official Ace Hardware domain |
| SPF | PASS | Sender authorized by its own domain |
| DKIM | PASS | Message signed by sender's domain |
| DMARC | FAIL | Authentication alignment failed |
| To | me@aol.com | Recipient address |
| Subject | You have won a YETI Bundle ID#127383 | Prize scam indicator |
| Link | storage.googleapis.com/sisomalis/hansflik.html | Suspicious hosted URL |
| Sender IP | 162.254.84.65 | Observed sending IP |

## 🔎 IOC Reputation Check

| IOC | Tool | Result |
|---|---|---|
| 162.254.84.65 | AbuseIPDB | 0/100 reports |
| fluxchannel.pp.ua | VirusTotal | 0/93 detections |

## 🔍 Findings

- The display name impersonated Ace Hardware, while the actual sender domain was unrelated.
- SPF and DKIM passed for the sender's own domain. This does not establish that the sender is legitimate.
- DMARC failed, indicating authentication alignment problems.
- The message used prize-related language and a 60-second survey to encourage interaction.
- The embedded URL pointed to a suspicious page hosted on Google Cloud Storage.
- Reputation tools returned no detections at the time of investigation. A clean reputation score does not establish that an IOC is safe.

## 🎯 Verdict: MALICIOUS — Phishing / Prize Scam

The combination of brand impersonation, suspicious sender infrastructure, deceptive prize claims, and an untrusted destination URL supports a phishing classification.

**Analyst conclusion:** Reputation-based detection alone is insufficient. Email authentication, sender identity, URL analysis, and message behaviour must be considered together.

## 🛡️ Recommendations

- Block or quarantine the sender domain after confirming the organization's security policy.
- Submit the suspicious URL to Google's abuse reporting process.
- Preserve the original email and headers for further investigation.
- Monitor for similar messages using the same sender domain or infrastructure.
- Educate users not to trust unsolicited prize notifications or enter personal information on suspicious websites.

**Case Status:** Closed — Malicious  
**Analyst:** Muhammad Rohail Majid
