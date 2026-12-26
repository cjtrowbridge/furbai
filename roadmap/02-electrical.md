# M2 · Electrical reverse engineering

[Project roadmap](../ROADMAP.md) · Requires [M1](01-teardown.md) · Supplies [M3](03-esp32.md) and [M4](04-speech.md)

**Goal:** choose an interface for one measured board revision and document the evidence for every connection.

## Findings and decisions

The [published comparison](../research/findings.md) favors a controller harness. Spirit leaves sound detection, EEPROM select, IR receive and reset unconnected. The [source map](../research/pinout-comparison.md) records candidate labels. No local signal or supply has been verified.

## Work

- [x] Compare the [source families](../research/related-projects.md), identify derived drawings and distinguish board contacts from GPIOs.
- [ ] Create a specimen copy of the [blank worksheet](../hardware/original/pinout.csv). Trace returns, supply paths, connector orientation and both endpoints with power removed.
- [ ] Record idle, peak and active levels, polarity, direction, pull resistors and startup, sleep, wake and motor transients. Follow the [electrical checklist](../research/electrical-characteristics.md).
- [ ] While the original CPU remains installed, record control lines, illumination, home and gear edges alongside video in both directions. Record stop behavior.
- [ ] Collect the [speech, EEPROM and IR traces](../research/speech-protocols.md) for M4. Preserve raw channels, timescale and synchronized event labels.
- [ ] Resolve disagreements by observation. For each unknown contact specify isolation, an omitted feature or the next discriminating measurement.
- [ ] Review conditioning, drive limits, bus ownership, motor inhibit, USB backfeed and startup defaults against the selected carrier’s documentation. Draw the proposed harness and restoration path.
- [ ] Record the [interface decision](../hardware/esp32/wiring.md) for this specimen, including alternatives rejected and why.

## Open questions

- Are memory and sound lines shared in time? What keeps the EEPROM inactive?
- What sets the safe motor state when one supply disappears?
- Can rework be reversed without damaging the stock board?

## Acceptance

A reviewed schematic links each proposed net to a trace or measurement and identifies prohibited connections. The stock capture set is archived before controller isolation. M3 receives explicit conditions for first power-up. Unknowns that could cause contention or unintended motion block that portion of the prototype.
