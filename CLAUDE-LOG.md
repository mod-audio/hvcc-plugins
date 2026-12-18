# CLAUDE-LOG — hvcc-plugins

## 2026-12-18 — João (MacBook) — Freezer: port groups for the main store
- Branch `joao/freezer-port-groups` from `main` `a78b8fe`, commit `9f611f3`: five port groups in
  `custom-ttl/BatteryNotIncluded-Freezer/Freezer_dsp.ttl` (Freeze, Envelope, Layers, Mix, Sample). No DSP change.
- Local Dwarf build (moddwarf-new, hvcc 0.12.1), installed on the Dwarf (v1.14.0.3373): mod-ui lists the five groups,
  all 12 controls grouped; loads on the board. Draft PR #5. Nothing published; still beta in the store.
- `edc28c2`: `modgui:discussionURL <https://forum.mod.audio/t/freezer-freeze-your-tone-forever/10848>` (angle brackets,
  not quoted). Rebuilt for the Dwarf and installed: mod-ui returns the discussionURL, 5 groups still listed.
