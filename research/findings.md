# Connecting an ESP32 to a 1998 Furby

**Recommendation for the first prototype:** use a removable test harness at the original controller interface. Keep the stock mainboard, motor stage and sound board available. Start by observing the intact toy. Isolate the stock controller before the ESP32 drives anything. The eventual target is a removable controller daughterboard if the harness passes the tests below.

This is the conclusion of the published-source comparison. No FurbAI specimen has been measured. The [contact comparison](pinout-comparison.md) is a cross-reference for identifying signals, not a wiring diagram.

## Choosing an architecture

| Approach | What the published work demonstrates | Consequence for FurbAI |
| --- | --- | --- |
| Remove both daughterboards | The [Arduino conversion](https://www.instructables.com/Control-a-Furby-with-Arduino-or-other-microcontrol/) gives access to the motor and sensors. The [republished instructions, steps 2–3](https://duino4projects.com/control-furby-arduino-microcontroller/) show what was removed. | Useful for testing motion alone. It removes the very sound path we want to investigate. |
| Replace the controller and retain the sound board | [Spirit’s U1 footprint](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/hardware/the-spirit-board.kicad_pcb#L1808-L2083) and [controller firmware](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/firmware/src/main.cpp#L115-L128) provide a concrete ESP32-C6 precedent. | Strongest match for preserving the toy. Adapt the approach on a harness so uncertain signals remain accessible. |
| Replace the entire mainboard | [FurPy’s design](https://github.com/gsswrk/furpy-v2/blob/96db3a99fa8c89bcf662735dfd08a95afc26d259/README.md) integrates new motor, microphone and speaker circuitry. Its [driver exercise](https://github.com/gsswrk/furpy-v2/blob/96db3a99fa8c89bcf662735dfd08a95afc26d259/motor.py) targets that replacement. | Keep as a fallback for a damaged donor or an incompatible stock driver. It requires new electrical and mechanical validation and gives up the original audio path as designed. |

A harness is a way to test the second architecture before committing to a PCB. It is not evidence that the donor has a socket. Photograph and trace the assembly first. If the controller is soldered, a removable adapter may still require initial rework.

## What the sound evidence resolves

[Brown’s circuit drawing](https://juanitahydabrek.com/furby/docs/schematics/furby.pdf#page=3) shows serial labels alongside the EEPROM. [Heidebrecht’s redraw](https://juanitahydabrek.com/furby/docs/schematics/Furby_Remade.pdf#page=5) derives from Brown. Counting those as independent observations would overstate confidence. [BlueSyncLine](https://bluesyncline.gitlab.io/furby/index.html) identifies the TI coprocessor’s speech and IR roles from the main CPU side. Its account does not decode the TI firmware.

The apparent data-bit numbering discrepancy in Spirit **can be resolved within that project**. Trace each U1 pad through Q3–Q6 in the [PCB](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/hardware/the-spirit-board.kicad_pcb) and [schematic](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/hardware/the-spirit-board.kicad_sch), then compare the [firmware declarations](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/firmware/src/main.cpp#L115-L128) with the [bit masks](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/firmware/src/main.cpp#L425-L441).

| Spirit U1 pad | PCB label | Spirit translation path | Firmware name and bit weight |
| --- | --- | --- | --- |
| 15 | D0 | Q3 → IO3 | D1 · 1 |
| 16 | D1 | Q4 → IO4 | D2 · 2 |
| 17 | D2 (SDO) | Q5 → IO5 | D3 · 4 |
| 18 | D3 (SCLK) | Q6 → IO6 | D4 · 8 |

These are **Spirit design identifiers only**. The PCB numbers from zero and the software from one. A name-for-name copy would shift the bits. The SDO and SCLK aliases support investigating shared use with the EEPROM. They do not establish when either device owns those lines.

The [sender implementation](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/firmware/src/main.cpp#L433-L520) puts four bits on the bus, lowers /CTS, waits for /RTS high, raises /CTS, then checks for /RTS low. The introductory comment puts the final two events in the opposite order. The [timing notes](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/docs/soundcard_spec.md#L220-L233) support releasing /CTS before /RTS falls. The timeout path can also log a falling event without reading a low level. Compare raw line captures with the event log before treating software timestamps as physical edges.

The [Python API](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/software/spirit_board.py#L168-L196) accepts arbitrary hex sequences. The [protocol overview](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/docs/soundcard_spec.md#L25-L36) describes ROM playback, while the [payload analysis](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/docs/soundcard_spec.md#L378-L410) leaves the distinction between audio parameters and sample references open. Demonstrating playback of one captured sequence would establish replay only. Keep generated speech on an independent audio path until an independently encoded utterance works. See the [capture plan](speech-protocols.md).

## What to borrow for movement

| Implementation | What its code actually does | Design implication |
| --- | --- | --- |
| [Spirit forward and reverse](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/firmware/src/main.cpp#L626-L649) | Sets direction, waits for a requested duration and stops. | Useful as a direction test. There is no position correction in those functions. |
| [FurPy motor example](https://github.com/gsswrk/furpy-v2/blob/96db3a99fa8c89bcf662735dfd08a95afc26d259/motor.py#L21-L49) and [button test](https://github.com/gsswrk/furpy-v2/blob/96db3a99fa8c89bcf662735dfd08a95afc26d259/bellybutton_motorsensor.py#L7-L50) | One alternates timed runs. The other polls a button and end input. | The examples do not substantiate the README’s description of feedback positioning in motor.py. Do not import its nominal pulse count. |
| [Planet-Laterna position loop](https://github.com/Planet-Laterna/Furby-Modification/blob/bc1173ef5767ac28ec819b3a513ffe9c13b489a1/controller_no_rtos.ino/controller_no_rtos.ino.ino#L22-L42), [homing](https://github.com/Planet-Laterna/Furby-Modification/blob/bc1173ef5767ac28ec819b3a513ffe9c13b489a1/controller_no_rtos.ino/controller_no_rtos.ino.ino#L78-L95) and [interrupts](https://github.com/Planet-Laterna/Furby-Modification/blob/bc1173ef5767ac28ec819b3a513ffe9c13b489a1/controller_no_rtos.ino/controller_no_rtos.ino.ino#L188-L201) | Counts encoder edges with signed direction and zeroes the count at home. Its target loop can wait indefinitely if feedback stops. | Best software starting point for positioning. Add independent travel deadlines, missing-edge detection and a motor inhibit that survives a controller reset. |

[Planet-Laterna credits](https://github.com/Planet-Laterna/Furby-Modification/blob/bc1173ef5767ac28ec819b3a513ffe9c13b489a1/README.md) both the Arduino conversion and [amurison718’s earlier positioning project](https://www.hackster.io/amurison718/furby-hacked-hot-wired-and-channeling-cartman-2de255). That lineage supports reuse of the control idea, not an independent pinout vote. Its [interrupt setup](https://github.com/Planet-Laterna/Furby-Modification/blob/bc1173ef5767ac28ec819b3a513ffe9c13b489a1/controller_no_rtos.ino/controller_no_rtos.ino.ino#L338-L345) zeroes on a rising edge, while homing waits for a low level. Those may be opposite boundaries of the home window. Measure both edges in both directions before defining zero.

## Electrical findings and feature gaps

The [Spirit netlist in the board file](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/hardware/the-spirit-board.kicad_pcb) shows several different boundary circuits. Search the reference designators below in the [KiCad schematic](https://github.com/Julespeak/the-spirit-board/blob/95d20f6c2560251b2a2109a724655bf3ae11f4b1/hardware/the-spirit-board.kicad_sch).

- Q1–Q8 are BSS138 stages for initialization, handshake output, data, gear illumination and power control. R12/R13 and R25/R26 are divider pairs for /RTS and gear rotation. The divider ratios are both 0.62 under ideal unloaded conditions. Actual output margins and edge speeds depend on the donor and receiver.
- U1 motor direction nets reach IO8 and IO7 directly. Feed, tummy, back and cam home use 3.3 V pull-ups R3, R22, R23 and R24. This describes Spirit’s assumptions about the attached circuits. Measure the donor with its original processor present and isolated before accepting those assumptions.
- Sound detection, EEPROM select, IR receive and reset are explicitly unconnected at U1. Leaving EEPROM select unconnected in this design does not establish a safe inactive state on another board. IR transmission through the speech processor also cannot substitute for reception.

Choose a carrier only after accounting for the required signals, USB, boot constraints and any external conditioning. The [ESP32-S3 native USB reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/usb-serial-jtag-console.html) describes a host link option. The Spirit C6 mapping cannot be transferred by GPIO number.

## Decision after bench testing

1. **Identify the specimen.** Match the [board revision and orientation](board-revisions.md), trace endpoints and save a baseline of normal operation before rework. If the layout differs, start a separate map.
2. **Prove electrical compatibility.** Complete the [measurement record](../hardware/original/pinout.csv) and [power-state checks](electrical-characteristics.md). Keep the motor disabled until reset, brownout and USB loss all leave it stopped.
3. **Prove control.** Demonstrate one input, repeated homing from both directions, a repeatable pose and a stop on lost feedback. Record the measured travel and time bounds used by the controller. See [motion tests](motor-control.md).
4. **Decide feature by feature.** Test playback, EEPROM selection, IR transmit, IR receive and sound detection separately. A failed new-speech experiment calls for independent TTS output, not replacement of a working motor stage.
5. **Choose the board.** Proceed with a removable controller PCB only when each required function has a verified path or an explicitly accepted substitute. Reconsider a full replacement if the stock board cannot safely support the required functions. Record remaining omissions alongside the revision-specific diagram.

The [source catalogue](related-projects.md) identifies the evidence behind this analysis. The GitHub links above point to the inspected revisions. No third-party firmware was run on a Furby.
