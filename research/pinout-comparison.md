# Published contact labels compared

**Research only.** These are claims about other boards. Numbers align the [source documents A, B and S](related-projects.md) for comparison. They do not establish physical correspondence, signal direction, safe voltages or ESP32 GPIO choices. B entries summarize selected labels from the drawing. S entries come from the KiCad FURBY footprint, including its net connections. A slash is part of a source label.

| Reported positions | A · Arduino conversion | B · Brown schematic | S · Spirit PCB | Interpretation |
| --- | --- | --- | --- | --- |
| 01 | Omitted | Function unclear | /INIT | A missing row cannot establish a spare contact. |
| 02 | Feed | /FEED | /FEED | Compare switch state at both ends. |
| 03, 04 | Reverse, forward | Reverse?, forward? | M_REVERSE, M_FORWARD | Names agree, actual travel direction remains untested. |
| 05, 06 | Gear illumination, power down | GEAR_LED_ON, /POWER_DOWN | GEAR_LED, /POWER_DOWN | Distinguish illumination from system power. |
| 07, 08 | Sound, light | /SOUND_IN, LIGHT | SOUND disconnected, LIGHT | S cannot validate the sound input. |
| 09, 10 | Inversion, tilt | UPSIDE DOWN, TILT | UPSIDE_DOWN, TILT | Test orientations separately. |
| 11 | EEPROM select | SELECT_EEPROM | EEPROM_SELECT disconnected | S leaves memory selection unresolved for a retained EEPROM. |
| 12 | Unspecified link | Link to second processor | /CTS | Candidate handshake line. |
| 13 | IR input | IR_IN | IR disconnected | Receive and transmit are separate questions. |
| 14 | Serial in | SERIAL_DATA_IN | /RTS_(SDI) | Check timing against memory selection. |
| 15, 16 | Unspecified links | Links to second processor | D0, D1 | Test for simultaneous data changes. |
| 17, 18 | Serial out, clock | SERIAL_DATA_OUT, SERIAL_DATA_CLOCK | D2_(SDO), D3_(SCLK) | Possible reuse between functions. |
| 19 | Reset | /RESET | /RESET disconnected | Do not conflate reset with initialization. |
| 20, 21 | Tummy, back | /TUMMY, /BACK | /TUMMY, /BACK | A omits a polarity marker for tummy. Measure both states. |
| 22, 23 | Rotation, home | GEAR_ROTATION, /CAM_HOME | GEAR_ROT, /CAM_HOME | Distinct feedback signals. |
| 24, 25 | Ground, supply | Multiple rails shown | GND, +5.31V | Labels alone cannot identify a safe supply on a donor. |

The most significant contradiction is in the **interpretation** of the speech links. The same conductor may serve different functions at different times. See the [protocol comparison](speech-protocols.md). A second issue is coverage. S names all four of its disconnected signals, so simply copying that board would leave gaps even if its footprint matched perfectly.
