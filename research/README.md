# How should FurbAI connect to a 1998 Furby?

**Read the [findings and prototype recommendation](findings.md) first.** No wiring design has been validated. The closest published hardware match is the Spirit Board. Its design preserves a path to the original sound hardware, but leaves several stock functions disconnected. FurPy takes the opposite approach and replaces the mainboard. The choice depends on which functions we can preserve and verify.

| Question | Evidence so far | What would resolve it |
| --- | --- | --- |
| [Which sources are independent?](related-projects.md) | Several projects reuse the same drawings or photos. | Trace each claim to the observation, design file or experiment behind it. |
| [Which contacts correspond?](pinout-comparison.md) | Several labels agree. The speech labels differ. | Match physical landmarks and trace both endpoints. |
| [What does the voice board accept?](speech-protocols.md) | A project documents handshaking and playback. Payload semantics remain open. | Separate recordings of speech, memory and IR activity. |
| [How does motion work?](motor-control.md) | Multiple designs use both rotation and home feedback. | Compare full cycles and stop behavior on the donor. |
| [What electrical interface is required?](electrical-characteristics.md) | Supply labels alone cannot specify input conditioning. | Measure each signal in all relevant power states. |
| [Which revisions do the reports describe?](board-revisions.md) | One drawing identifies a particular PCB. | Collect matching photos, markings and orientation for each specimen. |

## Evidence rules

Use **reported** for a single account, **derived** for a copy or reinterpretation, **corroborated** for genuinely independent observations of the same property, **conflicting** for incompatible observations under comparable conditions, and **hypothesis** for an explanation awaiting a test. A PCB file establishes what was designed. A GPIO table alone cannot establish what worked.

Reserve **FurbAI verified** for a specific revision with linked local observations and a repeatable test. No contact currently qualifies. Record disagreements even if most sources favor one interpretation. Keep the [interface decision](../hardware/esp32/wiring.md) separate from this evidence.
