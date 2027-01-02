## Unreleased - 2027-01-02 release queue maintenance

- Removed the verified 1.14.34 release from the pending validation queue.

## [1.14.34] - 2027-01-02

- [Forever 1.14.34](distribution/releases/1.14.34/release-notes.md) updates Group Finder and Whispers for build 71619. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10823305) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.34) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/53268887353).
- Release checks recognize the reviewed Forever whisper parser test and retain the previous client test revision.

- Remove hover tooltips from Find Groups, Refresh, Stop and the dungeon selector.
- Limit Mark all read to the current view, keep the final inbox page full and cancel held actions when they become unavailable.
- Redesign Whispers with newest-first rows, class filtering, unread indicators, sender history and optional rate-limited Auto Who on arrival.
- Remove hover tooltips from Tank and Heal while retaining one-click whispers.
- Remove hover tooltips from Group Finder location pins while keeping one-click Who.
- Ignore duplicate listings and retain Who answers for matching players when a roster update omits their zone or level. Refresh does not extend the five-minute zone lifetime.
- Use official listings only. Find Groups and Refresh share a button. Stop clears results and retains filters. Removed recruitment chat, sound and wording settings.
- Click a Group Finder or Whispers location pin once to submit a Who lookup without pressing Enter.
- Pause Group Finder while grouped. Click Tank or Heal to immediately whisper "Need tank?" or "Need heals?" respectively.
- Show Group Finder roster zones with manual Who refresh, filter underlevel listings by dungeon and fill four missing Forever level ranges.

## [1.14.33] - 2026-12-31

- [Forever 1.14.33](distribution/releases/1.14.33/release-notes.md) doubles the tank HUD health and spell progress bars to 4 px without changing row size. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10784072) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.33) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/53056641105).

## Unreleased - 2026-12-31 release queue maintenance

- Removed the verified 1.14.32 release from the pending validation queue.

## [1.14.32] - 2026-12-31

- Published [Forever 1.14.32](distribution/releases/1.14.32/release-notes.md). The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10777484) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.32) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/53011605590).
- Each tank threat row shows enemy health in cyan. Timed casts and channels temporarily replace the same line with amber progress. The HUD handles late spell details, hidden names and missing cast IDs.
- Confirmed totems no longer occupy a row or a waiting slot. Enemies with an unknown creature type remain eligible.

## Unreleased - 2026-12-31 release queue maintenance

- Removed the verified 1.14.31 release from the pending validation queue.

## [1.14.31] - 2026-12-31

- Published [Forever 1.14.31](distribution/releases/1.14.31/release-notes.md) with separate active rolls and loot History, a 50-result limit and tank threat fixes for large pulls. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10774524) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.31) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/52993609486).

## Unreleased - 2026-12-31

- Skip retired loot votes on refresh, restore fewer rosters from large saves
  and preserve verified winners when choice details are damaged.

- Clarify how Heals handles threat events, assigns rows and updates target markers.

- Fix full threat stacks skipping newly engaged enemies or leaving a vacancy during a combat update.

- Keep the last 50 completed loot rolls in History. Active rolls stay separate.

- Reduce tank threat work during large pulls and sustained combat while keeping all visible warnings current.

- Reduce repeated loot lookups and keep History steady during live votes. Fix stale scrolling, interrupted resizing and idle timer recovery.

- Show active rolls in a wider loot panel, keep completed drops in History and hide the empty live panel after 60 seconds.

- Removed the verified 1.14.30 release from the pending validation queue.

## [1.14.30] - 2026-12-30

- Published [Forever 1.14.30](distribution/releases/1.14.30/release-notes.md) with refreshed dungeon listings, shared loot columns and earlier BoE warnings. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10756199) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.30) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/52881944989).

## Unreleased - 2026-12-30

- Check for BoE warnings as soon as a roll opens and avoid rebuilding the loot panel when item details arrive.

- Highlight confirmed Bind on Equip items in gold until you roll or pass in Forever. Preview the warning in the loot UI test.

- Keep loot tracking active during temporary item or clock failures. Protect restored rolls from party changes and reduce work when scrolling or resizing the loot panel.

- Forever loot shows party names once, keeps player columns across replacements and highlights confirmed wins in gold. Crowded rosters use wrapped names.

- Refresh dungeon suggestions on View and use matching level ranges for chat headings and listing order. Connect Sunken Temple and Stratholme wording to live activities.

- GroupAlert shows matching destinations and both offered support roles, flags solo players below the suggested range and retries missing dungeon names after login.

## Unreleased - 2026-12-27 release queue maintenance

- Removed the verified 1.14.29 release from the pending validation queue.

## [1.14.29] - 2026-12-27

- Published [Forever 1.14.29](distribution/releases/1.14.29/release-notes.md) with automatic dual-spec settings, Warrior stance cooldowns and fewer redundant combat updates. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10667791) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.29) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/52212221939).

## Unreleased - 2026-12-27

- Forever 1.14.28-dev.10 fixes delayed dual-spec switching and login recovery in Keybinds and Heals. Switching discards unfinished moves. Both addons preserve unrecognized spec data.
- Forever 1.14.28-dev.9 switches Keybinds and Heals automatically with the active talent group. Existing settings copy once at dual spec unlock. Both specs reset together for the selected addon.

## Unreleased - 2026-12-24

- Forever 1.14.28-dev.8 logs startup and reload milestones in DEV. It requests level 1 taint logging when off, preserves higher levels and prints the verified status once per UI startup.
- Forever 1.14.28-dev.7 starts Heals at player login to avoid queuing aura callbacks during UI loading. Combat protection and late loading remain supported. Reviewed the fresh Forever 71619 export. Native crash prevention is unverified.
- Heals, Keybinds, Essentials and Group Alert recognize the reviewed 71619 build at startup. Capability checks remain in place.

## Unreleased - 2026-12-21

- Forever 1.14.28-dev.6 adds Warrior G for Berserker Stance from Defensive and Berserker Rage in Berserker. G and 3 keep their gray icons and individual countdowns across the stance change.

- Forever 1.14.28-dev.2 shows Intercept's icon and cooldown on Warrior default 3 in Battle and Defensive Stance. Pressing 3 still selects Berserker Stance.

- Forever 1.14.28-dev.1 groups Heals combat updates by unit and reuses unchanged cleanse actions. Keybinds avoids redundant artwork and idle timer updates and guards restricted cooldown data. Battleground testing remains open.

## Unreleased - 2026-12-20 release queue maintenance

- Removed the verified 1.14.28 release from the pending validation queue.

## [1.14.28] - 2026-12-20

- Published [Forever 1.14.28](distribution/releases/1.14.28/release-notes.md) with per-character dungeon choices, a single target bar and fewer secure button updates. The [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10478328) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.28) downloads [matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/50670919795).

## Unreleased - 2026-12-20

- Forever 1.14.27-dev.7 avoids reinstalling unchanged Keybinds drivers during spellbook updates and combat transitions.
- Forever 1.14.27-dev.6 corrects shared dungeon ranges, delayed suggestions, saved choices and official whisper eligibility.
- Forever 1.14.27-dev.5 groups dungeons by suggested level. The feed follows your level until you choose specific dungeons.

## Unreleased - 2026-12-19

- Forever 1.14.27-dev.4 fixes dungeon matching, saved selections awaiting discovery, and stale picker and whisper clicks.
- Forever 1.14.27-dev.3 adds per-character dungeon selection for chat alerts and official groups, with silent matches for ambiguous requests.
- Verify the current Forever 71542 export and update the startup notices in Heals, Essentials, Group Alert and Keybinds for 1.14.27-dev.2.

## Unreleased - 2026-12-18

- Forever DEV removes the target-of-target bar in all group modes. The selected target keeps its position and healing clicks.

## Unreleased - 2026-12-17 release queue maintenance

- Removed the verified 1.14.27 release from the pending validation queue.

## [1.14.27] - 2026-12-17

