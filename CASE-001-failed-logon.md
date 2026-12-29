# Case #001: Failed Logon Investigation

**Analyst:** Muhammad Rohail Majid  
**Date:** 2026-12-05  
**Severity:** Low  
**Classification:** Benign (Pending evidence validation)  
**MITRE ATT&CK:** T1110 — Brute Force (Investigated, not confirmed)

## 🚨 Alert

Windows Security Event ID 4625 (An account failed to log on) was identified during security log investigation.

## 🔍 Investigation

Retrieved Windows Security event details using PowerShell:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 1 | Format-List
```

Reviewed the source address, logon type, account information, failure status and caller process.

## 📋 Evidence

| Field | Value | Assessment |
|---|---|---|
| Time | 2026-12-05 11:39:03 | Observed event time |
| Source Address | 127.0.0.1 | Localhost / loopback |
| Logon Type | 2 | Interactive logon |
| Subject Account | ROHAIL-PC$ | Computer account |
| Sub Status | 0xC0000380 | Smart-card incorrect PIN |
| Caller Process | svchost.exe | Windows system process; requires context verification |

## ✅ Findings

- Source address 127.0.0.1 indicates a loopback address rather than a remote network IP.
- Logon Type 2 indicates an interactive logon attempt.
- The retrieved event alone does not establish a brute-force pattern.
- Sub Status 0xC0000380 corresponds to STATUS_SMARTCARD_WRONG_PIN.
- The caller process should be validated using its full path and surrounding event activity.
- Additional events should be reviewed to determine whether repeated failures occurred.

## 🎯 Verdict: BENIGN — No Brute Force Confirmed

The available evidence suggests a local interactive authentication failure.

No evidence in the examined event establishes remote brute-force activity.

The exact authentication mechanism should be confirmed before attributing the failure to Windows Hello.

## 🛡️ Recommendations

- Review additional Event ID 4625 records.
- Check for repeated failures involving the same account.
- Investigate unexpected remote source addresses.
- Correlate failed logons with successful logons (Event ID 4624).
- Escalate if repeated suspicious authentication attempts are identified.

**Case Status:** Closed for initial review — No Brute Force Confirmed  
**Analyst:** Muhammad Rohail Majid
