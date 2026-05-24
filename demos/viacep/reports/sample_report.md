# ViaCEP API — QA Report

**Generated:** 2026-05-20 14:32 UTC
**Agent:** Luan Bonomi / ai-qa-lab
**API:** https://viacep.com.br

## Summary

| Total | Passed | Failed | Pass Rate |
|-------|--------|--------|-----------|
| 10 | 8 | 2 | 80% |

## Results

| ID | Scenario | Expected Status | Actual Status | Result |
|----|----------|-----------------|---------------|--------|
| TC001 | Valid CEP — formatted with hyphen | 200 | 200 | ✅ PASS |
| TC002 | Valid CEP — unformatted (no hyphen) | 200 | 200 | ✅ PASS |
| TC003 | Valid CEP — returns erro field as false or absent | 200 | 200 | ✅ PASS |
| TC004 | Non-existent CEP — valid format but no result | 200 | 200 | ✅ PASS |
| TC005 | Too short — 7 digits | 400 | 400 | ✅ PASS |
| TC006 | Too long — 9 digits | 400 | 400 | ✅ PASS |
| TC007 | Special characters in CEP | 400 | 200 | ❌ FAIL |
| TC008 | Letters only | 400 | 400 | ✅ PASS |
| TC009 | Empty string | 400 | 404 | ❌ FAIL |
| TC010 | All zeros — structurally valid but likely non-existent | 200 | 200 | ✅ PASS |

## Findings

- [TC007] Special characters in CEP: Expected HTTP 400, got 200 — the API silently strips non-numeric characters from the input before lookup, returning a valid response for "13140-77@" instead of rejecting it. This is a lenient input parsing behavior worth flagging for downstream consumers who assume strict format enforcement.
- [TC009] Empty string: Expected HTTP 400, got 404 — an empty path segment causes the server to return a 404 Not Found rather than a 400 Bad Request. The distinction matters for error-handling code that branches on status codes: callers treating 4xx uniformly will handle this correctly, but code that only checks for 400 will miss this case.

## Methodology Note

This report was generated using an AI-augmented QA methodology.
Test scenarios were designed to cover the full input surface of the API:
valid inputs, boundary cases, invalid formats, and non-existent resources.
The same methodology is applied in production QA for financial services
and healthcare systems where coverage gaps carry operational risk.
