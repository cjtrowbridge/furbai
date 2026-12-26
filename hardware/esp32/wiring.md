# ESP32 interface decision

**Published-source comparison complete. Donor measurements pending. No approved pinout, ESP32 model, adapter or wiring procedure exists.** The [source comparison](../../research/pinout-comparison.md) describes other projects.

| Candidate | Why test it | What could rule it out |
| --- | --- | --- |
| Removable controller replacement, retaining the mainboard | Preserves the original mechanisms, driver and potential voice path. [Spirit Board](../../research/related-projects.md) is the closest example. | Incompatible footprint, unresolved shared signals, unsafe power states or loss of required functions. |
| Full replacement board with a new driver and audio path | [FurPy](../../research/related-projects.md) demonstrates the design approach. Useful if stock electronics are damaged. | Additional redesign, fit and thermal constraints, or unacceptable loss of original behavior. |
| External USB controller on a removable test harness | Allows individual functions to be tested before committing to a PCB. | Wiring changes signal integrity or cannot be secured clear of the mechanism. |

The [cited findings](../../research/findings.md) favor testing a controller replacement on a removable harness first. This keeps the stock sound interface accessible while we evaluate feedback and signal levels.

First document the intact unit and compare its behavior against the [research questions](../../research/README.md). Prefer the least invasive option that preserves required features and passes electrical and mechanical checks. Evaluate each option against the same touch, motion, speech, IR, power and recovery tests. Record omissions explicitly.

Before publishing a connection diagram, require a revision-specific contact map with trace evidence, a reviewed power and signal-conditioning design, an identified ESP32 carrier and a reversible bench demonstration. Verify a touch event, repeatable homing, safe stops, and recovery after USB loss. Document speech and IR separately. A successful motor test cannot validate either.