- Published the [Forever 1.14.27 changes](distribution/releases/1.14.27/release-notes.md) to [CurseForge](https://www.curseforge.com/wow/addons/apogee-party-health-bars/files/10400158) and [GitHub](https://github.com/notify353/ApogeeForever/releases/tag/v1.14.27). [Both public archives matched the approved package](https://github.com/notify353/ApogeeForever/actions/runs/50216918932).

## Unreleased - 2026-12-17

- Forever DEV.22 restores range updates after combat zoning, refreshes player and target values on arrival, and combines roster aura refreshes.
- Forever DEV.21 keeps the player bar visible in raids and battlegrounds and updates target and target-of-target values immediately on selection changes.
- Forever DEV.20 adds Wheel Down alongside Wheel Up for Defensive Stance from Battle and Berserker. Defensive Wheel Down still uses Thunder Clap and Cleave.
- Forever DEV.19 adds Battle Stance on 1 and Defensive Stance on 2 and Wheel Up in Berserker Stance. Battle and Berserker lose the default spells on F, Shift Wheel Up, Shift Wheel Down and Ctrl Wheel Up. Defensive Stance and custom bindings are unchanged.
- Verified the refreshed Forever 71427 export and updated the startup notices.

## Unreleased - 2026-12-13

- Forever DEV.18 keeps long or permanent effects off the priest shield countdown and narrows it to Weakened Soul where permitted.

## Unreleased - 2026-12-11

- Forever DEV.17 reduces repeated combat work in Heals, Group Alert and Essentials.
- Forever DEV.16 reduces duplicate Keybinds HUD work and removes per-press flash timers.
- Forever DEV.15 binds Defensive Shield Slam to Shift Wheel Up while keeping T idle.
- Forever DEV.14 leaves unassigned Defensive T and Shift+T idle without targeting or attacking.
- Forever DEV.13 assigns Defensive Stance R to Disarm and T to Shield Slam.
- Forever DEV.12 assigns Defensive Stance Q to Concussion Blow and R to Shield Slam.
- Forever DEV.11 moves Battle Shout from F to Shift Wheel Down in Defensive Stance only.
- Forever DEV.10 uses short two-column rows for default spell tooltips in Keybinds.
- Forever DEV.9 shortens Keybinds default hints and highlights learned Wheel Up spells.
- Forever DEV.8 adds native spell descriptions, binding details and learned wheel combinations to default spell tooltips while configuring Keybinds.

## Unreleased - 2026-12-10

- Forever DEV.7 assigns Defensive Stance T to Disarm and Ctrl + Mouse 4 to Victory Rush.
- Forever DEV.6 assigns Defensive Stance R to Concussion Blow and Ctrl + Mouse 4 to Disarm.
- Forever DEV.5 removes automatic standalone Defensive Cleave. Unmodified Wheel Down retains the Thunder Clap/Cleave combination.
- Forever DEV.4 removes Heroic Strike from the automatic Defensive Stance Shift Wheel Up slot.
- Forever DEV.3 isolates the Defensive wheel macro limit to its stance and skips attached weapon swaps when all wheel spells are unavailable.

## Defensive Warrior bindings - 2026-12-10

Forever 1.14.26-dev.2 assigns Shield Slam to Defensive Q and uses Wheel Up to target at any time and attempt Bloodrage, Shield Block and Revenge in combat. Only the Forever Keybinds source pin advances. Chain the checked DEV installation from the December 9 combat fade receipt.

## Unreleased - 2026-12-09

- Forever DEV keeps the player and target frames visible during combat fade and recognizes reviewed build 71346.

## Unreleased - 2026-12-05 release queue maintenance

- Remove published and byte-verified 1.14.26 from the pending validation queue; preserve its immutable release selection and installed DEV candidate.

## [1.14.26] - 2026-12-05

- Add full-height healer party threat rails with clear icon spacing and coalesced updates.
- Combine Shield Block/Revenge on Warrior Defensive Q and Thunder Clap/Cleave on Defensive Wheel Down.
- Verify refreshed Forever 71309 API contracts and correct outdated build notices.
- Select the exact installed DEV.6 runtime; retain truthful limited native acceptance.

## Unreleased — refreshed API authority, 2026-12-05

- Verify current Forever71309 export and healer threat API contracts.
- Preserve installed gameplay and historical release evidence.
- DEV1.14.25-dev.6 recognizes the verified build in four informational notices.

## Accepted healer layout and final sweep — 2026-12-05

Owner accepts DEV.4 visuals and requests final bug sweep/polish. DEV1.14.25-dev.5
coalesces same-frame threat events into one fresh five-recipient display pass,
without unrelated aura/target work. Derive inset from width; accepted layout,
clicks, settings and other pins stay unchanged. Current API review is still
deferred. Validate current source/generated packages with --offline and
--skip-frozen-regression, reusing this task's prior full frozen regression.
Inspect/install from healer-threat-sizing receipt into healer-threat-polish
backup. No PROD, game operation, private saves, enabled-state or publication.

## Healer rail sizing correction — 2026-12-05

DEV1.14.25-dev.4 corrects owner-reported tiny/misaligned indicators: colored
width10px at normal2x scale and full health/power row height. Reserve a dedicated
left gutter for food, buff, resurrection and dynamic catalog positions. Only
Heals changes; preserve threat semantics, secure recipients and other pins.
API review remains explicitly deferred. Run central offline source/generated
validation; reuse the unchanged frozen regression from this task's completed
validation/candidate-validation.json via --skip-frozen-regression. Inspect/install
chained from apogee-healer-threat-20261205 into a new healer-threat-sizing backup.
No game operation, private saves, PROD, enabled-state or publication changes.

## Unreleased — 2026-12-05

- Prepare checked DEV1.14.25-dev.3 with healer party aggro indicators.
- Current-client API review is explicitly deferred until after local installation.
- Preserve the installed Warrior combinations and unchanged Era/release pins.

## Unreleased - 2026-11-30 Thunder Clap and Cleave

- DEV1.14.25-dev.2 pairs automatic Defensive Wheel Down Thunder Clap with queued
  Cleave using native no-toggle syntax. Keep Shift Wheel Down Cleave alone and
  the owner-accepted Q combination. Native queue/cooldown acceptance is pending.

## Unreleased - 2026-11-30

- DEV1.14.25-dev.1 pairs Shield Block and learned Revenge on automatic Defensive
  Stance Q, preserving manual assignments and Wheel Up Revenge.
- Validate the shared compiler and paired input in source and generated families;
  retain native casting/taint acceptance as pending.

## Unreleased - 2026-11-28 release queue maintenance

- Remove published and byte-verified1.14.25 from the pending release-validation
  queue; preserve its immutable selection and the installed DEV candidate.

## [1.14.25] - 2026-11-28

- Improve combat native-object access checks and interrupted fade recovery.
- Reduce repeated target aura work and suspend stale loading/cleanup callbacks.
- Preserve secure bindings while restoring self-buff displays after loading.
- Include the merged buff-range filtering and usable-buff recommendation fixes.
- Publish the exact reviewed DEV gameplay selection; native blocked-action acceptance remains pending.

## Unreleased - 2026-11-27 combat lifecycle sweep

- Prepare DEV1.14.24-dev.4: defer stale Keybinds rebuilds/native aura activation while leaving the world; preserve secure bindings and resume safely after entry/combat.
- Recover faded UI roots and interrupted transitions when native access returns during combat, without denied calls or repeated completed writes.
- Stop stale Heals range callbacks while suspended even if native aura teardown fails; keep errors observable and resume on world entry.
- Extend source/generated regressions; original native blocked-action cause remains unconfirmed.

## Unreleased - 2026-11-27 dungeon combat safety

- Prepare DEV1.14.24-dev.3: prevent fade hover/root and threat bootstrap calls on native objects that deny access, and preserve deferred UI alpha restoration.
- Avoid repeated target-of-target aura rebuilds during health/power/cast bursts; keep immediate health, fixed secure actions and alias recovery.
- Add source/generated PROD/DEV regressions and current native object-access authority. The owner's exact blocked-action source and native acceptance remain unconfirmed; Era and published selections stay unchanged.

## Unreleased - 2026-11-27 release queue maintenance

- Remove successfully published and byte-verified1.14.24 from the pending release-validation queue. Preserve its immutable release selection and the current DEV candidate.

## Unreleased - 2026-11-27 buff range sweep

- Prepare DEV1.14.24-dev.2: choose catalog recommendations from the final visible buff list after range/timer filtering, preserving accepted range behavior and strict recipients.

## Unreleased - 2026-11-27 buff range

- Prepare DEV1.14.24-dev.1: apply guarded spell-specific distance to buff reminders and manual choices when native range is unavailable. Preserve direct native results, self buffs, resurrection behavior, Era and historical release selections.

## [1.14.24] - 2026-11-27

- Prepare the owner-requested Forever release of taller party bars, full-thickness HoT lanes, yellow reverse-fill priest debuff progress, food/drink placement and fixed Freedom action.
- Remove the Other slot and fix Freedom combat tooltip refresh behavior.
- Bind exact source/package hashes with truthful limited native-test status; DEV runtime matches installed 1.14.23-dev.7.

## Unreleased - 2026-11-27 party-bar bug sweep

- Prepare DEV1.14.23-dev.7: keep Freedom tooltips open during routine combat health/aura refreshes; clear them at combat entry, loading and target changes. Suppress preview/loading hover, share fixed-recipient release-click setup and derive right-side geometry from the dispel order. Preserve progress bars and the removed Other slot.

## Unreleased - 2026-11-27 remove Other slot

- Prepare DEV1.14.23-dev.6: remove the native far-right Other debuff icon and its reserved width. Keep Magic, Disease, Poison, Curse and Movement/Freedom, plus the yellow in-health debuff countdown. Existing cleansing, tooltips and secure actions are unchanged.

## Unreleased - 2026-11-27 yellow debuff progress

- Prepare DEV1.14.23-dev.5: use opaque bright yellow for priest own-debuff progress against green health and white HoTs. Preserve reverse fill, native timers, filters and full bar thickness. No new API or data contract.

## Unreleased - 2026-11-27 debuff direction

- Prepare DEV1.14.23-dev.4: reverse only the priest own-debuff progress fill so it drains left to right from a fixed right edge. Keep HoT direction, native remaining-time timers, full bar thickness and taller health rows.

## Unreleased - 2026-11-27 taller health rows

- Prepare DEV1.14.23-dev.3: increase health height to fit three progress lanes at the original single-bar thickness. Preserve power height, width, font/icon sizes and tracking behavior. Owner reports the preceding priest debuff strip works; this resize awaits visual acceptance.

## Unreleased - 2026-11-27 priest debuff strip

- Prepare DEV1.14.23-dev.2 for owner testing: add a native own-debuff progress strip above priest Renew in the existing white-bar style. The broad untyped filter permits Weakened Soul but does not guarantee its identity or shield readiness. Preserve the Other icon, other classes and Era selection.

## Unreleased - 2026-11-27 party indicators

- Forever DEV: move food/drink left of party bars; add a fixed learned paladin Blessing of Freedom action between Curse and Other. Preserve existing cleanse types/timers and shift left-side buffs to avoid overlap.

## [1.14.23] - 2026-11-27

- Prepare the accepted DEV38 revisions for the owner-requested Forever release.
- Bind exact child pins, matching71139 authority, package hashes and scoped owner acceptance.
- Player notes cover auction-only upgrades, Loot and Group Finder UI, self-buff countdowns and Intercept.

## Unreleased - Auction tooltip cleanup

- Prepare DEV1.14.22-dev.38 isolating Forever AH advice from unrelated tooltip
  readers and unreadable ownership data. Move unused loot-role helpers into Era.
  Retain existing auction scoring, Loot tracking and Era package selection.

## Unreleased - Auction-house-only Forever upgrades

- Prepare DEV1.14.22-dev.37 restricting Stats advice to native auction listings.
  Keep auction filtering/ranking and Loot history/preview; remove the Forever
  instance loot-role setting. Classic Era retains its existing behavior.

## Unreleased - Group Finder final UI sweep

- Prepare DEV1.14.22-dev.36 fixing stale help after settings row rebuilds/hiding
  and adding disabled-View explanations without changing accepted styling.

## Unreleased - Restore Group Finder role colors

- Prepare DEV1.14.22-dev.35 restoring muted blue Tank and green Heal button fills
  while retaining the Modern style and existing interactions.

## Unreleased - Group Finder header spacing

- Prepare DEV1.14.22-dev.34 with text-measured Group Finder header spacing,
  equal pair/group gaps and balanced outer padding. Existing features retained.

## Unreleased - Group Finder control polish

- Prepare DEV1.14.22-dev.33 with clickable checkbox labels and subtle native
  pressed feedback; retain existing Group Finder layout and action guards.

## Unreleased - Group Finder UI sweep

- Prepare DEV1.14.22-dev.32 fixing lingering feed backgrounds during auto-hide/fade
  and checkbox labels that failed to dim with disabled controls. Keep Modern styling.

## Unreleased - Modern Group Finder

- Prepare DEV1.14.22-dev.31 with matching flat controls and neutral Modern styling
  across Group Finder results, dungeon/filter settings and whispers. No feature change.

## Unreleased - Modern loot spacing polish

- Prepare DEV1.14.22-dev.30 with balanced loot icon/header spacing, quieter rows
  and winner edges, and content-fitting height that retains the saved capacity.

## Unreleased - Modern loot palette

- Prepare DEV1.14.22-dev.29 matching the requested flat Modern visual language:
  cool charcoal, thin slate outlines, subtle rows and controls. Preserve the Slim
  bar layout, class/quality colors and every existing loot feature.

## Unreleased - Slim bar bug fixes

- Prepare DEV1.14.22-dev.28 for no-op grip clicks, missed-release cleanup, smaller
  screen fitting, and preview restart/position-reset cancellation. Preserve the
  accepted Slim bar styling. Review native display and UI-scale event contracts.

## Unreleased - Slim bar loot panel

- Prepare DEV1.14.22-dev.27: title-free header with reset/close controls, no win-count
  footer, and a bottom resize grip with saved viewing height. Preserve confirmation,
  TEST preview, party rows and scroll anchors. Add reviewed native reset-atlas source.

## Unreleased - single-line party loot

- Prepare DEV1.14.22-dev.26 with compact player spacing and bounded long-name
  allocation: up to five players stay on one line at the existing panel/font size.
  Full names remain on hover; larger rosters continue to wrap and scroll.

## Unreleased - full-party loot rows

- Capture full group identities per new drop, preserve missing members and pending
  snapshots, and accept late choices after completion. Mark unreported choices ?
  without guessing Pass or adding today's group to old loot. Prepare DEV1.14.22-dev.25.

## Unreleased - compact inline loot

- Use You first, class-colored first names and native roll icons; softly highlight
  the confirmed winner. Keep item details on hover and quality borders visible.
  Retain full player choices in new saved results. Prepare DEV1.14.22-dev.24.

## Unreleased - native loot quality resolution

- Fix neutral names/borders on named-quality links, support item metadata fallback and delayed data for older wins, and use native-format preview fixtures. Prepare DEV1.14.22-dev.23.

## Unreleased - loot icon quality borders

- Add thin native quality-colored icon outlines with a neutral fallback. Preserve the clean page scroller and icon artwork. Prepare DEV1.14.22-dev.22.

## Unreleased - page-style loot scrolling

- Replace card paging with a native clipped page and draggable right scrollbar; keep header/footer fixed and expanded choices inline. Prepare DEV1.14.22-dev.21.

## Unreleased - one scrolling loot list

- Combine current rolls, completed results and older saved wins into one list with a quiet run total; preserve reading position on new drops. Include native item-quality colors. Prepare DEV1.14.22-dev.20.

## Unreleased - loot quality colors

- Preserve native quality colors on loot names and history items; keep class colors and understated panel styling. Prepare DEV1.14.22-dev.19.

## Unreleased - retained loot cards

- Keep completed results and choices visible across reloads; remove expiry timers, preserve results through native history clearing, and allow preview alongside retained results. Prepare DEV1.14.22-dev.18.

## Unreleased - newest loot first

- Sort loot by newest initial detection; preserve position through choice/result updates and expanded-item reading. Prepare DEV1.14.22-dev.17.

## Unreleased - restrained loot palette

- Use one charcoal surface and subtle separators; remove decorative quality rails and winner fills. Keep class colors with muted choice labels. Prepare DEV1.14.22-dev.16.

## Unreleased - loot frame styling

- Match player/party frame typography, shadow and dark flat palette; add slim item-quality rails and quiet controls. Prepare DEV1.14.22-dev.15.

## Unreleased - loot preview badge

- Remove DEV from the loot panel; keep TEST only in preview. Prepare DEV1.14.22-dev.14.

## Unreleased - loot UI final sweep

- Bound long party-name summaries, clear stale winner/class tooltips and retain accurate disclosure hints.
- Prepare DEV1.14.22-dev.13; only Stats advances, using the unchanged reviewed native contracts.

## Unreleased - loot player classes

- Add native class colors to Need/Passed names, winners and history, with class text on hover.
- Prepare DEV1.14.22-dev.12; new wins retain optional class metadata, old records remain valid.
- Record the matching native class-color source; other child pins and Era stay unchanged.

## Unreleased - readable crowded loot

- Pin one-line raid choice summaries and paged Need/Passed player columns.
- Prepare DEV1.14.22-dev.11 using guarded native text measurement; other child pins and Era unchanged.

## Unreleased - compact loot UI polish

- Pin compact choice/name columns, muted waiting states, subtle controls and grouped repeat wins.
- Prepare DEV1.14.22-dev.10 with reviewed native button font binding; other source pins and Era stay unchanged.

## Unreleased - named loot passes

- Show NEED and PASSED names together, retain both on results, and expand crowded lists.
- Update mixed-choice and crowded preview fixtures; prepare DEV1.14.22-dev.9.
- Existing native API contracts, saved schema, other children and Era remain unchanged.

## Unreleased — step-through loot UI test

- Add Stats' Test loot UI button and five isolated manual preview stages using the real panel/model.
- Record matching native sample-tooltip source and prepare DEV1.14.22-dev.8; other children, Era and historical selections remain unchanged.

## Unreleased — loot recovery and browsing polish

- Pin Stats fixes for partial/empty loot snapshots, stable expanded rows and winner headings, history reading position, and isolated presentation cleanup.
- DEV1.14.22-dev.7 supersedes the uninstalled DEV.6 candidate; no new native API, other-child pin or Era changes.

## Unreleased — Forever loot panel

- Add the reviewed Stats loot panel, per-player run history and separate per-character DEV/PROD storage.
- Validate the same loot behavior against source and both generated Forever families.
- Preserve Era selections and immutable releases; native acceptance remains pending.

## Unreleased - scoped test workflow - 2026-11-26

- Add a baseline-backed focused validator for small Keybinds default changes.
  Reuse unchanged client/package coverage, retain source/generated DEV and package
  integrity checks, and require full validation for shared or unmapped changes.
- Consolidate seven repetitive Warrior-default suites into one mapping contract.
  Gameplay and installed DEV bytes are unchanged.

## Unreleased - Warrior Intercept default - 2026-11-26

- DEV 1.14.22-dev.5 makes Warrior key 3 select Berserker Stance from Battle or
  Defensive Stance, then Intercept in Berserker. Custom assignments take priority.

## Unreleased - release queue maintenance - 2026-11-26

- Retire already-published1.14.22 from the pending validation queue when advancing
  the development candidate. Preserve the published release and immutable selection.

## Unreleased - 2026-11-26

- DEV1.14.22-dev.4 enlarges self-buff countdown numbers and removes the s suffix.

## Unreleased - 2026-11-25

- DEV1.14.22-dev.3 extends native countdowns to all Keybinds self-buff reminders
  and greys active buff icons. Preserve the tested green-reminder isolation.

## Unreleased - 2026-11-25

- DEV1.14.22-dev.2 isolates optional Battle Shout countdown failures from the
  green reminder and HUD refresh. Add combined generated PROD/DEV regression.

## [Unreleased]

- Prepare DEV1.14.22-dev.1 with Battle Shout's native remaining-seconds display
  and amber warning below60 seconds. Retain saved reminder opt-outs and HUD rules.
- Review fresh Forever71139 authority and update reviewed-build notices; all260
  prior API references are unchanged. Historical releases and Era remain frozen.

## [1.14.22] - 2026-11-22

- Show the latest whisper per player in compact, aligned rows grouped by class.
- Add corner resizing, readable locations and a manual location pin replacing Who.
- Read available native sender levels and preserve guarded Reply/Invite actions.
- Accept learned Forever Penance in healing bindings with fixed friendly recipients.

## Earlier DEV preparation for 1.14.22

- Prepare DEV1.14.21-dev.6: accept learned Forever Penance ranks in healing mouse bindings with fixed friendly recipients. Preserve accepted Whisper DEV.5 and all other child pins. Add generated PROD/DEV Penance admission and secure-recipient regressions.

- Prepare DEV1.14.21-dev.5: polish Whisper row/header alignment, fit the location column to readable text, soften controls and normalize action font/padding. Preserve the working pin lookup and bounded grouped UI.

- Prepare DEV1.14.21-dev.4: replace the Whisper Who action with an icon-only unknown-location button and a readable known-location/refresh control. Preserve manual lookup, narrow-window access, safe click recipients and idle behavior.

- Prepare DEV1.14.21-dev.3: fix clipped whisper locations with a column that grows with the window and normal-sized row text. Preserve the inline layout, actions and narrow-window hiding.

- Prepare DEV 1.14.21-dev.2 with one latest whisper per player, compact class groups and aligned single-line player/message/actions. Hide location when narrow and add corner resizing with saved dimensions and a bounded reusable viewport.

- Prepare DEV 1.14.21-dev.1 with compact whisper rows, inline actions, expandable text and sender levels from native GUID metadata on arrival. Retain manual Who queries, class groups/filters, session privacy and idle fade.

## [1.14.21] - 2026-11-20

- Improve bag-item tooltip stability and avoid repeated errors and redundant refreshes.
- Always show all-role upgrades in bags and the character window; remove the Gear selector.
- Keep AH filters and dungeon loot roles independent; move the session loot fallback to Stats settings.
- Contain tooltip, auction and settings failures while retaining working guidance.
- Recognize the reviewed Forever71037 client without stale-review warnings.

## Earlier DEV preparation

- Prepare Forever DEV 1.14.20-dev.2: always show all-role bag/character upgrades,
  remove Gear selector state/hooks, keep AH role filters and dungeon loot rules,
  and move the session loot fallback to Stats settings. Remove cross-window
  refreshes and isolate optional settings failures. Native acceptance pending.

- Prepare Forever DEV 1.14.20-dev.1 with coalesced item-tooltip refreshes,
  exception-safe tooltip cleanup, and contained auction callback failures.
- Preserve other child pins, generated loading identities, and frozen releases.
  Native bag-click acceptance remains pending; no publication is implied.

## [1.14.20] - 2026-11-19

- Improve healing-click reliability when spell information is temporarily unavailable, and recovery across combat and loading transitions.
- Restore priest Magic debuff highlighting and cleanse clicks for both learned Dispel Magic ranks.
- With Vanguard learned, automatic Warrior key 1 casts Charge in Defensive Stance without switching stance. Manual assignments retain priority.
- Add class exclusions and playstyle filters for official multiplayer group listings in Dungeons settings.
- Add a compact, movable whisper window with Reply, Invite and Who actions, class headings and known level/location information.
- Show the whisper window when a new eligible message arrives, then fade it away after two minutes without another. Keep it above ordinary panels.
- Who prepares an editable lookup; press Enter to search. Matching results update the window whether WoW displays them in chat or the Who list.
- Improve whisper recipient safety, tooltip cleanup, filtering and listing-update performance. Messages remain session-only; class exclusions also apply to whispers.

For World of Warcraft Forever 1.60.1. Existing settings and manual key assignments are preserved. Native WoW chat remains unchanged.

## [1.14.19] - 2026-11-19

- Add opt-in, stance-independent Skull/Cross/Moon middle-mouse defaults, shown only while editing.
- Include focus sound muting/restoration and the reviewed Forever client updates.
- Preserve all existing resurrection, combat Rebirth and healing-range improvements.

## Unreleased - 2026-11-18

- Prepare editor-only Skull/Cross/Moon artwork; marker shortcuts remain active
  during normal play and combat. Manual overrides keep normal visibility.

## Unreleased - 2026-11-17

- Prepare opt-in Skull/Cross/Moon middle-mouse defaults with manual overrides.
- Review fresh Forever70959 authority and preserve the installed focus-sound update.

## Unreleased - Focus sound and Forever70938

- Prepare reload-safe Essentials focus muting in the checked DEV candidate.
- Verify fresh70938 exports and preserve historical release/build selections.
- Exercise focus sound lifecycle against generated PROD/DEV families.

## [1.14.18] - 2026-11-08

- Add all five Druid Revive and Rebirth ranks to DEV resurrection actions.
  Rebirth has a fixed secure button that remains available for combat deaths;
  both spells retain grey feedback on confirmed out-of-range checks.

- Dim/desaturate DEV resurrection icons on confirmed spell-range failures while
  preserving visible, working fixed-recipient clicks. No line-of-sight inference.

- Fix DEV resurrection detection using the owner's confirmed Forever spell
  classification: learned resurrection can report IsSpellHelpful=false.

- Keep DEV resurrection actions visible for released recipients regardless of
  unit range and bypass the target support frame's living-only parent gate.

- Prepare DEV resurrection buttons beside dead player rows, using the highest
  learned Priest, Paladin or Shaman rank and strict out-of-combat recipient clicks.

## Unreleased - own HoT countdown

- Fix unavailable healing-spell range feedback with spell-specific proximity and
  a distinct unknown fade; prepare Forever1.14.17 matching installed DEV.13.

- Correct stale unverified-build warnings in Keybinds, Essentials and Group Alert
  for the centrally reviewed Forever70862 client; gameplay and capability checks stay unchanged.
- Match buff-reminder countdowns to the large seconds-only debuff style and
  show automatic expiring-buff reminders only during the final60 seconds.
- Add pale-blue striped shield overlays showing all-caster damage protection on
  friendly health bars, including inward placement at full health. Preserve
  incoming healing, white HoT bars, names and native healing clicks.
- Style debuff timers with larger centered white digits and no seconds suffix;
  show the countdown only during the final minute, leaving longer effects unnumbered.
- Fix missing debuff countdowns caused by checking Blizzard's private secure
  mixins as addon globals. Check actual public container methods; correct the
  test fixture that had masked the fallback to the old timerless renderer.
- Review the owner's fresh70862 export: all244 prior references unchanged;
  include three additional timer/slot references. Install DEV with current
  API verification instead of the earlier export deferral; retain native-test limits.
- Add compact white outlined remaining-time labels to fixed debuff icons using
  native duration bindings; permanent effects stay unnumbered.
- Fix cleanse bindings remaining unavailable when layout preview auto-locks on
  combat entry or zoning enters combat; use a secure gate while preserving
  learned actions, and retain failed-startup cleanup.
- Replace Forever's separate cleanse artwork/debuff flow with fixed Magic,
  Disease, Poison, Curse and Other positions showing one native aura per type,
  native hover tooltips, matching learned-spell borders and secure cleanse clicks.
- Prefer the newest native aura instance within each type; keep positions stable
  during combat and preserve white HoT bars. Current-client native acceptance
  remains pending with the owner-requested export review deferral.
- Add separate white Druid Rejuvenation, Regrowth and Wild Growth bars in fixed
  lanes that fit below the name inside the existing health frame.
- Prepare white DEV own-caster Renew/Rejuvenation/Riptide duration strips on friendly Heals frames.
- Include all three Forever Shaman Riptide ranks while retaining white artwork and own-caster filtering.
- Allow an explicit owner-authorized local DEV API-review deferral while retaining
  package/receipt/loading/backup protections and recording unverified client status.

## [1.14.15] - 2026-11-06

- Release the verified Forever DEV changes: friendly-focus offensive routing and
  out-of-combat input-time re-follow; dead-target identity; level-ten dungeon UI;
  optional default-off quest-objective combat hiding; hidden unavailable damage
  data; and reviewed build70790 startup warnings.
- Exact source/API/package selection and truthful incomplete native acceptance
  are recorded in distribution/releases/1.14.15.

## Unreleased - composite stealth routing fix

- Correct druid caster-form actions being suppressed by Cat/Prowl's stealth
  guard; validate ordinary routing and exhaustive focus-layout guard agreement.
- Preserve existing follow safeguards and validate both generated families.

## Unreleased - focus follow bug sweep

- Fix physical re-follow being blocked after HUD dragging, unintended follow
  during weapon dragging, and follow reactivation during world transitions.
- Run the new regression fixture against generated PROD/DEV; preserve existing
  targeting behavior, loading structure, hidden damage row and release pins.

## Unreleased - focus spell re-follow

- Package input-time, out-of-combat re-follow only for friendly-focus spell routes.
  Keep ordinary inputs unchanged, observe native follow events, allow the approved
  single unknown-state attempt after loading, and preserve casts on follow failure.
- Exercise the feature in both generated families; preserve runtime loading paths,
  the existing focus targeting feature and hidden unavailable-damage row.

## Unreleased - friendly focus assist

- Integrate complete friendly-focus offensive targeting into the Forever DEV
  candidate, retaining the hidden unavailable-damage row. Guard invalid/stale
  routes, preserve editor safety and update intended-unit range presentation.
- Run source and generated family tests; leave Era and published releases pinned.
- Add explicit checked Forever live DEV updates with receipt, loading-graph,
  atomic replacement and rollback safeguards. No new runtime file is required.

## Unreleased - hide unavailable incoming damage

- Update the Forever DEV candidate to hide the Physical / Magic row when damage
  is empty, restricted or incomplete. Preserve valid percentages, Era and releases.

## Unreleased - source access diagnostics

- Verify the existing hosted source credential and pinned private commits before
  checkout, reporting authentication/access failures without exposing secrets.
  No credential, permission, package or runtime change.

## Unreleased - Forever launch compatibility 1.14.14

- Review the fresh Forever 1.60.1.70790 export and bind 244 API references.
- Preserve compatible gameplay and restricted-damage safeguards; retain exact
  historical release selections and the separate Era candidate.
- Prepare a Forever-only release with explicit owner authorization to skip
  native gameplay testing; source/package validation remains required.

## Unreleased - prepared Era 1.14.12 and Forever 1.14.13

- Enable instant quest text and A/D strafing through Essentials at login/reload,
  preserving later session edits and existing combat/rollback safeguards.
- Keep compatible features available across client/package version differences;
  validate actual native capabilities, family ownership and shared UI readiness.
- Make target actions independently available when another action is unsupported.
- Prepare separate normal Releases with exact source/API snapshots, player notes
  and current player guides. Preserve historical package hashes and installed DEV.
- Source and generated checks passed. Owner-reported acceptance is scoped to Era;
  separate Forever native and CurseForge-client acceptance remain unrecorded.
- Integration, push, tags and publication await immediate approval.

## Unreleased - client-specific public release preparation

- Add a canonical PROD package for Classic Era, preserving Era DEV bytes and
  all shared gameplay sources. Add separate hashed release selections and
  target-specific validation/publication for Era and Forever.
- Prepare Era1.14.10 and Forever1.14.11 as normal Releases; record early-release
  authorization separately from native testing. No local installation or reset.
- Review fresh Forever1.60.1.70685 authority; only the native nameplate settings
  rarity-icon option changed among the 239 references. API signatures unchanged.

## Unreleased - live Forever validation tooling

- Validate the future candidate against live Forever 1.60.1.70634 (`wowf`,
  `_forever_`, `Wow.exe`) with exact executable/export hashes and source pins.
- Retain explicit historical beta checks and the frozen release. Add live-client
  failure regressions and a combined validation command. Era, gameplay sources,
  generated addon bytes and installations are unchanged; native testing remains.

## Unreleased - merged-source release preparation

- Pin both isolated candidates and embedded shared UI to the merged child
  revisions. Era.26 package bytes stay identical; future Forever launcher.16
  includes the reviewed optional Stats tooltip hooks with its own inventory.
- Preserve the selected v1.14.9 release and native acceptance. No installation
  or publication; fresh matching Forever validation remains required.

## Unreleased - Era.26 auction tooltip lifecycle fixes

- Isolate the private item scanner from native equipped-comparison panels so
  scanning gear cannot hide the user's visible comparisons.
- Append guidance after normal auction rows' native per-frame refresh; support
  both normal browsing and dice view. Preserve Forever and saved settings.

## Unreleased - Era.25 auction equipped comparison

- Show native equipped-item comparisons while hovering filtered auction rows,
  including scrolling and tooltip refresh. No tooltip CVar changes.
- Preserve Forever pins, packages, installation, and existing Era settings.

## Unreleased - Era.24 Stats reliability audit

- Replace invisible Era role atlases with readable grouped role names. Filtered
  row tooltips use the selected auction role and follow scrolling/row changes.
- Ignore identical result refreshes, recover bounded pending comparisons after
  item data arrives, and cancel changed-row clicks between press and release.
- Contain cleanup failures, prevent duplicate startup, and clear stopped tooltip
  guidance. Use stricter API mocks and native font/event/scroll behavior checks.
- Keep the simple current-page filter, no automatic searches or purchases, no
  saved-data changes, and byte-identical Forever packages/installation.

## Unreleased - Era.23 simple auction filter

- Era filters upgrades by role on the current native page only. Remove budget,
  Select best and automatic page scanning; keep native Search and page controls.
- Verify a clicked listing against the current page before returning to native
  selection for manual bidding/buying. No addon-issued auction queries.
- Validate independent exact Era/Forever test checkouts, preserving the entire
  future Forever lock and package contents as well as frozen release pins.

## Unreleased - Era.22 tooltip refresh correction

- Render Stats recommendations after the tooltip's own native update and resize
  its bounds, fixing out-of-box text and a separate-frame refresh race in Era.
- Test repeated native rebuilds, item references, nested loot setters, hidden
  and cleared tooltips, repeated attachment and shutdown cancellation.
- Preserve all scoring, saved settings and frozen Forever runtime/pins.

## Unreleased - Era.21 auction startup correction

- Fix the missing Stats auction controls: the Era adapter now uses the public
  GetAuctionSort API rather than a Blizzard file-local helper.
- Verify refreshed 1.15.9.70576 authority: all 94 selected source files unchanged.
  Preserve historical 70003 locks/rollback and all frozen Forever pins.
- Generated regressions cover auction UI loading before and after Stats startup.
- Preserve native Search ownership across mouse frames; abandoned presses do
  not claim competing queries. No Forever runtime changes.

## Unreleased - Era Stats candidate

- Add a versioned five-component Era inventory with historical four-component
  package/receipt support. Stats depends on the same internal master UI.
- Run Stats loader contracts and generated Era/Forever gameplay suites; extend
  the matching Era tooltip/auction API evidence. No frozen Forever pin changes.

## Unreleased - hardening regression sweep

- Add 60 generated Era DEV and future Forever PROD/DEV startup edge cases:
  healthy/early/partial/queued/cleanup failures, immediate and combat-deferred
  startup, complete saved-state preservation, and shared-consumer isolation.
- No runtime or source-pin changes; Era.19 and future launcher.12 remain selected.

## Unreleased - targeted startup hardening

- Harden shared startup and cleanup in Era.19 and future Forever launcher.12; preserve frozen release pins and installed beta.
- Add one candidate validator with exact test-source pin checks, generated startup fault injection and explicit offline/native boundaries.

## Unreleased - position-reset preservation audit

- Test the generated menu through real Heals/Keybinds reset callbacks in Era DEV
  and future Forever PROD/DEV. Compare all non-position saved fields and healing/key
  action attributes; cover open/closed editors, repeated resets, drag release,
  combat/world guards, minimap-only isolation and separate family data.
- No runtime, package pin or installed-file changes required by this audit.

## Unreleased - position-only UI reset

- Pin shared Reset UI positions for Era.18 and future Forever launcher.11. Preserve all gameplay settings and the frozen Forever beta.

## Unreleased - concise healing tooltip

- Era.17 and future Forever use a two-line healing editor tooltip explaining
  default and manually assigned spell ranks.

## Unreleased - Classic bandage drop correction

- Era.16 recognizes standard bandages reported as generic consumables, fixing
  bag drops and the automatic Linen Bandage icon/action. Other generic items
  remain rejected. Carry the same guarded fix in the future Forever candidate.

## Unreleased - Linen Bandage healing default

- Isolated Era and future Forever candidates give Warrior, Rogue, Hunter, Mage
  and Warlock Linen Bandage on empty healing Left-click when defaults are enabled.
  Manual assignments win; item-information refresh includes automatic defaults.
- Preserve other component pins, saved settings and the installed/frozen Forever beta.

## Unreleased - left-click healing defaults

- Era.14 adds starting-heal defaults for Druid and Shaman alongside Priest and
  Paladin, using the highest learned rank only in an empty left-click slot.
  Remove automatic right-click shields; preserve all manual assignments.
- Prepare the same future Forever policy without changing the installed beta.

## Unreleased - combat-only explosive bindings

- Era.13 requires combat for supported Keybinds explosive item assignments,
  including Solid Dynamite, with manual or at-player aiming. Ordinary items
  and authored macros remain unchanged. Prepare the same future Forever policy.

## Unreleased - minimap tooltip removed

- Era.12 removes the shared minimap hover tooltip; retain click controls, drag,
  saved position and editor border. Prepare the same future Forever behavior.

## Unreleased - internal UI and master switch

- Era.11 embeds shared UI in the top-level Apogee addon, removes its separate
  checkbox, and makes that top-level checkbox a required master for all children.
- Preserve gameplay settings and selections; reset only minimap position.
  Require closed-client migration with verified backup and full restart.
- Prepare the same future Forever behavior offline; frozen beta/pins unchanged.

## Unreleased - combined minimap controls

- Era.10: left-click toggles available editors together; right-click opens a flat
  component-settings menu and position reset. Preserve drag, state and combat guards.
- Prepare matching future Forever source; keep its frozen installation and pins.

## Unreleased - shared launcher bug sweep

- Extend generated-package coverage to the real shared Settings owner and
  dependency startup lifecycle; no additional runtime changes from this pass.
- Era.9 clears externally dismissed native menus before Blizzard reuses their
  pooled frames. Launcher cleanup cannot close another addon's replacement menu.
- Reject mismatched shared-support API/package/family metadata and incomplete
  runtime service before component startup, and revalidate each runtime chunk.
- Extend generated Era and future Forever tests; frozen Forever remains unchanged.

## Unreleased - shared launcher

Era.8 adds required Apogee UI shared support and one green minimap launcher.
Source/API/persistence/installation details and native checklist: distribution/era/LAUNCHER.md.
New support requires closed-client installation and full restart. The separate
future-launcher.lock.json prepares Forever source without changing frozen pins
or its installed beta. No publication or native acceptance is implied.

## Unreleased - Era pre-combat error suppression

- Pin Era.7 checked-error suppression in and out of combat with accurate settings labels and full clean-account startup tests. Keep saved choices, visible useful-error defaults and Forever's combat-only behavior unchanged.
- Add the owner-authorized explicit Era live-update option for prior verified installations with unchanged runtime paths/loading contracts; retain atomic backups and reject the option for Forever.

## Unreleased - Era archive comparison sweep

- Pin Era.6 party debuff/cleansing artwork and Classic main-menu/quest-tracker fading fixes. Record archive comparisons, current API evidence, generated regressions and frozen Forever preservation.

# Unreleased - Era combat error defaults

- Pin native-name combat error defaults and the owner-approved once-only Era choice reset. Preserve useful/unknown feedback, history, global switches, later choices and frozen Forever pins; retain the pending Group Finder fix.

# Unreleased - Era Group Finder

- Correct the initial Era Group Finder assessment with fresh native load-on-demand and API evidence. Pin the Era-only removal of forced unavailable behavior; retain shared gameplay, loading safeguards and frozen Forever pins.

# Unreleased - Era bug sweep

- Use atomic file replacement for closed-client Era installs so interrupted writes retain a recoverable old/new file. Preserve existing Forever transaction defaults and guards.
- Pin the Era-only Keybinds cursor guard fix and add failure-injection coverage.

# Unreleased - isolated Classic Era candidate

- Add separate four-module Era DEV pins, fresh API evidence, private-adapter packaging, client admission, checked installer target and reversible recovery. Preserve all Forever pins and default package bytes.
- Add generated Era regressions and a reproducible test runner; native user acceptance remains pending.

## Unreleased - Target action alignment

- Place target action icons inside the right edge of target health, matching role icon size and spacing with reserved name space.

## Unreleased - Target action spacing

- Raise the target action icons four screen pixels closer to their target bar.

## Unreleased - Shared target action range

- Show the three target actions together only when native Follow and inspection availability/range checks pass.

## Unreleased - Icon-only target actions

- Remove labels and the wide strip background; center three evenly spaced action icons beneath the target bar.

## Unreleased - Smart buffs

- Consolidate Heals Follow, Inspect and Talents into a compact labeled target-only strip; remove party-row copies and buff-dependent positioning.

- Prefer Kings for Paladin tanks, with Wisdom as the learned fallback.

- Replace Heals Buff reminders with learned-spell Smart, Manual and Off controls across classes. Keep Paladin suggestions and tune them for five-player dungeon roles.

## Unreleased

- Fix stale Forever70790 startup warnings across Heals, Keybinds, Essentials and Group Alert; test generated PROD/DEV warning behavior against the live reviewed build.

- Package default-visible quest objectives with an independent Essentials combat-hiding option, upgrade/reset checks, and generated PROD/DEV coverage.

- Package the dungeon panel level-10 visibility rule with generated PROD/DEV transition checks.

- Package selected dead-target identity/status fixes and generated PROD/DEV regression coverage; preserve friendly-focus and re-follow improvements.

- Move party Follow/Inspect/Talents to a muted left-side group that shifts
  outward around buff suggestions and expanded choices.

- Add Inspect Talents beside party Follow/Inspect, opening the native talent
  tree after matching inspection data arrives. Keep muted styling/combat hiding.

- Make party Follow/Inspect icons smaller and muted, and hide them completely
  in combat while keeping adjacent controls in place.

- Add Follow and Inspect beside party-member cleanse controls outside combat.

- Essentials now suppresses checked errors only in combat, with actionable errors
  visible by default. Defaults restores all convenience and learned-error choices.

- Restore confirmed dungeon wording Defaults without resetting alert preferences or discovery history.

- Simplify Dungeons settings to predefined wording checkboxes per dungeon. Keep background discovery and saved history; archive personal additions without applying them. Remove editing tabs and reset actions. - incoming damage comparison

- Add the Essentials compact combat-only Physical/Magic incoming-damage split, reset each fight.


# Changelog

## [Unreleased]

- Separate the three local Blizzard-export contracts from portable release checks;
  retain full local coverage and reject changed contract classifications.

## [1.14.9] - 2026-10-20

- Add Smart, Manual and Off buff controls across classes, with learned-spell suggestions and Paladin guidance for five-player dungeon roles. Prefer Kings for Paladin tanks, falling back to Wisdom when needed.
- Keep healing and buff clicks on their selected recipient; unavailable or invalid recipients no longer fall back to casting on yourself.
- Fade only health bars and their text for confirmed out-of-range unmodified left-click spells. Buffs keep their own range display; non-casting and bandage bindings use nearby-player range.
- Add compact Follow, Inspect and Inspect Talents icons inside the target health bar. They appear together for eligible nearby players and hide during combat.
- Show the party leader crown beside assigned role icons outside combat, and improve two-digit level labels.
- Show mana above form power only on your own druid player bar. Party, target and target-of-target rows use their active power.
- Add a per-fight Physical/Magic incoming-damage display above the Apogee player health bar, including damage from all sources.
- Suppress selected gameplay errors only during combat and keep actionable errors visible by default. Apply the new error defaults once to existing accounts; later choices remain saved. Defaults restores convenience and error choices.
- Simplify Dungeons settings to predefined wording checkboxes with confirmed wording Defaults. Preserve exclusions, discovery history, alert preferences and archived personal additions; personal additions remain inactive.
- Improve reviewed dungeon phrases and preserve Blizzard's multilingual roster fonts.
- Remove the temporary Focus health diagnostic.
- Reload after updating. The one-time error-default update is intentional; review your error choices in Settings if you previously customized them.

## [1.14.8] - 2026-10-18

- Filter auction upgrades with a dice on/off switch, optional gold cap, and optional role selection. All roles are included by default.
- Use native Armor and Weapons categories to narrow results. Other categories clearly disable upgrade filtering while remembering your choices.
- Preserve filtering settings when switching categories and prompt for a new Search before showing results.
- Click Select best after choosing a specific native equipment slot and role. Purchases remain manual.
- Rank Warrior and Paladin tank shields by Armor, then Stamina and defensive tie-breakers.
- Rank Warrior tank melee weapons by Weapon DPS within the current shield, two-handed or trained dual-wield setup, preserving hand restrictions.
- Show only stats that actually increase in upgrade explanations.
- Reload after updating. Existing settings are preserved.

## [1.14.7] - 2026-10-17

- Add one per-character Enable default spells toggle in the Keybinds settings group, off initially for existing and new characters.
- Enable or disable automatic Keybinds and Heals spells without moving or replacing custom assignments.

## [1.14.6] - 2026-10-17

- Support the reviewed Forever 1.60.1.70450 client build.
- Default Warrior F to Battle Shout in every stance, preserving custom assignments.
- Enable Battle Shout self-buff reminders by default; remember explicit off and ready-highlight choices.
- Bind Up Arrow to native Auto Run at login/reload through Essentials.

## [1.14.5] - 2026-10-12

- Remove the retired Tank and standalone Auction addons from DEV as well as
  PROD packages. Keep the five active addons and their settings unchanged.

- Exclude the class-color strip from healing clicks and reserve its full height
  for buff controls on every class, absorbing other mouse buttons safely.

- Hide recipient buff options outside the buff spell's range and restore them
  after movement, including manually expanded options.

- Recognize unlisted buff ranks by their client-localized names across supported
  class reminders, including group variants, to protect existing foreign buffs.

- Preserve buffs from other players until they expire, preventing refresh suggestions that would replace a more powerful version. Other blessing types remain selectable.

- Heals: click anywhere on a player's class-color strip to show buff options on the left, including active buffs for recasting or replacement. Click again to restore reminders. Available outside combat only.
- Show buff reminders below two minutes remaining, with compact outlined timers inside the icons. Refreshing a buff hides its reminder again.
- Reload after updating. Existing settings are preserved.

## [1.14.4] - 2026-10-11

- Group settings under Apogee with Dungeons, Essentials, Heals and Keybinds pages. Align text and tab styling and remove the unnecessary Keybinds scrollbar.
- Give Heals and Keybinds minimap buttons matching tooltips. Right-click opens settings; right-button dragging moves the button without triggering a click.
- Remove automatic Priest and Paladin spell defaults. Saved assignments and existing Warrior defaults remain.
- Add learned-spell Defensive Warrior defaults: 5 Intimidating Shout, R Disarm, T Victory Rush, X Last Stand, C Shield Wall and Ctrl+Mouse4 Concussion Blow. Saved assignments retain priority.
- Ignore the global cooldown for Keybinds dimming, hiding, countdowns and readiness reminders while respecting individual spell cooldowns.
- Carry confirmed missing self-buff reminders into combat until a readable successful player cast of the matching spell family. No combat aura queries are used.
- Show Heals target-buff suggestions only for friendly players. Party buffs, target health and cleansing remain unchanged.
- Refresh startup warning baselines for the reviewed Forever 1.60.1.70338 client.
- Reload after updating. Existing settings are preserved.

## [1.14.3] - 2026-10-05

- Keep keyboard actions working while Shift is held, including keys with existing game Shift bindings. Mouse-button and wheel modifier actions remain unchanged.
- Add a pulsing green highlight when a spell is ready, with enough resources and applicable range checks. While editing, right-click a spell and enable Highlight when ready.
- For self buffs, select Self-buff reminder (out of combat) from the spell's right-click menu while editing. Highlight only when the buff is missing and the spell is ready with enough resources.
- Reload after updating. Existing settings are preserved.

## [1.14.2] - 2026-10-04

- Keep Vanguard Charge and other saved spell assignments working when a learned rank replaces the previous rank.
- Remove stale startup warnings from Heals, Keybinds and Group Alert on the reviewed Forever 1.60.1.70205 client.
- Reload after updating. Existing settings are preserved.

## [1.14.1] - 2026-10-04

- Prioritize Healing Power for healers and Spell Power for caster damage, with Intellect breaking ties.
- Include Defense Rating for Bear and Warrior tanks, and compare shield Block Rating and Block Value separately.
- Prevent incomplete weapon DPS or ambiguous item stats from creating misleading upgrades; retain confirmed role results while other comparisons are unavailable.
- Refresh upgrade tooltips after profession skill changes.
- Reload after updating. Existing settings are preserved.

## [1.14.0] - 2026-10-04

- Show upgrades for all supported roles outside dungeons and raids, with native role icons matching the dice size.
- Filter gear guidance by role while the character window is open; closing it restores normal guidance.
- Start each auction visit with All roles and allow independent role filtering.
- Fix repeated auction loading requests and flickering results; keep confirmed upgrades visible while data loads.
- Reload after updating. Existing settings are preserved.

## [1.13.0] - 2026-10-03

- Make non-mana enemy threat backgrounds transparent while retaining blue mana backgrounds.
- Keep unselected threat indicators gray and the selected enemy indicator gold.
- Preserve party names and levels during range fading, remove range-status labels, and use a forty-yard fallback when the first healing slot cannot provide range.
- Remove the experimental Heals raid-marking feature.
- Fix spellbook assignment of talent-overridden spells, including Vanguard Charge, and retain stable assignments across talent changes.
- Reload after updating. Existing settings are preserved.

## [1.12.0] - 2026-10-03

- Fix assigned weapon sets in Keybinds and simplify action execution while preserving
  default key assignments and saved weapon choices.
- Remove class-specific automatic spell combinations and buff hiding from Keybinds;
  assigned spells now use the shared action options.
- Fix blue backgrounds for mana enemies in the Heals threat meter and improve
  responsiveness by combining event bursts and avoiding redundant updates.
- Add the Essentials Disable Loss of Control Alerts setting, enabled by default
  to keep those alerts off.
- Reload after updating to activate the changes. Existing settings are preserved.

## [1.11.0] - 2026-10-03

- Add an optional compact tank threat meter with eight stable enemy rows, center-origin
  bars, mana-type backgrounds, and a clear marker for your selected enemy.
- Track your Sunder Armor stacks, Thunder Clap, and Demoralizing Shout with compact
  icons that appear only while the matching debuff is confirmed active.
- Preview the threat layout solo with Threat demo, or capture combat readings with
  Threat checks. Enable the meter in Heals settings and keep enemy nameplates visible.
  The percentage bar is a relative display, not a prediction of when aggro will be lost.
- Show Stats gear upgrades above your current level while retaining other equipment
  restrictions, including guidance on AtlasLoot tooltips.
- Reload after updating. Existing settings are preserved; the threat meter stays
  off until enabled.

## [1.10.0] - 2026-10-02

- Add a dice toggle to show auction upgrades for your role, with progressive results,
  automatic loading of additional search pages, and visible checking/completion states.
- Select a session fallback role beside the auction dice or below the character
  window. Assigned group roles take priority and keep both selectors synchronized.
- Keep auction browsing responsive with bounded item checks, loading retries,
  timeout recovery and cancellation. Preserve native item and purchase navigation.
- Reload after updating; restart WoW if the new auction modules are not discovered.
  If a legacy Apogee Auction copy remains enabled, disable it to use Stats filtering.

## [1.9.0] - 2026-10-01

- Add Stats gear guidance to native item tooltips: NEED during loot rolls and
  UPGRADE elsewhere, with a compact role-and-stat explanation.
- Use native group roles automatically, with a session-only fallback selector
  below the character window for solo use.
- Compare armor by primary attributes and damage weapons by weapon DPS while
  preserving tank shield setups and conservative class/role eligibility.
- Stats replaces Auction in the public package. Auction and Tank remain DEV-only.
  Update through CurseForge; existing addon preferences are preserved.

## [1.8.0] - 2026-10-01

- Auction now supports all nine classes, with role-specific personal loot guidance
  and matching auction browse filters. Clear upgrades show ROLL NEED; known
  tradeoffs and talent-dependent benefits show POSSIBLE UPGRADE.
- Improve loot recommendations for conditional Paladin and Priest stats, conflicting
  tooltip values, role changes and equipment updates.
- Add an optional tank threat stack to Heals. It starts off; enable **Tank threat
  stack** in Heals settings. Existing explicitly saved choices are preserved.
- Fix addons incorrectly rejecting the current Forever client. Native Forever
  identification and interface revisions no longer trigger the old version gate;
  required API checks remain in place.
- Expand regression coverage for party compositions, role changes and auction
  results. Reload after updating; restart WoW if new Auction modules are not found.

## [1.7.0] - 2026-09-28

- Filter auction browse results to Roll Need or Need + Possible Upgrades for your
  selected Paladin or Warrior role.
- See how many items are checked and whether more search results remain, with a
  prominent Load more results button and automatic late-item-data recovery.
- Preserve exact auction item variants and native result interactions while
  evaluating upgrades in small batches.
- Keep the Classic auction background contained within the results panel.

## [1.6.0] - 2026-09-28

- Add Warrior Tank and Damage loot guidance, including one-hand/shield tanking,
  two-handed damage and existing dual-wield setups.
- Show personal upgrades for the selected role regardless of group composition.
  Clear gains show ROLL NEED; recognized stat tradeoffs show POSSIBLE UPGRADE
  with the compared item and stat changes.
- Recognize useful upgrades into empty slots and compare either ring slot.
  Rings, necklaces and other supported slots use the same role-specific rules.
- Remove weapon-speed restrictions from recommendations. Displayed weapon DPS,
  damage per hit and role-relevant stats still determine the comparison.
- Fix Tank shield recommendations when defensive tooltip data is incomplete.
  Unknown effects and incomplete item data remain conservative blockers.

## [1.5.0] - 2026-09-28

- Add Apogee Auction with gear guidance for Paladin Healing, Damage and Tank.
  Choose the role in settings, including while solo. Clear upgrades show the
  Need dice icon, ROLL NEED and concise stat gains; uncertain items stay quiet.
- Recognize healing effects and auction item variants, compare weapons and
  shields, and keep special effects and stat tradeoffs conservative.
- Add consistent top-right Defaults buttons to Auction, Heals, Keybinds,
  Essentials and Group Alert. Each confirms its reset scope; existing position
  and settings resets are combined, while collected Group Alert history remains.
- Match Auction settings to the Apogee dark panel and add the Apogee icon.
- Fix Heals target names in dungeons and remove Battle Shout from pre-group
  buff reminders.

Supports World of Warcraft Forever 1.60.1. Auction currently evaluates Paladins;
other classes are not evaluated. Existing PROD and DEV settings remain separate.

## [1.4.0] - 2026-09-27

- Add class-aware pre-combat buff choices and helpful suggestions to Heals.
  Paladins can choose lasting blessings and their own aura; other classes gain
  supported upkeep such as Mark, Fortitude, Intellect, armor, aspects and shouts.
- Show native debuffs and learned cleansing buttons beside player, party and
  friendly target bars. Cleansing icons brighten for matching debuff types.
- Add food and drink tooltips with a centered countdown, plus native weapon
  enchantment displays for Rogue, Shaman and Warlock.
- Match side icons to the settings tiles, with contained borders and clear
  spacing between stacked rows. Improve target-bar placement, names and casting
  displays without increasing the bars' size.
- Set Paladin Keybind defaults to Hammer of Justice on Mouse 4, Holy Strike on 1,
  and Judgement on 3. Existing custom assignments remain unchanged.
- Move Keybinds keyboard, weapon, wheel and mouse grids left by one tile spacing,
  including a one-time adjustment of saved grid positions.

Pet cleansing, weapon-coating application and additional special group interactions
remain outside these new controls. Native class abilities remain available normally.

Supports World of Warcraft Forever 1.60.1. Reload the UI after updating.

## [1.3.0] - 2026-09-27

- Apply Essentials defaults at login/reload: Alt+wheel camera zoom, B for all bags,
  Auto Loot, Sound and Sound in Background enabled, and Toggle Sound shortcuts cleared.
  Later native edits remain usable until reload.
- Show managed settings and shortcuts in the Native game defaults tab. Highlight the
  selected tab with gold text and an underline, and improve footer spacing.
- Give Essentials, Keybinds, Heals and Group Alert matching dark settings backgrounds.
- Allow newly learned inventory-full errors by default; preserve saved suppression choices.
- Default Warrior Q to learned Shield Block in Defensive Stance, preserving custom
  assignments and other stance defaults.
- Remove the Thank You feature and its controls while preserving saved settings.
- Public downloads now include Heals, Keybinds, Group Alert and Essentials. Tank is
  excluded from this package and remains available in DEV.

Supports World of Warcraft Forever 1.60.1. Reload the UI after updating.

## [1.2.0] - 2026-09-26

- Add target and target-of-target bars with matching widths, smaller NPC names, and a clear target-of-target label.
- Use your healing mouse assignments, including bandages, on both target bars. The game applies normal target, range and spell restrictions.
- Highlight the matching Healing Mouse binding when clicked, using the same blue feedback as Keybinds.
- Place Healing Mouse below the default Mouse grid and simplify Heals settings.
- Give Heals and Keybinds matching Reset positions and Factory reset buttons at the bottom of settings. Both work outside combat without editing mode; factory reset asks for confirmation and affects only the current character.

Existing assignments and custom positions are preserved. Use Reset positions to apply the new default layout.

## [1.1.1] - 2026-09-26

- Add bandage assignments to the healing editor.
- Arrange the default Keybinds HUD neatly left of the character, with Weapons, Keyboard and Wheel aligned and Mouse below. Reset Grid Positions restores this layout without clearing assigned actions.
- Add an option to hide spell artwork except while editing, while keeping bindings and click targets active.
- Update Warrior defaults: Shift+wheel-down uses Cleave; Defensive Stance uses wheel-up for Revenge, wheel-down for Thunder Clap, Ctrl+wheel-down for Demoralizing Shout, F for Battle Shout, Mouse Button 4 for Shield Bash and Shift+Mouse Button 4 for Throw.
- Preserve saved custom assignments and positions when updating.

Supports World of Warcraft Forever 1.60.1. Reload the UI after updating.

## [1.1.0] - 2026-09-24

- Place Healing Mouse beside the Weapons header with a small gap, while preserving custom positions and independent use.
- Show healing range feedback for each recipient and the spell assigned to plain left-click.
- Evenly space the Heals, Keybinds and Tank minimap buttons along the rim. Right-drag positions last for the session and reset on reload. Tank uses a shield icon.
- Preserve living hostile targets for managed attacks and acquire an enemy only when the current target is invalid.
- Improve Paladin cooldown defaults, seal choices and tooltips. Hide the seal strip in combat; gray target-required cooldown icons when no target is selected.
- Add learned Might reminders, optional Wisdom reminders and native spell tooltips, with one blessing prompt per recipient.
- Default Keybinds' “Hide unusable spells in combat” off while preserving saved choices. Clarify the per-character factory reset and its confirmation.
- Default Essentials to Never adjust camera and show enemy nameplates, with opt-out settings.
- Show the shared Apogee icon for Heals and the addon group in the AddOns list.
- Prevent forbidden click-handler warnings from the rejected Purify control. Combat Purify remains unavailable.

Supports World of Warcraft Forever 1.60.1. Reload the UI after updating.

## [1.0.0] - 2026-09-24

- Introduce Apogee Forever for World of Warcraft Forever 1.60.1.
- Bring together Apogee Heals, Keybinds, Group Alert, Essentials and Tank in one download, with individually configurable modules.
- Group the modules under Apogee Forever in the AddOns list.
- Replace the previous all-in-one addon. Legacy profiles and Dungeon Guide are not included in this edition.

## [0.51.0] - 2026-09-13

- Fixed newly saved weapon sets sometimes being published by WoW before their ignored slots were finalized, leaving the set hidden from Apogee; creation now verifies and repairs the native set on the next frame, and entering the name of an incompatible existing set offers an explicit two-click conversion.
- Replaced general equipment loadouts with a focused Main Hand and Off Hand weapon-set workflow: Manage → Weapons now provides simple save, equip, update, and delete controls; action rows use a compact Weapon picker; armor and Ranged/Relic slots are never included; and legacy all-gear action attachments are discarded without changing their spells, items, macros, sounds, or bindings.
- Added a full Maraudon Dungeon Guide with five route chapters, purple and orange entrance guidance, quest events, dangerous plant and slime pulls, the Scepter shortcut, all bosses and summons, and automatic target marking.
- Excluded hostile totems and wards from Threat Control's aggro monitor so they no longer consume enemy rows or affect nameplate coverage.
- Made pre-pull Dungeon Guide marks stay staged within documented boss and add encounters while the player cycles targets, replacing an icon only for a stronger guide-ranked enemy, preserving manual owners across automatic resets, expiring abandoned staging after 15 seconds, and locking the result through combat.
- Audited all eight Dungeon Guides for ordinary Classic Era and TBC Anniversary groups: added omitted mana burners and encounter companions, corrected linked-boss kill order, and made Circle identify only the primary boss or encounter anchor.
- Added a full Zul'Farrak Dungeon Guide with four route chapters, dangerous-trash and boss marking, pyramid-event guidance, optional rares, and Gahz'rilla.
- Corrected Maraudon's Dungeon Board level range from 32-44 to its Classic 45-52 range.
- Removed Dungeon Book maps, map navigation, and their bundled image assets while preserving every written strategy chapter, automatic target marking, instance detection, and session-only chapter selection.

## [0.50.0] - 2026-08-30

- Added learned Warrior Bloodrage to Threat Control's six default cooldowns, with the longer situational Challenging Shout remaining available as an opt-in.
- Removed Threat Control's “Limited Coverage” helper text while retaining the compact `+N MORE` count for enemies beyond the five visible rows.
- Centered both Threat Control spell-icon lanes against the full player health-and-power stack so the left reminders and right cooldowns share one clean vertical axis.
- Anchored Threat Control by its player-status edge so enemy rows and overflow text expand downward without moving player health, power, maintained-effect reminders, or cooldowns on screen.
- Removed the ambiguous green borders from Threat Control cooldown icons and now dim abilities that are cooldown-ready but cannot be cast with the player's current Rage, Mana, Energy, or other power.
- Kept enabled Threat Control visible outside combat and with no observed enemies so player health, power, maintained effects, and selected cooldowns no longer disappear with the mob rows.
- Reduced Threat Control overhead by suspending full hostile-token and threat scans outside combat, eliminating static cooldown-icon rewrites and redundant maintained-effect polling, throttling whole-second countdown text, coalescing delayed cooldown sampling, and removing duplicate eligibility checks and obsolete preview code.
- Unified healthy-bar green across party frames and Threat Control: the player bar still progresses through yellow, orange, and red as health falls, while mob health strips now use that same healthy green without changing threat-state colors.
- Consolidated the standalone Target HUD into Threat Control: maintained-effect reminders now use the enemy-debuff styling in a right-to-left lane on the player bars' left, a new passive six-slot lane on their right tracks selected learned class and pet cooldowns with ready, cooldown, charge, and unavailable states, all controls share one Threat Control settings page, and the duplicate movable HUD, player-status renderer, position fields, capability entry, and tests were removed.
- Added the player's own health and active-power bars above and exactly aligned with the Tank Threat Control threat-meter column.
- Removed Tank Threat Control's lost-threat sound, including its setting, alert runtime, transition tracking, and profile preference.
- Fixed Tank Threat Control at its center-screen gameplay anchor and removed its drag and reset-position controls from settings.
- Split Tank Threat Control into left-side enemy names and right-side threat lines with a clear center channel over gameplay, keeping raid markers and footer status with the threat wing and widening the selected-target edge for visibility.
- Added a player-owned debuff lane to every observable Tank Threat Control enemy, showing aura icons, prominent centered stack counts, a fading pulse during the final five seconds, and compact overflow immediately beyond the current-target edge. Up to four rank-aware class anchors reserve consistent columns across mobs—Sunder Armor always occupies the Warrior's first slot—while other effects fill the remaining slots deterministically.
- Added a polished full-row threat stack to Tank Threat Control, pairing a taller threat meter with a clearly readable green live-health strip without narrowing the center gameplay channel.
- Replaced each Tank Threat Control health strip with live cast or channel progress while that enemy is casting, distinguishing interruptible amber casts from protected gray casts and restoring health immediately afterward.
- Removed combat hitching and stepped updates from Tank Threat Control by deduplicating mobs before threat work, caching stable debuff layouts, minimizing history copies and unit queries, coalescing threat refreshes, updating health/casts per enemy, and smoothly interpolating threat and active cast strips each frame.
- Fixed the Tank Threat Control preview cast repeatedly snapping backward by keeping one continuous demo timeline and briefly restoring the sample health bar between casts.

## [0.49.0] - 2026-08-30

- Swapped the Group Helper row lanes so DRINKING and THIRSTY sit next to the party frames while missing-buff icons occupy the outer-left column.
- Limited Group Helper's `pulling here` control to Warrior, Paladin, and Druid players, hiding it for classes that cannot tank.
- Made buff coverage resource-aware across Group Helper and party-frame reminders: Intellect and Divine Spirit now target every actual mana user while excluding non-mana members, and Wisdom, Salvation, and Sanctuary count as valid long-duration Paladin blessing coverage alongside Might, Light, and Kings.
- Listed every missing party member by name in Group Helper buff-icon tooltips instead of showing only the missing count.
- Vertically centered the Party Frames reset/default position on the right side of the screen with a 24px margin.
- Removed target-of-target party-frame surfaces while retaining the optional aligned immediate-target column for every player and party row.
- Moved Automatic Consumables to the right of the Shortcut Bar in a shared party-panel footer, matched the Shortcut icon inset, and right-aligned them so toggling Unit target bars does not move them on screen.
- Polished LFG Alerts to match the compact reminder HUDs with the same 326px footprint, neutral translucent rows, slim source-colored rails, restrained text hierarchy, and frameless Who and Whisper actions; preview-only actions now stay hidden.
- Redesigned the Target HUD as fixed 159px player-health and active-power wings around a clear 64px center gap, moved its default to lower center, and docked prioritized Target Effect reminders to grow right-to-left from the health wing without shifting either bar; existing profile positions reset once for the new layout.
- Showed every supported configurable HUD preview throughout Settings at its saved gameplay position, with page switching changing controls only; the full Dungeon Board and Dungeon Book remain separate windows.
- Stopped opening the Blizzard Spellbook when add-on settings are opened and removed the minimap button's secure Spellbook delegation.
- Refreshed party frames with roomy 36px health rows, 6px power strips, class identity rails, collision-safe names, rounded health percentages, and restrained dead/offline/range states while preserving the 200px panel footprint and existing accessories.
- Added a default-on compact 140px party-frame companion that shows GUID-mapped `DRINKING` checks at any mana percentage when proven by an aura, sub-75% `THIRSTY` checks otherwise, observed-aura countdowns, and provider-aligned missing-buff indicators for Priest, Mage, Druid, and Paladin coverage. Fortitude, mana-user Intellect, Mark, and recognized blessings are immediate; Divine Spirit is session-evidence-gated. Clicking either mana status says `mana up`, clicking any missing-buff icon says `buff up`, and only the always-available out-of-combat charge icon remains above the rows to say `pulling here`. Missing-member counts use small neutral stack badges. Every message requires a physical click; the helper never whispers, infers drinking from mana movement, or sends from events or timers, and combat yields the reserved area to threat.
- Turned Frames → Party Frames into an interactive WYSIWYG five-player demo with only Out of combat and Combat states; Out of combat is the default and demonstrates drink states plus the live Priest Fortitude/Spirit, Mage Intellect, and Druid Mark provider-row indicators together. Group Calls retain their real one-click `/say` behavior without redundantly echoing sent chat in Settings, while secure party-frame actions remain suppressed and cannot cast.
- Condensed Group Helper command, drink-status, and missing-buff tooltips to short single-purpose explanations.

## [0.48.0] - 2026-08-09

- Added polished Keyboard, Mouse Wheel, Mouse Buttons, Consumables, and Shortcuts headers to the live action HUD while add-on settings are open.
- Added configuration-only key legends to the Keyboard HUD so each fixed number and letter assignment is immediately identifiable while editing.
- Added a configuration-only Party Frames label directly above the add-on's health bars.
- Added out-of-combat Alt-left-click clearing for configured Keyboard, Mouse Wheel, and Mouse Buttons HUD actions; the modified secure click is a no-op in combat and never casts the action being removed.
- Added out-of-combat Shift-left-drag movement across configured Keyboard, Mouse Wheel, and Mouse Buttons HUD actions: holding Shift over an assigned action shows WoW's move cursor, occupied destinations swap complete actions, empty destinations receive the moved action, and unmodified clicks retain normal casting.
- Fixed Baganator live action assignment by combining its public lifecycle callbacks with effective backpack-frame visibility monitoring, clearing unmatched native bag-open state when the replacement backpack closes, and handling late initialization and skin/frame-group changes.

### Added

- Added out-of-combat drag-and-drop from an open Spellbook or carried bag, including Baganator's combined backpack, directly onto live Shortcut Bar, Keyboard, Mouse Wheel, and Mouse Buttons HUD positions while preserving their normal secure click behavior.
- Added Alt-left-click Dungeon Book access to the minimap button, with automatic supported-instance map selection and session-only per-dungeon chapter memory for shared instances such as Scarlet Monastery.
- Added complete full-size Dungeon Book map coverage: all 23 chapters now use one of nine text-free Classic floor-plan traces, with separate Scarlet Monastery wing maps and shared whole-dungeon overviews for Gnomeregan, The Stockade, Razorfen Kraul, Razorfen Downs, and Uldaman. Gold routes, dashed alternatives, orange optional branches, and numbered boss progression keep each run readable without labels covering the map.
- Added a comprehensive Uldaman Dungeon Book with full front-entrance routing, Staff of Prehistoria and back-door guidance, Annora and optional boss detours, dangerous trash priorities, the keeper altar sequence, Archaedas add waves, and automatic target marking.
- Added a comprehensive Razorfen Downs Dungeon Book with the three-ring gong event, Belnistrasz and Plaguemaw defense, Bone Pile and spiral routing, all regular, rare, quest, and Scourge Invasion bosses, and automatic target marking.
- Added a compact movable Target HUD beneath Target Effects for the current hostile target, with player health, absorb shields, incoming-heal prediction, mana, and active resources; it remains visible when no effect reminder is due and follows the shared Target HUD setting.
- Added a comprehensive Razorfen Kraul Dungeon Book with the Roogug detour, Willix escort and backtracking, high-ledge and bridge routing, priority totems and casters, all bosses and rares, Agathelos's ward, and automatic target marking.
- Added a complete Stockades Dungeon Book with a west-first full-clear route, all five Defias trash families, six bosses, variable cell spawns, fleeing-enemy and fear safety, and automatic target marking.
- Added a comprehensive Gnomeregan Dungeon Book with four route chapters, meaningful trash and boss guidance, alarm/mine/bomb priorities, mechanical-enemy CC cautions, front- and backdoor navigation, and automatic target marking.
- Added a scalable read-only Dungeon Guide domain with a validated Scarlet Monastery strategy pack covering all four wings, their trash, bosses, Graveyard rares, CC guidance, exceptions, and encounter rules. Open its movable Dungeon Book with `/aphb guide` or Dungeon → Dungeon Guide.
- Added default-on automatic Dungeon Guide marking: targeting a cataloged hostile applies Skull, Cross, or universal boss Circle while preserving any marker already on the target.
- Styled the Dungeon Book as a fully opaque, high-contrast reading window with distinct navigation, marker legend, and strategy sections plus larger structured mob guidance.
- Reduced Dungeon Book repetition to a concise reusable entry standard: Why, Plan, combined Watch/CC, and conditional If; compact strategy summaries are not repeated in Book chapters.

### Changed

- Refactored the Dungeon Book into resizable Map and Strategy views with saved window dimensions plus fitted, zoomable, and pannable map navigation.
- Audited and polished all six Dungeon Guides for safe pickup-group clears with complete routing, exact high-risk abilities, clearer pull and recovery advice, consistent kill markers, and corrected boss classification for Gnomeregan's Chomper companion.
- Kept Dungeon Guide crowd-control choices manual: former Moon entries now show No Auto Mark and explain optional control in strategy text instead of assigning a CC icon.
- Made automatic raid markers fluid while changing targets out of combat and sticky during combat: observed Skull, Cross, and Circle owners retain their icons until death or observed manual removal.
- Removed the Dungeon Guide coaching text, recommendation glow, and Moon/Cross/Skull nameplate buttons in favor of current-target-driven marking that does not require visible nameplates or scan packs.

### Fixed

- Preserved Blizzard's protected Group Finder text tokens in OFFICIAL Dungeon Board names and notes so the client resolves them instead of displaying raw `|K...|k` markers.
- Moved the Target HUD to a profile-positioned `UIParent` screen surface and removed every Blizzard nameplate lookup, event dependency, frame reference, and anchor, preventing restricted-region `FrameMeasurement` taint while keeping the HUD available for living hostile targets even when enemy nameplates are disabled.
- Corrected OFFICIAL Dungeon Board listings to use the same displayed dungeon ranges as chat listings, so configured Below and Above level windows no longer admit out-of-range dungeons.
- Reworded Dungeon Board and LFG Alert whisper drafts as concise role offers, such as `Tank LF Gnomer`, with role-only `LFG` fallbacks when no dungeon is available.

- Kept the Target HUD's basic player health and power visible when Target Effects APIs are unavailable, while disabling only the effect-specific settings.

## [0.47.0] - 2026-08-02

### Fixed

- Prevented globally disabled action runtimes from emitting cooldown-ready sounds or pulses during combat.
- Retried brief player-aura verification so newly applied outside-player buffs are not missed when combat-log and aura updates arrive out of order.
- Prevented persisted long-duration buffs from producing stale Thank You prompts when logging in or entering the world.
- Kept the draggable Tank Threat Control preview consistently below the main Settings window, including when first created after Settings opens, so a saved or dragged HUD position cannot cover configuration controls.
- Fixed live Tank Threat Control enemies, including lost mobs, remaining hidden behind `+N MORE` while a non-live last-seen warning occupied or filled a visible slot.
- Fixed the Thank You prompt position row overlapping the final Health & Chat setting after switching reminder pages.

### Added

- Added smart stance and form transition placeholders to Keyboard, Mouse Wheel, and Mouse Buttons: a reviewed wrong-state spell keeps its own icon and cooldown while the trigger changes to its uniquely required state, leaving the destination layout for the player to configure.
- Added one-press player-feet macros for reviewed thrown dynamite, bombs, grenades, and specialty explosives across Shortcut Bar, Keyboard, Mouse Wheel, Mouse Buttons, and Automatic Consumables; existing saved macros remain unchanged until reassigned or reset.
- Added Warrior Disarm to the default-on Target Effects reminders, using its active target aura plus the existing usability, cooldown, and range checks.
- Added default-on Thank You prompts for lasting buffs cast by players outside your group and successful cleanses performed by any other player. Each prompt identifies the player and helpful action and offers one compact directed Thank icon without changing targets or sending an emote automatically; Reminders → Buffs & Cleansing provides an enable checkbox and a draggable multi-giver demo that remains visible while the feature is disabled.
- Added a default-on profile setting under Frames → Behavior that hides Blizzard's red UI error messages and their associated sounds or vocals.
- Added an opt-in movable Threat Awareness HUD with Pack Radar, Loss Alarm, and Threat Queue modes; the selected presentation previews simulated enemies while configuring it. It combines observable targets and hostile nameplates, ranks enemies by tanking risk, retains brief last-seen loss warnings, and plays one throttled sound only when a continuously observed enemy changes from tanked to lost.
- Added character-wide native equipment loadouts under Manage → Loadouts. Capture current gear with optional ignored slots, then explicitly attach a loadout to Shortcut Bar, Keyboard, Mouse Wheel, or Mouse Buttons actions; full sets equip out of combat while combat macros attempt only included weapon slots.

### Changed

- Shortened Dungeon Board and LFG Alert whisper drafts to player-like role and dungeon shorthand, including familiar dungeon chat labels and `H` prefixes for Heroic runs.

- Simplified new and reset configurable spell macros to use `/use` throughout, with only `/startattack` for reviewed close combat and bare `/targetenemy` for reviewed distance actions; existing saved and custom macros remain unchanged.
- Limited per-action ready sounds and pulses to combat, delayed them after cooldown completion until the action has enough power, and discarded pending feedback on combat exit so it cannot alert in the next fight.
- Polished every Settings page with a dedicated page header, clearer section hierarchy, semantic primary and destructive actions, readable two-tier action rows, visible overflow cues, inline unavailable states, and contextually docked previews while preserving the compact window footprint.
- Moved Tank Threat Control configuration and its draggable preview from Frames → Party Frames to a dedicated Reminders → Threat Control page.
- Reworked Threat Awareness into one Tank Threat Control queue: up to five stable enemy rows now use centered right-growing threat-lead and left-growing recovery bars, hidden lost mobs replace the safest visible held mob, and the legacy presentation preference remains profile-compatible without affecting runtime behavior.
- New Warrior Charge assignments now generate a contextual Charge-out-of-combat and Hamstring-in-combat action, with the live action HUD tracking the active spell; existing and custom macros remain unchanged until reassigned or reset.
- Thank You prompts use Classic Era's current namespaced combat-log and player-GUID APIs, so they remain available when deprecated API fallbacks are disabled.
- Thank You prompts follow the Threat Awareness HUD language: compact 24-pixel shaded rows, a slim helper-class-colored accent rail, expanded single-line player and action context, one background-free Apogee-logo Thank icon without a separate dismiss control, and a multi-giver Settings preview at the saved gameplay position.
- Combat UI auto-hide now also fades the player's Blizzard target frame, including its target-of-target display, and restores its prior alpha after combat.
- Removed the separate copy-only Macro Library while preserving smart class-aware generated macros and the focused macro editor on every macro-capable action.
- Simplified Target Effects to one shared reminder timer and removed individual effect timing overrides and reset controls.
- Moved Target Effects from a movable center-screen row to a passive, click-through row above the current hostile target's visible nameplate; it now shares one collapsing two-row nameplate stack with raid-marker controls and uses an inline Settings preview instead of a saved position.
- Moved the Moon, Cross, and Skull target-marker controls from the party-frame target bar to a double-size row without tooltip or mouseover styling, centered above the current hostile target's visible nameplate with Skull on the right; Blizzard's live marker state is the sole source of truth and the other controls fade strongly.
- Generated shield-required ability macros now cast directly instead of using an equipment condition that could silently suppress Shield Bash and similar abilities.
- Threat Awareness now highlights the player's current target with a restrained row tint and edge marker while keeping the HUD passive and non-clickable.
- Threat Awareness rows omit party-victim and severity labels, giving enemy names and the color-coded risk bars more room under pressure.
- Threat Awareness removes its mode header and backing panel, leaving compact enemy names, severity rails, and risk bars floating cleanly over gameplay.
- Threat Awareness demos now use the same chrome-free presentation as the live HUD with shorter mode explanations.
- Threat Queue now shows the five most urgent enemies at full size before summarizing additional observations with `+N`.
- Threat Awareness places raid markers beside the risk bar so enemy names share a clean left alignment.
- Safe Threat Awareness bars retain a visible green minimum instead of collapsing into an ambiguous sliver at high threat margins.
- Attack-oriented generated macros and bundled recipes now acquire an enemy when needed and guard `/startattack` with `[harm,nodead]`, preventing “Nothing to attack” errors when no enemy is available; Warrior utility is no longer treated as an attack.

## [0.46.0] - 2026-07-30

### Changed

- Moved action feedback and Automatic Consumables into Frames → Party Frames and removed the undersized two-option Action Display page.
- Replaced mismatched text-character arrows in Settings with shared, paired Blizzard arrow artwork for reorder controls and dropdown indicators.
- Dock Target Effects and Dungeon Board samples above Settings while configuring them, preventing saved gameplay positions from covering page controls without changing those positions unless the sample is dragged.
- Reorganized the Lua codebase into domain folders, standardized internal settings and action terminology, added automatic migration for renamed profile fields, and documented the module and naming conventions for contributors.
- Reorganized the compact Settings window into Frames, Actions, Reminders, Dungeon, and Manage groups with focused page selection, clearer action and reminder terminology, and no increase to the window footprint.
- Kept the live party-frame preview visible without its oversized black backing, limited Cleanse Watch, Target Effects, and LFG Alert samples to their relevant settings pages, and replaced selectors with static headings for single-page groups.
- Clarified profile activation, replacement, import choices, position resets, threat options, buff reminders, target-effect timing, and binding-restoration wording throughout Settings.
- Replaced current-target threat percentages with compact, color-coded threat bars that grow from right to left.
- Automatic Consumables now omits items already assigned to active Shortcuts, Keys, Wheel, or Buttons actions.
- Dungeon Board and LFG Alert Whisper actions now open an editable message prefilled with the selected role and relevant dungeon; sending still requires the player to press Enter.

## [0.45.0] - 2026-07-25

### Added

- Added Battle Shout to the reminder catalog as a maintained player buff that can appear without a hostile target.
- Expanded passive DoT reminders into DoT & Debuff reminders for core maintained class debuffs, including equivalent-effect coverage from other players.
- Added a second Priest party-buff reminder for Divine Spirit and Prayer of Spirit, limited to Priest, Mage, and Druid targets that meaningfully benefit from Spirit.
- Added an in-window Dungeon Board control for showing or hiding LFG Alerts and their configured sound.
- Added level-window controls to the full Dungeon Board so its levels-below and levels-above profile settings can be adjusted without opening configuration.
- Added position resets for LFG Alerts and Dungeon Board under General → Positions.
- Added compact Who and Whisper actions to real LFG Alert cards; configuration previews show the same actions disabled.
- Added a session-only Ignore action to Cleanse Watch debuff cards; ignored debuffs remain hidden for every party member until `/reload` and are never saved to profiles.
- Added a movable, profile-owned Cleanse Watch that discovers learned player and pet cleansing spells, groups active Magic, Curse, Disease, and Poison effects with their Blizzard descriptions shown inline, exposes combat-safe cleanse buttons only for affected members, and previews representative real-game debuffs while configuring its position.
- Added profile-specific player-name mention alerts across social chat, with a configurable sound and optional in-message highlighting.
- Added a lean, English-only Dungeon Board window for recent Classic Era and TBC Anniversary dungeon requests from joined chat channels and guild chat. Guild requests remain prominently green inside their dungeon sections. Open it with middle-click on the minimap button or `/aphb board`; requests remain session-only and expire automatically.
- Added mutually exclusive Need Tank and Need Healer views that also select the always-active live watch role. Each requires the opposite support role to be covered; generic requests and groups needing both support roles are excluded. The role is saved per active character profile and defaults to Need Healer.
- Added movable, display-only three-entry LFG Alerts for new five-player chat and guild opportunities, with a compact one-line idle status, two-line alerts, 30-second expiry, guild emphasis, an optional profile sound that defaults to None, and unobtrusive deduplication and throttling. A per-profile General setting can hide and silence LFG Alerts without disabling the full board.
- Added manual Blizzard Group Finder refresh to the full board for level-appropriate normal and heroic five-player listings. Official results show source/member details, never trigger alerts, and remain snapshots until another user or add-on search completes.
- Presented Dungeon Board opportunities in a fixed 540×380 window with full dungeon names, level ranges, compact source/member details, one-line chat or note previews, and complete hover text. Heroic and ambiguous requests remain clearly marked without repeated role or dungeon wording.
- Added compact icon actions for Who and Whisper to every Dungeon Board request. Who returns Blizzard's native lookup in chat, while Whisper opens an empty composer and never sends automatically.

### Changed

- Replaced the DoT & Debuff reminder configuration header with representative learned-effect preview icons, matching the headerless Cleanse Watch and LFG Alerts preview pattern.
- Limited party-frame HUD spell and item drops to periods when add-on Settings is open, preventing normal bag interaction from changing Keys, Wheel, Buttons, or Shortcut assignments.
- Made LFG Alerts hide while idle during normal gameplay and show a representative preview alert for positioning while add-on Settings is open.
- Removed the LFG Alerts header strip so runtime alerts and configuration previews use only the compact alert cards.
- Centered the default LFG Alerts position on screen and moved the profile-owned Dungeon Board default to the horizontal center along the top edge.
- Kept LFG Alerts in normal gameplay mode while the full Dungeon Board is open; only add-on Settings exposes its preview and drag behavior.
- Removed the Party Health header, yellow divider, and reserved header space from the configuration preview.
- Moved the default and Reset Bars position flush to the upper-right, directly beneath the default Cleanse Watch preview.
- Kept Cleanse Watch and the other configuration previews above Blizzard action-bar buttons while settings are open.
- Simplified Keys, Wheel, Buttons, Shortcuts, and Automatic Consumables hover details to Blizzard's native spell and item tooltips, keeping assignment guidance in configuration and on the empty Spellbook drop target.
- Every new Warrior spell macro now starts attacking the current target, including stances, shouts, interrupts, Charge, and defensive abilities; reviewed melee families for other classes retain narrower coverage, and standalone Attack plus ranged auto-attacks retain conditional enemy acquisition.
- New spell assignments now cast the highest learned rank by default across Healing, Shortcuts, Keys, Wheel, and Buttons; hold Shift while dropping a spell to preserve its selected Spellbook rank.
- Keys, Wheel, and Buttons now show the current stance or form as a read-only configuration label and edit only that state; state changes remain under the player's normal WoW controls.
- Automatic consumable buttons are now enabled by default for new profiles, and the General setting has been renamed from "Automatic consumables HUD beside Buttons."
- Compacted Cleanse Watch so three debuff categories now fit within the previous two-category height while retaining complete adaptive-size descriptions, Ignore actions, and fixed bottom cleanse buttons.
- Cleanse Watch now hides clean debuff categories during normal gameplay while retaining complete category previews in configuration mode.
- Cleanse Watch now defaults and resets flush against the top-right of the screen.
- Rebuilt configuration-mode presentation around shared opaque-black panel chrome, compact labeled anchors, and click-to-front window stacking for settings, Party Health, DoT reminders, and LFG Alerts. Windows remain freely positionable and normal gameplay surfaces retain their existing appearance.

### Fixed

- Forwarded drag gestures from headerless DoT & Debuff configuration example icons to their HUD anchor while retaining icon tooltips.
- Gave the empty DoT & Debuff reminder HUD nonzero preview geometry immediately when configuration opens instead of waiting for a later target or aura event to trigger layout.
- Restored the DoT & Debuff reminder HUD once profile settings become available after early pre-login refreshes, while preventing later aura and usability refreshes from snapping it back during dragging.
- Allowed caster-centered Demoralizing Shout, Demoralizing Roar, and Thunder Clap reminders when WoW correctly reports no target-range result for those abilities.
- Made Left Click and Shift + Left Click use one modifier-aware secure action so Shift + Left healing cannot silently stop while other modified clicks continue working.
- Prevented health bars and their attached action HUDs from intercepting clicks on bag slots or other Blizzard panels drawn above them.
- Kept stale or unavailable spell and item assignments informative by falling back to their stored names when Blizzard cannot build a native tooltip.
- Made new profiles and character resets initialize Cleanse Watch at its intended flush top-right default instead of the obsolete centered position.
- Prevented inactive Cleanse Watch slots from casting invisible cleanse actions when clicked.
- Corrected Classic Era client detection and TOC metadata to live interface `11509`, allowing Dungeon Board to classify requests instead of rejecting every message as unsupported.
- Prevented board entries and alerts for generic LFM posts, dual-role requests, self-role messages such as `tank LFG`, completed roles such as `got tank`, and out-of-range dungeons. Official listings and the UBRS board exception also remain excluded from alerts.
- Prevented “DM for invite” and “DM me” instructions from being mistaken for Deadmines or Dire Maul requests.
- Fixed official Group Finder groups with multiple selected dungeons being mislabeled as unclear chat slang; they now appear under every selected dungeon and show a clear group-note label.
- Made the entire Dungeon Board, including its header, fully opaque and retuned section, card, tab, and supporting-text colors for clear contrast on the solid background.
- Made the full Dungeon Board participate in the same click-to-front stacking behavior as the configuration surfaces.
- Allowed matching reposts first seen under the other watched role to be reconsidered without producing duplicate alerts.
- Sorted every Dungeon Board view by the latest update so the newest dungeon sections and requests appear at the top.
- Applied an active-profile dungeon level window to every Dungeon Board view, LFG Alert opportunity, and official refresh. It defaults to 10 levels below through 3 above the character, is adjustable under General → Dungeon Board, appears at the top of the board, and never bypasses the character's actual Heroic requirement.
- Made the main settings window and Party Health configuration preview fully opaque for the same clear contrast as Dungeon Board.

## [0.44.0] - 2026-07-21

### Fixed

- Prevented login and `/reload` errors when Classic fires DoT context events before the reminder HUD's normal login initialization.
- Moved action feedback below the complete player action HUD so Automatic Consumables can no longer cover it.
- Limited action sounds and ready pulses to completed non-global cooldowns longer than 1.5 seconds and zero-charge recovery, using Classic's GCD probe plus delayed post-cast sampling so real cooldowns arm reliably while no-cooldown actions and other availability changes stay silent.

### Added

- Added a passive, movable center-screen DoT reminder HUD that discovers the current class's learned ranks, distinguishes the player's target debuffs from other casters, and suggests missing or expiring effects without targeting or casting.
- Added a DoTs settings tab with profile-owned enablement, priority ordering, global and per-spell refresh thresholds, and HUD position reset controls.

### Changed

- Centralized player class, race, level, talent-group, talent-rank, form, stance, and stealth detection for action layouts and DoT eligibility.
- Updated the recorded Classic Era interface export to build 1.15.9.68808.

## [0.43.0] - 2026-07-19

### Fixed

- Preserved Buttons spell and item assignments across `/reload` and relogging.
- Prevented Healing, buff reminder, Shortcut, Keys, Wheel, and Buttons actions from executing twice per click on Classic Era while preserving WoW's physical input timing preference.

### Added

- Added an optional 2×6 Automatic Consumables HUD to the right of Buttons, populated from carried bags without blank slots or changes to manual Shortcuts.
- Show the next empty Shortcut drop target whenever the Spellbook is open, without requiring add-on settings to remain open.

### Changed

- Group Automatic Consumables by their use-effect family, keep items such as mana potions together, order stronger versions first, and fill the grid left to right so groups remain visually adjacent.
- Added guarded development-link scripts that keep Classic Era and TBC Anniversary on the same active workspace by default and report mismatched client junctions before testing.
- Added a repeatable onboarding runbook for WoW client patches and new flavors, including every export, runtime, packaging, testing, acceptance, and release touchpoint.

## [0.42.0] - 2026-07-19

### Added

- Added first-class World of Warcraft Classic Era 1.15.8 support alongside Burning Crusade Classic Anniversary 2.5.6 from one shared add-on package.

### Changed

- Declared Classic Era interface `11508` and TBC Anniversary interface `20506` in one TOC so CurseForge and GitHub can distribute the same installable ZIP to both clients.
- Expanded the authoritative Blizzard interface export guard to validate both supported clients while allowing contributors to work with only one client installed.
- Added explicit `classicEra`, `tbcAnniversary`, and `unsupported` runtime identities while keeping expansion-specific spell content driven by the active Spellbook.
- Prevented an unknown Classic Era Power Word: Shield rank from falling back to the TBC maximum-rank estimate.

## [0.41.1] - 2026-07-19

### Fixed

- Made stable publication recover from a missing GitHub package upload, retry transient asset operations, and verify the public ZIP matches the validated packager output before attaching its checksum.

## [0.41.0] - 2026-07-19

### Added

- Added a client-capability registry, compatibility diagnostics, and a documented porting workflow for future WoW branches.
- Added regression coverage for missing and legacy API families, isolated startup failures, and volatile API boundaries.

### Changed

- Moved named profile libraries into character-specific storage; profiles now change only through that character or explicit export and import.
- Renamed Factory Reset to Reset Character and limited it to the current character's profiles, settings, and binding recovery state.
- Preserved saved feature preferences while disabling unsupported optional features independently, including aura overlays, range, prediction, threat, raid markers, bound actions, and profile sharing.
- Consolidated Spellbook discovery and lookup behind one adapter and isolated optional login and combat-log initialization so one feature failure does not stop the rest of the add-on.
- Simplified generated action macros to direct `/cast` and `/use` defaults, retaining automatic targeting and spam protection only for melee and repeating ranged attacks.
- Added conservative, rank- and locale-aware melee templates that keep auto-attack running for reviewed weapon abilities, with stealth-safe handling for Rogue and Feral Druid actions.

### Fixed

- Fixed login discarding the player's class token, which could tag profiles as `UNKNOWN` and expose one character's actions to another; affected profiles now migrate with owner-aware cleanup, missing selections recover safely, older tracked-spell actions remain intact, and the original account data stays preserved.
- Prevented failed profile storage from letting startup mutate invalid saved-variable roots, made modern Spellbook fallback nil-safe, enforced Base layouts when specialization or form APIs are unavailable, and made optional aura/combat-log events safe to omit.
- Tightened binding, profile-sharing, and metadata compatibility checks so incomplete client API families fail closed and binding reconciliation errors remain visible without stopping later lifecycle work.
- Fixed opening General settings attempting to enable the low-health threshold's display text as though it were an interactive control.
- Removed meaningless spell-specific channel conditions from ordinary spells and replaced wand Shoot's stateful cast sequence with the same predictable `!` toggle protection used by Auto Shot.
- Kept control, movement, utility, caster, pet, and ordinary Hunter-shot assignments free of automatic attack behavior, while retaining every nonblank saved macro exactly until explicit Reset.
- Corrected Ghostly Strike's canonical family ID so it receives the stealth-safe policy without misclassifying higher-rank Mongoose Bite.

## [0.40.0] - 2026-07-18

### Changed

- Removed the black backing from action-feedback text and added a General setting to hide that text entirely.

## [0.39.0] - 2026-07-18

### Added

- Added a structured crowd-control catalog covering active control options for every TBC class, including strategic stuns, roots, traps, totems, ground effects, interrupts, movement control, and disarms.
- Added automatic pet-spell discovery for crowd control such as Warlock Seduction, Felguard Intercept, and Water Elemental Freeze, with refreshes when the active pet or pet action bar changes.

### Changed

- Expanded the compact target crowd-control lane beyond its original 14 long-duration spells, automatically surfaced learned interrupts and silences, and kept movement control and disarms opt-in through configured Shortcuts.
- Marked interrupt-capable actions with an accessible corner `I` badge and explicit tooltip category without repurposing readiness-state borders.
- Made crowd-control state prediction aware of current-target, self-AoE, trap, totem, ground, and pet activation modes.

### Fixed

- Prevented custom focus and mouseover crowd-control macros from being shown as invalid or out of range based on the unrelated current target.
- Added the missing Earth Shock interrupt and refreshed pet crowd-control state from the client's pet cooldown and usability events.
- Deferred spellbook-driven Shortcut changes during combat so visible pet crowd-control icons cannot diverge from their protected click actions.

## [0.38.0] - 2026-07-18

### Added

- Added aligned party target-of-target bars with the same healing, resource, shield, incoming-heal, HoT, range, buff-reminder, and secure click behavior as every other unit bar.
- Added contextual Middle, Mouse Button 4, and Mouse Button 5 actions: unit-frame clicks retain native Healing targeting while nine Normal/Shift/Ctrl bindings provide Wheel-style combat actions elsewhere, with a 3×3 HUD to the right of Wheel and full profile support.

- Added smart generated spell macros with self-channel protection, spam-safe Shoot and Auto Shot behavior, and an in-addon Macros glossary covering templates, syntax, application, and tradeoffs.
- Added secure class-state layouts for Priest Shadowform, Rogue Stealth and Vanish, Druid Cat Form with a separate Prowl state, and Shaman Ghost Wolf when reported by the client; every newly discovered Keys or Wheel state starts empty.
- Added activation feedback for unassigned Keys and Wheel inputs, highlighting the corresponding HUD square and identifying the empty trigger.
- Added native drag-and-drop assignment from the Spellbook and open bags onto Healing rows plus Shortcuts, Keys, and Wheel settings or HUD positions, including WoW-style click-pick/click-place for bag items in settings.
- Added account-wide, class-specific named profiles with safe switching, New, Duplicate, Rename, Delete, Copy From, and complete portable settings including Healing, Shortcuts, Keys, Wheel, macros, sounds, and UI positions.
- Added compressed, versioned profile share strings with author and addon metadata, import previews, class validation, and Create, Merge, or Replace workflows.

### Changed

- Replaced the generic minimap healing icon with the Apogee Party Health Bars logo used on CurseForge.
- Rebuilt player, party, target, and target-of-target displays around one adaptive unit-bar component and isolated client-facing unit APIs behind a compatibility adapter; player self-buffs and target crowd-control visuals now attach as independent utilities.
- Moved player self-buff reminders into a dedicated utility lane above the health bar so additional independent reminders can be added without shrinking or covering health.
- Restyled player self-buff and target crowd-control utilities as compact left-aligned accessories, with CC growing rightward and upward instead of floating at the top of the full row.
- Reserved the supported player self-buff utility tier while its reminder is enabled, preventing the health-bar layout from shifting when the suggested buff is cast or expires.
- Restyled raid-marker controls as compact right-aligned target accessories, reserved their tier while hidden, and added spell tooltips to clickable self-buff reminders.
- Limited automatic enemy targeting and `/startattack` to confirmed attack families; ordinary spells now use a neutral self-channel-safe cast, while melee Attack, Auto Shot, and wand Shoot receive dedicated templates.
- Expanded macro documentation with mouseover and focus targeting, `/stopattack`, cursor casting, help/harm and modifier choices, stealth protection, queued next-swing attacks, and castsequence limitations.
- Compacted Macros documentation topics and moved exact macro and syntax bodies into a focused read-only Macro dialog.
- Simplified the draggable party-bar configuration header to the concise “Party Health” title.
- Refined the settings-header typography with a roomier two-line hierarchy and a shared lower baseline for the left-aligned active profile and version.
- Replaced question-mark placeholders in empty Healing, Shortcuts, Keys, and Wheel rows with understated outlined slots while preserving assigned spell and item icons.
- Repositioned the default settings window toward center-left and the party bars toward upper-right so settings, party bars, and the open Spellbook form a clear three-column workspace without covering one another.
- Changed the default low-health alert sound to Focus for new profiles and Factory Reset while preserving existing sound selections.
- Enabled all five solo party slots and Blizzard UI auto-hide in combat by default for new profiles and Factory Reset while preserving existing profile choices.
- Reordered settings to General, Healing, Keys, Wheel, Buttons, Shortcuts, Macros, and Profiles so first-time configuration starts with core behavior and keeps related action features together; removed the redundant add-on enable checkbox and movement hint, and replaced the toggle with a binding-safe Prepare to Disable action for use before WoW's AddOns manager.
- Unified Profiles, General, and Macros around the same muted instruction, compact section/row rhythm, status placement, and overflow-only scrollbar used throughout settings; General now groups related controls and consolidates position resets.
- Unified Healing settings with the shared scrollable action rows, fixed click-gesture labels, inline Up/Dn swapping, explicit Clear controls, and no persistent row selection.
- Unified Shortcuts, Keys, and Wheel settings around the same compact scrollable action rows, inline controls, empty drop targets, and minimal drag guidance.
- Made Keys and Wheel permanent while the add-on is enabled, automatically claiming all 15 keyboard inputs and six wheel gestures at startup and removing their separate activation controls and profile state.
- Kept Keys and Wheel binding ownership character-local while allowing their assignments to travel with profiles; profile changes restore owned bindings transactionally before reloading the UI.

### Fixed

- Kept party target and target-of-target health, power, aura, and overlay values current when Anniversary omits second-depth unit events.
- Kept buff reminder textures and their protected click regions synchronized across combat lockdown, and cleared stale hostile backgrounds when a unit becomes offline.
- Fixed party-buff reminders rendering beneath the health `StatusBar` and player self-buff reminders occupying the same accessory slot.
- Restored raid-marker toggling so clicking the marker already applied to the current target explicitly clears it and releases its tracked assignment.
- Removed the dark raid-marker backing; active markers now stay bright with a gold outline, available replacements stay full color, and markers assigned elsewhere use a readable 55% treatment.
- Standardized external accessory padding with a four-pixel bottom gutter and matching one-pixel content insets for self-buff, crowd-control, and raid-marker icons.
- Moved configured player Shortcuts into an independent footer beneath the complete party-health row stack; automatic crowd-control utilities remain attached to the current target.
- Bottom-aligned the Keys and Buttons icon grids with Wheel while preserving the Keys feedback strip below its shifted grid.
- Fixed Shoot and Auto Shot smart defaults depending on the currently equipped ranged weapon; known ranged auto-attacks now remain spam-safe when assigned while their weapon is unequipped.
- Removed question-mark fallbacks from Shortcut HUD slots and ensured the temporary add target disappears immediately when settings close.
- Fixed right-dragging the minimap button moving it horizontally opposite the cursor while preserving existing saved button positions.
- Fixed global disable, profile changes, and Factory Reset failing when WoW required an owned `CLICK` key to be cleared before its previous normal action could be restored, without allowing the resulting binding events to re-enter the active transaction.

## [0.37.0] - 2026-07-17

### Added

- Added an independently enabled 15-key action cluster for `1`–`5`, `Q/E/R/T`, `F/G`, and `Z/X/C/V`, with typed spell/item actions, custom macros, sounds, cooldown/range feedback, secure execution, per-spec profiles, and empty per-form layouts.
- Added a keyboard-shaped Keys editor with focused and armed tiles, smart first-empty Shift-click assignment, complete-payload Previous/Next swaps, and a compact six-tab settings layout.
- Added usable bag items such as bandages to Healing clicks with native secure targeting of the clicked party unit.
- Added usable bag items to Shortcuts, Keys, and Wheel, including generated `/use` macros, item tooltips, carried quantities, usability, cooldowns, depletion persistence, and automatic restock recovery.
- Added the loaded add-on version to the configuration header for easy in-game verification.
- Added 11 dependency-free bundled ready sounds: Glass, Sonar, Robot Blip, Water Drop, Temple Bell, Focus, Torch, Blast, Shotgun, Boxing Arena Gong, and Squish.
- Refined the built-in sound-kit choices to the three alarms and Toast.
- Added shared generated secure actions for Shortcuts, Keys, and Wheel, with rank-qualified casts, focused macro editing, Reset, byte validation, and legacy saved-data migration.

### Changed

- Split runtime event policy into lifecycle, unit/visual, and action/binding subscribers, leaving `RuntimeEvents` as a thin registration coordinator.
- Split General settings and Healing binding controls into focused configuration modules, leaving `SettingsUI` as the settings-window and tab-lifecycle shell.
- Completed the effect-domain split by extracting player-cast HoT tracking into a private runtime and retiring the former `EffectsTracker` coordinator.
- Extracted party and self-buff reminders from `EffectsTracker` into a focused runtime with private spell, aura-matcher, icon, secure-cast, and family-preference state.
- Extracted shield tracking and incoming-heal prediction from `EffectsTracker` into focused health-overlay modules while preserving absorb depletion, aura fallbacks, alias handling, and visual geometry.
- Extracted row sizing and cross-feature visual ticking into dedicated coordinators, with one authoritative action-area formula and a single Wheel refresh per visual frame.
- Consolidated the Keys and Wheel execution engines into one isolated shared runtime while preserving saved actions, secure frame names, physical bindings, HUD geometry, and public behavior.
- Added a subtle dark backing and padding to the shared Keys/Wheel activation-feedback line, and standardized action tooltip and validation wording.
- Extracted shared bound-action layout, binding-ownership, and activation-feedback components while preserving Wheel saved data, secure-frame names, bindings, and public behavior.
- Moved Wheel to a far-right vertical HUD rail, placed Keys in a four-row left cluster, and made Shortcuts start below the taller feature instead of the sum of both heights.
- Removed physical-key labels from the player-frame Keys HUD while retaining them in the Keys configuration selector.
- Made Keys enablement immediately capture and replace all 15 current bindings, with binding-set-specific restoration, foreign-rebinding conflict preservation, combat-safe reconciliation, and atomic Keys/Mouse Wheel restoration during Factory Reset.
- Expanded Shortcuts to 12 assignments and capped the player-frame display at six icons per row, with slots 7–12 continuing on a second row.
- Renamed Spells to Shortcuts throughout the UI and internals. Healing, Shortcuts, Keys, and Wheel now accept Shift-clicked Spellbook spells or usable bag items; Healing keeps native unit-targeted actions while the other features use editable macros.
- Added typed spell/item shortcut saved data with one-time tracked-spell and Wheel migration; Shortcuts rejects duplicate spell or item IDs while Keys and Wheel allow duplicates across positions and specialization/stance layouts.
- Made the add-on settings background fully opaque for better readability.
- Simplified unavailable spell feedback in Shortcuts and Wheel to faded or desaturated icons with neutral borders, removing red range and resource borders plus the out-of-range tooltip status.
- Renamed the Bindings settings section to Healing and clarified that it is for healing and cleansing click assignments.
- Removed the Shortcut Bar and ready-sound enable checkboxes; both features are now always active.
- Rebuilt Shortcuts and Wheel around compact matching rows with smart Shift-click assignment, direct sound and macro controls, whole-shortcut movement, and explicit clearing.
- Kept all six Wheel gestures configurable while Wheel is disabled; only the compact Wheel Enabled control now claims or restores their bindings.
- Replaced the talent/level opener recommendation with a curated copy-only combat macro library containing universal and current-class examples.
- Polished the combat macro library with counted category filtering, selectable read-only macro text, clear copy instructions, and compact exact-fit controls.

### Fixed

- Fixed party-row overlap when Keys was enabled without Wheel by including the Keys HUD in the player row's authoritative height.
- Prevented Shortcut clear and move operations from changing saved actions during combat, recovered tracked spells after an interrupted migration, and refreshed localized Wheel item macros before secure initialization.
- Preserved the selected macro category and example when switching tabs, refreshed pet-dependent requirements when the player's pet changes, and hardened catalog validation against malformed recipe metadata.
- Prevented Shortcuts and Wheel macro drafts from surviving shortcut replacement or Wheel profile changes, while keeping the settings tabs and close control reachable from the focused editor.
- Prevented Wheel action edits from reclaiming physical keys, made enable/disable restoration transactional, and retained ownership records when WoW rejects a deferred binding restore.
- Preserved Keys conflicts for externally changed or unbound keys, claimed newly selected account/character binding sets safely, and restored every owned binding set atomically during disable or Factory Reset.
- Preserved copied prior bindings when a character binding set inherits active Keys actions, retained recovery ownership after a rejected rollback, and refreshed the active settings tab when reopening configuration.
- Made the Keys HUD appear immediately when enabled alongside an already-visible, taller Wheel rail.
- Restored assigned action icons in the focused Keys detail row.

## [0.36.0] - 2026-07-15

### Added

- Added stance-aware Wheel layouts. Characters with client-reported stances or forms can configure an independent six-slot layout for each known state, with Base shown only when the class has a valid no-form state and secure automatic switching during combat; classes without forms retain the single-layout editor.
- Added independent Wheel profiles for dual talent specs. The Wheel editor and secure runtime follow the equipped spec automatically, newly activated specs start empty, and the six physical bindings remain character-wide.

### Fixed

- Preserved unsaved Wheel macro drafts when moving between talent specs, stances, and wheel slots.
- Refreshed an open Wheel editor when spell changes alter the available stance or form layouts.

## [0.35.0] - 2026-07-14

### Added

- Added an optional combat UI fade that reveals the hidden Blizzard interface on mouseover.
- Added an opt-in six-slot mouse-wheel macro system for normal, Shift, and Ctrl scrolling. It provides manual Spellbook assignment, editable macros, clickable HUD icons, spell-state feedback, activation flashes, out-of-combat tooltips, and restoration of replaced bindings when disabled.
- Added a General-tab Factory Reset control that restores wheel bindings, clears account and current-character settings, and reloads the add-on as a first-time setup.

### Changed

- Removed Mage-specific player spell-tracker defaults so every class starts with empty configurable tracker slots.

### Fixed

- Aligned the wheel HUD icons horizontally with the spell-tracker icons below them and added spacing between the two groups.
- Increased wheel and spell-tracker icons to improve cooldown and charge-text readability.
- Refined the Wheel configuration with clearer slot hierarchy, cleaner typography, and text labels in place of arrow glyphs.
- Selected the normal wheel-up slot by default so the Wheel editor never opens in an unnecessary unselected state.
- Removed separate sound-preview buttons; selecting a sound now previews it immediately throughout the add-on settings.
- Removed arrows from sound selectors and added a clearly muted appearance when a sound dropdown is unavailable.
- Replaced the Wheel editor's Apply and Clear actions with one Save button; saving a blank macro now clears the slot and restores its previous binding.
- Matched wheel display-spell feedback to the tracker: active casts use its yellow border, invalid targets and missing resources gray the icon, while cooldown and range states retain their distinct visuals.
- Added per-slot ready sounds, ready pulses, shared compact spell tooltips, and tracker-equivalent cooldown behavior to wheel display spells.
- Replaced empty wheel-slot question marks with plain grey boxes.
- Restored Blizzard's standard spell details above the shared tracker and wheel status tooltip lines.
- Removed invalid-target X overlays from tracked spells; invalid targets now use the shared grey/desaturated treatment only.
- Kept tracked spells and other secure overlays clickable after closing the add-on settings without requiring a UI reload.
- Refreshed target-dependent spell-tracker states when the target's unit flags change.

## [0.34.0] - 2026-07-13

### Added

- Added an enabled-by-default, selectable sound alert when the player or a party member drops below a configurable threshold (50% by default), with General settings to adjust, preview, or disable it.

### Changed

- Replaced click-to-cycle sound selectors with dropdown menus for low-health alerts and spell-tracker ready sounds; choosing `None` now disables the low-health alert without a separate checkbox.

### Fixed

- Prevented Blizzard action-bar and spell-casting taint while preserving automatic Spellbook opening by delegating the minimap action through Blizzard's out-of-combat action template, observing Shift-clicks only through secure post-hooks, and keeping dropdown dismissal out of Blizzard's shared special-frame registry.

## [0.33.0] - 2026-07-13

### Changed

- Kept raid marker controls visible in gray on marked targets and when assigned elsewhere so markers can be replaced or moved directly.

### Fixed

- Kept party-member range fading active without a primary click binding by falling back to the client's standard group range check.
- Released raid-marker choices when their assigned mobs die, including while the marked corpse remains targeted.
- Kept tracked-spell icons clickable after adding or changing spells without altering the tracker row's height.

## [0.32.0] - 2026-07-12

### Added

- Added right-aligned skull, cross, and moon controls above unmarked hostile targets, with per-marker tracking to avoid suggesting a marker already assigned through the controls.

### Changed

- Enabled the player spell tracker by default for new installations.
- Hid tracked-spell descriptions while in combat to keep combat mouseovers unobtrusive.

### Fixed

- Made tracked spells immediately clickable after enabling the player spell tracker without requiring a UI reload.

## [0.31.0] - 2026-07-12

### Added

- Added a General setting to make missing buff reminder icons informational instead of clickable cast buttons.
- Added Mage intellect reminders and regression coverage for every class with a supported, friendly-target party buff.
- Added active power bars to inline unit-target health panes, aligned to the owning row's health and power geometry.
- Added character-specific preferences for mutually exclusive Mage armors, Paladin auras, Hunter aspects, Warlock armors, and Shaman shields.
- Added automatic spellbook opening when entering add-on configuration.
- Added a target-of-target health column beside the player's inline target pane, matching standard health-bar height.
- Added default Mage spell tracking in Fireball, Frostbolt, and Fire Blast order for newly initialized character trackers.
- Added a Spells-tab button for resetting tracked slots to the character's class defaults.
- Added an automatic, class-agnostic crowd-control lane above the current target that shows every supported CC spell known by the character without using configured tracker slots.

### Fixed

- Made tracked-spell icons cast their assigned spell when clicked using combat-safe secure actions.
- Unified player, party, and target mana bars on the add-on's softer blue color.

## [0.30.4] - 2026-07-12

### Fixed

- Updated the supported Anniversary/Burning Crusade Classic client metadata to patch 2.5.6 (TOC interface 20506), preventing WoW from marking the add-on out of date.

## [0.30.3] - 2026-07-12

### Changed

- Corrected the production packager invocation after the invalid v0.30.2 package, and added validation of the publicly uploaded GitHub ZIP.

## [0.30.2] - 2026-07-12

### Changed

- Corrected the production package allowlist after the unpublished v0.30.1 deployment attempt.

## [0.30.1] - 2026-07-12

### Changed

- Corrected stable-release metadata validation after the unpublished v0.30.0 deployment attempt.

## [0.30.0] - 2026-07-12

### Changed

- Polished the configuration window with a branded header, a dedicated close control, clearer tab selection, and refined button styling.

## [0.29] - 2026-07-12

### Added

- Compact player and five-player party health frames.
- Secure configurable click-casting based on the player spellbook.
- Shield, incoming-heal, HoT, threat, power, and unit-target displays.
- Missing party-buff and self-buff reminders.
- Spell tracking, tabbed configuration, minimap controls, and a class-aware macro library.
- Initial CurseForge and GitHub distribution materials.
## Unreleased - incoming damage placement

- Center the Physical/Magic row above the Apogee player health bar and follow
  party-stack movement, using the matching PROD or DEV anchor.
# Unreleased - Era threat debuffs

- Pin an Era-only live threat-stack aura reader for player-owned warrior debuffs and Sunder stacks, replacing the unavailable Forever aura-container path. Preserve shared gameplay, existing Era fixes and frozen Forever pins.
