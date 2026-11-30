# Tech Lockdown investigation notes carried into Build 29

These notes preserve the user's observations from the earlier investigation; they are not a reverse-engineered explanation of Tech Lockdown's proprietary implementation.

## Observed on the Tech Lockdown test iPhone

- The device showed one **Tech Lockdown Device Management** MDM profile.
- The profile was signed by **Tech Lockdown LLC** (team identifier reported by the user: `FK5S263D3`).
- The inspected profile included `com.apple.security.pkcs12` and `com.apple.mdm` payloads.
- The MDM payload's reported AccessRights value was `8191`.
- Check-in and server URLs were under `https://mdm.techlockdown.com/...`.
- `CheckOutWhenRemoved` was reported as `true`.
- `PayloadRemovalDisallowed` was absent in the inspected profile.
- iMazing reported **User Removable: Yes**.
- The user reported that tapping **Remove Management** did not remove the management and that the device showed it was supervised by Tech Lockdown.
- Tech Lockdown support reportedly said the button does nothing because the service can “enforce the profile.” The exact mechanism was not disclosed or independently verified.

## Interpretation

The observed profile alone does not prove how Tech Lockdown prevented removal. In particular, the missing `PayloadRemovalDisallowed` key and iMazing's “User Removable: Yes” mean we must not claim that this particular local plist itself implemented Apple's ADE non-removable flag.

Apple's documented, supported route is supervised Automated Device Enrollment with the ADE profile response setting `is_mdm_removable=false`. The MDM service can then manage and remove its enrollment through the supported organization/server workflow. A server-side re-enrollment or other enforcement behavior may explain the reported Tech Lockdown experience, but we do not have enough evidence to reproduce that proprietary behavior or assert that it was the cause.

## KosherGuard starting point

The existing public repository's main branch is a **website category-filter staging project**, not an MDM server or iOS installer. Its README says no live settings, credentials, management dashboard, device data, production configuration, or deployment are included. Build 29 therefore must not silently represent the category-filter archive as an MDM installer.

The user's earlier KosherGuard setup also had no Apple MDM enrollment/push infrastructure: the installed local profile had DNS filtering and restrictions but no MDM payload, and could not receive server-pushed changes. That architecture must be replaced/extended with a real MDM service before an MDM installer can work.

## References

- Apple Developer Documentation — Profile / ADE response fields: https://developer.apple.com/documentation/devicemanagement/profile
- Apple Support — Prevent unenrollment from MDM: https://support.apple.com/guide/deployment-education/device-enrollment-configuration-options-edu02055d918/1/web/1
- Apple Support — Intro to device management and profile removal: https://support.apple.com/guide/deployment/intro-to-device-management-depc0aadd3fe/web
