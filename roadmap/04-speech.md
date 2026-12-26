# M4 · Original speech hardware

[Project roadmap](../ROADMAP.md) · Capture during [M2](02-electrical.md) · Driven tests require [M3](03-esp32.md)

**Goal:** determine which sounds the original hardware can reproduce and choose a reliable path for new dialogue.

## Findings and decisions

The [Spirit PCB and firmware comparison](../research/findings.md#what-the-sound-evidence-resolves) resolves the bit numbering in that implementation. Handshake comments and code disagree. A captured command, a new combination of known sounds and a newly encoded utterance establish different capabilities.

## Work

- [x] Trace the reference bit ordering and document the [protocol hypotheses](../research/speech-protocols.md).
- [ ] During M2, record startup, repeated identical phrases, different phrases, IR and memory events. Preserve audio beside raw traces.
- [ ] Identify bus ownership, initialization, data order, valid edges, timeouts and differences between speech and memory windows. Compare physical edges with software logs.
- [ ] After M3 isolation checks, attempt a bounded replay. Compare audio and control timing against stock. Check recovery from a missing handshake.
- [ ] Assess whether the payload carries audio parameters or references. Attempt new speech only if the format and safe transaction boundaries are understood. Record a negative or inconclusive result honestly.
- [ ] Compare original playback and [M5](05-inference.md) digital speech for intelligibility, timbre, latency and power. Specify output selection, interruption, mouth cues and isolation between audio drivers.
- [ ] Test IR transmit and receive independently, including overlap with playback. Record any functionality lost.

## Open questions

- Can a stock sound be reproduced repeatably without affecting EEPROM contents?
- Which parts of the original voice can carry new words? What uses the modern speaker path?
- How quickly can playback stop for a new interaction?

## Acceptance

Publish separate verdicts and linked evidence for replay, arbitrary synthesis and IR. Demonstrate one working route for novel dialogue and document the fallback if original playback is unavailable. M6 receives actual speaker, amplifier and power requirements. An unsupported synthesis path can be closed with evidence of the limitation.
