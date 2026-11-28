# HUB6 Broadcom DHD wireless architecture

**The pinned public HUB6 profile selects DHD and contains station configuration and connection code. No running SR213A station connection was observed.** Build guards and runtime roles materially limit what can be inferred. [S02–S08, S34; confidence: high static observations, unknown target operation.](../evidence/SOURCES.md)

## Profile and exact reference interface map

`SKYSR213_PORT` selects the `skysr213` / `dhd` driver profile, with HUB6 product strings. The HAL Makefile selects the Broadcom platform implementation. [S02, S37; high source confidence, exact target release match unknown.](../evidence/SOURCES.md)

| Band | OS interface | Logical VAP index | Reference purpose | Bridge / VLAN fields |
|---|---|---:|---|---|
| 2.4 GHz | `wl0.1` | 0 | `private_ssid_2g` AP | `brlan0` / 100 |
| 5 GHz | `wl1.1` | 1 | `private_ssid_5g` AP | `brlan0` / 100 |
| 2.4 GHz | `wl0.2` | 2 | `iot_ssid_2g` AP | `brlan9` / 101 |
| 5 GHz | `wl1.2` | 3 | `iot_ssid_5g` AP | `brlan10` / 101 |
| 2.4 GHz | `wl0.7` | 12 | `mesh_backhaul_2g` AP | `brlan6` / 0 |
| 5 GHz | `wl1.7` | 13 | `mesh_backhaul_5g` AP | `brlan7` / 0 |
| 2.4 GHz | `wl0` | 14 | `mesh_sta_2g` station | Empty bridge field / 0 |
| 5 GHz | `wl1` | 15 | `mesh_sta_5g` station | Empty bridge field / 0 |

Source: S02 lines 341–350; **high confidence as a reference table**. The bridge/VLAN columns are source-table values, not verified live VLANs. All eight rows are definitions, not proof that eight interfaces exist or are active simultaneously. Empty station bridge fields do not establish routed WAN operation.

## Radio candidates

| Band | Evidence-backed candidate | Why it is a candidate | What remains unknown |
|---|---|---|---|
| 2.4 GHz | BCM43684 | Manufacturer pairs BCM63158 with BCM43684 in a generic platform announcement | Whether this band uses it, chip revision, bus IDs, stream count and firmware. S38, S40; **low target confidence** |
| 5 GHz | BCM43684 | Same generic companion-radio evidence | Whether this band uses it, revision, number of physical radio devices and calibration. S38, S40; **low target confidence** |

No second exact radio part was identified in the bounded SR213-specific code trace. DHD and `wl` naming do not supply chip IDs. Nearby Broadcom part numbers are not added as candidates without a target-specific reason. Scoped Linux/OpenWrt searches did not establish BCM43684 support; their negative results are not exhaustive support proofs. [S02, S21, S39; high scope observation, target driver availability unknown.](../evidence/SOURCES.md)

## Source trace

```mermaid
flowchart TD
    A["OneWifi policies"] --> B["Wi-Fi HAL"]
    B --> C["nl80211 connection path"]
    B --> D["Broadcom platform hooks"]
    C --> E["Matching DHD driver"]
    D --> E
    E <--> F["Radio firmware"]
    E --> G["Connection events"]
    G --> A
```

This diagram summarizes public reference control paths and required components; it is not a captured production-router process graph. [S03–S09, S37; high source trace, conditional driver/firmware integration.](../evidence/SOURCES.md)

