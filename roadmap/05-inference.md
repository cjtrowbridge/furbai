# M5 · Orange Pi AI benchmarking

[Project roadmap](../ROADMAP.md) · Independent bench work · Supplies [M4](04-speech.md), [M6](06-mechanical.md) and [M7](07-personality.md)

**Goal:** choose an offline configuration using measured conversational performance on the intended 12 GB Orange Pi Zero 3W.

## Findings and decisions

The [platform overview](../README.md#orange-pi-zero-3w-and-local-inference) lists potential accelerators. No FurbAI latency or acceleration result exists. The [Apparat speech approach](../README.md#optional-apparat-speech-stack) provides a starting recognition model. Neural TTS is a separate candidate.

## Work

- [ ] Record actual RAM, board revision, power source, cooling, OS image, kernel, drivers, runtime versions, model revisions, licenses and checksums.
- [ ] Define the Linux daemon build, installation, health check and rollback in the [target tasks](../TODO.md). Keep builds behind source checks.
- [ ] Define a repeatable set of short questions, longer turns, corrections, silence and background sounds. Set acceptance targets for latency, recognition, intelligibility, heat and power before comparing runs.
- [ ] Measure a CPU baseline with Whisper Tiny English, a small quantized language model and a local voice. Compare eSpeak NG and a candidate neural voice. Use a bench microphone and independent output.
- [ ] Compare cold starts, models held together in RAM and sequential loading. Record peak resident memory, swap, context size, recognition errors, first token, generation rate, first audible response and end-to-end turn time.
- [ ] Run matched trials of supported GPU or NPU backends. Record actual offloaded operators, fallback and conversion costs. Mark unusable combinations with the observed reason.
- [ ] Compare sustained temperatures, throttling and power draw. Test offline after reboot. Save configurations and distributions across repeated runs, including slow turns.
- [ ] Select the default and a lower-resource fallback. Pass the measured envelope to M6 for enclosed retesting.

## Open questions

- Which model or voice benefits most from remaining resident? Does a larger recognizer justify its latency?
- Can the system keep listening during output without transcribing itself?
- Does acceleration improve total turn time after preprocessing and data transfer?

## Acceptance

Publish a reproducible benchmark table with sample counts, median and tail latency, quality observations, memory, temperatures and power. Demonstrate an offline turn after a cold boot. Identify the selected combination, tradeoffs and explicit fallback triggers.
