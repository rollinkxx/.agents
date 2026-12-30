# Official references (read 2026-12-30)

Every statement in `SKILL.md` comes from these pages. Re-check before declaring an app
compliant; requirements change.

## 1. VpnService — developer.android.com/develop/connectivity/vpn

- "To prepare the app to become the user's current VPN service, call
  `VpnService.prepare()`. If the person using the device hasn't already given permission
  for your app, the method returns an activity intent. ... If your app is already
  prepared, the method returns `null`. Only one app can be the current prepared VPN
  service. Always call `VpnService.prepare()` because a person might have set a different
  app as the VPN service."
- "Protect the service with the `BIND_VPN_SERVICE` permission so that only the system can
  bind to your service. Advertise the service with the `android.net.VpnService` intent
  filter so that the system can find your service."
- "`establish()` method returns null if your app isn't prepared or somebody revokes the
  permission."
- "Your VPN service can be started in the following ways: your app starts the service —
  normally because a person tapped a connect button; the system starts the service
  because always-on VPN is on."

## 2. Foreground service types — developer.android.com/develop/background-work/services/fgs/service-types

- "`specialUse` — Permission to declare in your manifest: `FOREGROUND_SERVICE_SPECIAL_USE`;
  Constant to pass to `startForeground()`: `FOREGROUND_SERVICE_TYPE_SPECIAL_USE`; Runtime
  prerequisites: None. Covers any valid foreground service use cases that aren't covered
  by the other foreground service types. In addition to declaring the
  `FOREGROUND_SERVICE_TYPE_SPECIAL_USE` foreground service type, developers should declare
  use cases in the manifest ... they specify the `<property>` element within the
  `<service>` element. These values and corresponding use cases are reviewed when you
  submit your app in the Google Play Console."
- "If your app targets Android 14 or higher, you'll need to declare your app's foreground
  service types in the Play Console's app content page (Policy > App content)."
- The same page documents `ForegroundServiceTypeNotAllowedException` for a mismatched
  type.

## 3. Android 16 behavior changes — developer.android.com/about/versions/16/behavior-changes-16

Used to check new targetSdk behaviour. The page also defines "local network" in a way that
excludes VPN connections, which matters when writing routing rules.

## Not verified

The Play policies specific to VPN apps (VPN usage declaration and Data safety
requirements) were **not** read from their official pages in this session. Before
submitting, open Play Console > Policy > App content and the Data safety documentation and
adjust the checklist in `SKILL.md`. Do not treat that checklist as complete without this
step.