| Step | Observed code behavior | Source / confidence |
|---|---|---|
| Select policy | Names beginning `mesh_sta` map to extender service; `mesh_backhaul` maps to gateway backhaul service | S07 lines 349–375; high reference |
| Create station VAP | HAL validates/maps VAPs, removes station from an existing bridge, reads optional four-address configuration and updates interface type | S04 lines 1634–1647; S05 lines 10264–10338; high reference |
| Set vendor fields | Broadcom platform stores interface/mode and station SSID, AKM, cipher, PMF and credential fields through vendor NVRAM APIs | S03 lines 2545–2558, 2755–2811; high reference; **not commands run here** |
| Apply SR213 enable state | SR213-specific pre-create hook translates AP/station enable fields into vendor BSS-enable state | S03 lines 2842–2886; high reference |
| Choose upstream BSS | `wifi_hal_connect()` requires station mode and either accepts a BSSID-bearing candidate or selects a strongest matching-SSID scan entry | S04 lines 1159–1211; high reference |
| Request connection | Normal non-emulator/non-Banana-Pi branch builds `NL80211_CMD_CONNECT` with SSID, BSSID, frequency and security data | S05 lines 12346–12532; high reference; no driver acceptance observed |
| Authenticate / report | Security/EAPOL helpers and connection-event callbacks feed state back into higher-level logic | S05, S06; high reference; not a completed handshake test |
| Retry / validate IP | Mesh extender state machine calls connect/disconnect, uses timers, checks DHCP-status information and can reconnect | S08; high reference; role/build dependent |

The large emulator/Banana-Pi supplicant branch and its initialization guard are not evidence of how a Sky production build initializes every station. The normal connection path and its build guards were inspected separately. The SDK, HAL and hostap versions must match. [S04–S05, S37; high source distinction.](../evidence/SOURCES.md)

## AP + station concurrency: what is and is not established

The reference map and Broadcom per-VAP `_mode` handling express a design with AP and station roles. However, the explicit `platform_set_apsta()` function occurs inside `MLO_ENAB`; its call during pre-initialization is likewise guarded. The file defines that flag locally for an XB10/Wi-Fi-7 combination and comments that some other platforms supply it externally. The inspected code does not establish that a HUB6 build enables this branch. [S03 lines 81–84, 477–1017, 1042–1053; high static confidence.](../evidence/SOURCES.md)

Therefore **simultaneous AP/STA on SR213A remains unknown**. Required evidence includes exact build flags, driver interface-combination capabilities, firmware mode, channel constraints and a separately authorized operational test. Generic mac80211 interface documentation describes principles, not DHD capability. [S03, S23; high boundary, unknown target concurrency.](../evidence/SOURCES.md)

## Mesh and wireless backhaul

Gateway backhaul APs and extender uplink stations are different service roles. Reference station activation also depends on OneWifi device/network role and Ethernet-backhaul policy. Existence of a gateway's mesh AP does not mean its station service is enabled. [S07–S09, S41; high reference role distinction, target role configuration unknown.](../evidence/SOURCES.md)

The extender service comments that a mesh agent owns a DHCP client across station interfaces and suppresses some unrelated-interface disconnect events. Its DHCP self-check is skipped for specified Multi-AP modes. Thus the mesh policy is not a turnkey standalone WAN manager. Optional `EASY_MESH_NODE` code adds a Multi-AP backhaul information element; that does not prove this production hub uses EasyMesh rather than another controller integration. [S05 lines 11615–11633 and 12502–12504; S08 lines 2217–2223 and 2323–2325; high source confidence.](../evidence/SOURCES.md)

The separately named station-manager app is a skeleton at the inspected revision: event/deinit functions return success, while initialization delegates to app initialization. Real retry evidence comes from the extender service, not the app's name. [S10; high reference confidence.](../evidence/SOURCES.md)

## Driver and firmware dependencies

The public HAL needs libhostap, libnl, crypto and Broadcom platform hooks; the platform uses vendor ioctl/iovar headers and NVRAM interfaces. It still needs the correct DHD kernel implementation, cfg80211/nl80211 behavior, bus support, radio firmware and board calibration/regulatory data. Exact firmware filenames and radio revisions were not established. [S03, S21, S37; high dependency observation, target component set unknown.](../evidence/SOURCES.md)

`dhd`, `brcmfmac`, `brcmsmac` and `b43` are not interchangeable compatibility claims. Neither copying a production `.ko` to a different kernel nor copying RDK userspace libraries to a different libc has been shown workable. Firmware and vendor components also require their own availability and redistribution checks. [S12–S13, S21, S27–S29; high engineering boundary, no target portability demonstration.](../evidence/SOURCES.md)
