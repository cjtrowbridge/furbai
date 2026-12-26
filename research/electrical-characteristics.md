# Electrical evidence needed

See the [component-level comparison](findings.md#electrical-findings-and-feature-gaps) for the input dividers, pull-ups, transistor stages and unconnected signals in Spirit.

[Brown’s drawing](related-projects.md) distinguishes battery, switched and logic rails. [Heidebrecht’s revision](related-projects.md) includes replacement circuits. [Spirit’s schematic](https://github.com/Julespeak/the-spirit-board/blob/main/hardware/the-spirit-board.kicad_sch) includes multiple supply domains and switching components. Their presence cannot establish compatibility with another ESP32 carrier.

| Open question | Evidence required before choosing components |
| --- | --- |
| Which grounds and supplies are present? | Trace returns with power removed. Record stock startup, sleep, wake and motor transients with appropriately rated instruments. |
| What does each endpoint drive? | Record direction by operating state, peaks, idle level, polarity, pull resistors and whether either side releases the line. |
| Is translation required? | Compare measurements and timing with the exact receiver limits and transmitter thresholds. Check edge quality after any conditioning. |
| What happens when one device loses power? | Review battery-only, USB-only, both supplies and reset for backfeed, contention and unintended movement. |

Keep unknown lines isolated. Disconnect batteries and USB before continuity checks or rewiring. Do not attach an ESP32 or analyzer to uncharacterized signals. Review the chosen module’s hardware guidance, such as [Espressif’s S3 checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html), only after identifying the carrier and its reserved pins.
