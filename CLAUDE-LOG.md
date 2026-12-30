# CLAUDE-LOG — hvcc-plugins

## 2026-12-18 — João (MacBook) — Freezer: port groups for the main store
- Branch `joao/freezer-port-groups` from `main` `a78b8fe`, commit `9f611f3`: five port groups in
  `custom-ttl/BatteryNotIncluded-Freezer/Freezer_dsp.ttl` (Freeze, Envelope, Layers, Mix, Sample). No DSP change.
- Local Dwarf build (moddwarf-new, hvcc 0.12.1), installed on the Dwarf (v1.14.0.3373): mod-ui lists the five groups,
  all 12 controls grouped; loads on the board. Draft PR #5. Nothing published; still beta in the store.
- `edc28c2`: `modgui:discussionURL <https://forum.mod.audio/t/freezer-freeze-your-tone-forever/10848>` (angle brackets,
  not quoted). Rebuilt for the Dwarf and installed: mod-ui returns the discussionURL, 5 groups still listed.

## 2026-12-30 — João (Mac) — Freezer 1.0 (branch `joao/freezer-1.0`, not published)
- Jacube's high-resolution modgui at exactly 2x (25 MB of images → about 1.4 MB); `background-size` set for the pedal and the
  switch (they were missing or invalid, so larger images were cut). Version 1.0. No DSP change.
- Factory presets, listened to and approved by João on the Dwarf: Default, Hold a Chord, Melting Chords, Note by Note,
  Evolving Cloud, Octave Drone, Octave Bed. They leave `freeze` and `current step` alone.
- `modgui:documentation`: a small page that forwards to the online manual (GitHub Pages address, not online until the release).
- Open: Jacube's answer on clearer mode names (LATCH / MOMENT).
- Local builds of `a976811` OK (Dwarf, Duo X, Duo). Unit tests, 128 frames, new board (`~/mod-workdir-logs/test-freezer-10.py`):
  Dwarf 1.14.1.1, Duo X 1.14.0.3373, Duo 1.14.0.3364. Every control min/max, 5 and infinite layers, fast presses, bypass, all
  presets: **0 xruns on all three**; DSP max 17.6% / 9.8% / 26.4%. With a sound source (tone; a click plugin on the Duo): every
  preset freezes on a quick tap; in LATCH a press of 1.4 s stops; in MOMENT the sound ends on release with 1 or infinite layers and
  the older layer keeps sounding with 3, as the manual says. Version 1.0, forum and manual links reported, GUI drawn correctly
  (GUI checked by eye on the Dwarf only).
