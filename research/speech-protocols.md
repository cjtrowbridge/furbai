# Speech, memory and IR

[Brown and the Arduino conversion](related-projects.md) use serial labels around the EEPROM. The [Spirit specification](https://github.com/Julespeak/the-spirit-board/blob/main/docs/soundcard_spec.md) describes four parallel data bits, a host-controlled /CTS strobe, a coprocessor /RTS response and a separate /INIT signal. USB serial between a computer and an ESP32 tells us nothing about this second interface.

The [PCB comparison](pinout-comparison.md) suggests a testable explanation. S labels three lines with both serial and handshake or data names. Some lines may change roles when the EEPROM is selected. The PCB calls the data lines D0–D3 while the specification calls them D1–D4. The [PCB and firmware comparison](findings.md#what-the-sound-evidence-resolves) reconciles the names by bit significance. Verify physical traces on the donor before translating any command.

## Discriminating observations

1. On an intact, identified unit, record startup, an ordinary speech event, an IR exchange and an identifiable memory transaction separately. Save simultaneous traces of candidate data, control and memory-select signals alongside audio or event timestamps.
2. Check whether the proposed clock has regular edges during memory selection. During playback, test whether four stable bits coincide with a strobe and a subsequent busy/ready transition. If the same contacts show both patterns in different windows, document those windows and who drives each line.
3. Repeat one phrase and compare it with a different phrase. Separate common initialization from phrase-specific payloads and identify timing differences. If memory selection cannot be observed, keep multiplexing unresolved.
4. Only after electrical validation and isolation of competing drivers, test whether a known transaction reproduces the same sound. Require a separately generated, recognizable new utterance before claiming arbitrary synthesis.

The specification discusses prerecorded sounds but also leaves long commands partly undecoded. Neither observation establishes that arbitrary LPC input works or that it is impossible. Keep digital speech output independent so the conversation prototype can proceed.
