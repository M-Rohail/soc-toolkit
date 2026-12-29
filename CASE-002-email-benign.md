# Case #002: Suspected Phishing Email — Ruled Out

**Analyst:** Muhammad Rohail Majid  
**Date:** 2026-12-29  
**Severity:** Informational (Benign)  
**MITRE ATT&CK:** T1566 (Phishing) — Ruled Out

## 🚨 Alert

A promotional email titled "Visit Saudi, a Spectacular Land" was found in the spam folder.

The email was investigated to determine whether it was a phishing attempt or a legitimate marketing email.

## 🔍 Investigation

The full email headers were extracted using Gmail's "Show Original" feature. Sender authentication, domains, and embedded links were reviewed to identify potential phishing indicators.

## 📋 Evidence

| Field | Value | Assessment |
|---|---|---|
| From | Wego <travel@email.wegoemails.com> | Brand-consistent |
| SPF | PASS (192.174.85.185) | Authorized sender |
| DKIM | PASS (email.wegoemails.com) | Signed, unaltered |
| DMARC | PASS | Policy aligned |
| Reply-To | contactus@wego.com | Legitimate Wego domain |
| Return-Path | spmailtechno.com (SparkPost) | Legitimate bulk-email provider |
| Links | track.wego.com → wego.pk | Legitimate, no lookalikes identified |

## ✅ Findings

- All three email authentication checks (SPF, DKIM, and DMARC) passed.
- Sender domains were consistent with the Wego brand.
- The Return-Path was associated with a bulk email delivery service.
- No credential harvesting indicators, suspicious urgency, or malicious attachments were identified.
- The email was assessed as legitimate promotional content.

## 🎯 Verdict: BENIGN — Legitimate Marketing Email

The investigated email was determined to be a genuine promotional email rather than a phishing attempt.

The message was unwanted but not identified as malicious.

## 🛡️ Recommendation

- No security remediation is required.
- The user may unsubscribe from promotional emails.
- The alert can be closed as a phishing false positive.
- Email authentication checks should continue to be used during future investigations.
