# KosherGuard Build 29 — non-removable MDM enrollment (ADE)

**Status: engineering readiness package; not an installable MDM build.** This branch records the verified Apple enrollment path, Tech Lockdown observations, and a validator for the server-side Automated Device Enrollment (ADE) profile response. It deliberately does not claim that a manually installed `.mobileconfig` can make itself non-removable.

## Goal

Enroll an eligible, organization-owned, supervised iPhone into KosherGuard MDM so iOS prevents the user from removing the MDM enrollment profile. The Apple-supported control is the ADE profile response field:

- `is_supervised: true`
- `is_mdm_removable: false`

Apple documents `is_mdm_removable=false` as locking the MDM payload onto a supervised device. It is an ADE enrollment-profile setting, not a key that can be retrofitted into an ordinary manually downloaded configuration profile.

## What is and is not in this build

Included:
- Findings from the user's Tech Lockdown profile inspection.
- A validator for the ADE server's profile response, so a future KosherGuard ADE endpoint can reject a response that would permit unenrollment.
- A test fixture and unit tests for the validator.

Not included:
- An MDM server, APNs certificate, TLS endpoint, SCEP/ACME identity enrollment, device check-in/command queue, or Apple Business Manager/ADE token.
- A signed, device-specific enrollment profile or an iPhone installer.
- Any claim that this branch can lock the user's iPhone today.

## Required production components before an iPhone test

1. A KosherGuard MDM service with a public HTTPS enrollment/check-in endpoint and valid TLS.
2. A valid Apple Push Notification service (APNs) MDM certificate and device identity/certificate enrollment.
3. Apple Business Manager or Apple School Manager with the eligible device assigned to the KosherGuard MDM server.
4. An ADE profile served by KosherGuard with supervision enabled and `is_mdm_removable=false`.
5. The device must complete the supported ADE activation/enrollment flow. This is not achieved by installing a downloaded profile over an already-enrolled personal phone.
6. A management command/policy service that keeps configuration and restrictions in sync after enrollment.

For a personally owned iPhone that is not eligible/assigned for ADE, a manually installed MDM enrollment is not equivalent and cannot be promised to be non-removable. Do not erase or reset a daily-use iPhone as part of testing until ADE assignment, backup, and recovery have been verified.

## Validate the ADE profile response

The validator expects the JSON object returned by the ADE `Profile` endpoint (or an exported representation) and checks the exact enrollment flags. Example:

```json
{
  "profile": {
    "is_supervised": true,
    "is_mdm_removable": false
  }
}
```

Run:

```sh
python3 build-29/validate_ade_profile.py path/to/ade-profile-response.json
python3 -m unittest discover -s build-29/tests -v
```

The example is a test fixture only. A passing validation does not prove that the device is assigned in ABM/ASM, that the MDM server is reachable, or that enrollment succeeded on an iPhone.

## Acceptance criteria for a real Build 29 installer

- ADE server returns a supervised, non-removable enrollment profile.
- iPhone Setup Assistant enrolls the device with KosherGuard MDM.
- Settings shows KosherGuard device management and iOS does not offer a successful user unenrollment path.
- MDM check-in and APNs delivery work after reboot and network changes.
- KosherGuard can install, update, and remove its own managed restrictions through authenticated MDM commands.
- A documented recovery/organization-release procedure exists for legitimate owner/admin recovery.

Until those criteria are met, Build 29 is a validated technical direction and guardrail—not an iPhone installer.
