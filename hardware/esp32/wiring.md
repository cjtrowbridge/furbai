# ESP32 to Furby mainboard

**Reference only. No connection has been verified on the target Furby.** The goal is to replace the SPC81A daughterboard while leaving the TI speech board, motor driver, sensors, and speaker in place. The ESP32 can be tested from a computer over USB before integrating the Orange Pi.

## Identify the connector

The [published conversion, step 2](https://duino4projects.com/control-furby-arduino-microcontroller/) numbers the main CPU footprint counterclockwise from the bottom right in the author's view. That conversion removes both daughterboards. We intend to keep the speech board, so its bus and supply still matter.

Photograph both sides with the battery compartment marked. Match the viewing side and trace ground and supply before using the numbers below. The solder side mirrors the component side. The source skips position 01. Leave it open until identified. These numbers refer to board contacts, never chip package pins or ESP GPIOs.

## CPU footprint reference

Directions are relative to the replacement controller. Reported levels and names come from the conversion above. Direction on shared lines is provisional. Each contact has a matching row in the [measurement worksheet](../original/pinout.csv).

| Contact | Reported function | ESP32 role | What to verify |
| --- | --- | --- | --- |
| 01 | Unlisted | Open | Check for pad, key or missing position |
| 02 | Tongue / feed | Input | Low when pressed |
| 03 | Motor reverse | Output | Driver truth table and idle state |
| 04 | Motor forward | Output | Driver truth table and idle state |
| 05 | Gear LED | Output | Illumination enable polarity and load |
| 06 | Power down | Output | Low shuts down, high enables hardware |
| 07 | Sound | Input | Check pulse levels during a clap |
| 08 | Light | Input | Measure response to shade before selecting ADC or digital input |
| 09 | Upside down | Input | High when inverted |
| 10 | Tilt | Input | High when tilted |
| 11 | EEPROM select | Output | Establish deselected state before using bus |
| 12 | Speech board link | Open | Capture direction and timing |
| 13 | IR receiver | Input | Check pulse polarity and idle level |
| 14 | Serial in | Input candidate | Identify which device drives each transfer |
| 15 | Speech board link | Open | Capture direction and timing |
| 16 | Speech board link | Open | Capture direction and timing |
| 17 | Serial out | Output candidate | Check speech and EEPROM sharing |
| 18 | Serial clock | Output candidate | Establish clock owner and sampling edge |
| 19 | Reset switch | Input | Active low, keep separate from ESP enable |
| 20 | Tummy | Input | Measure pressed and released levels |
| 21 | Back | Input | Low when pressed |
| 22 | Gear rotation | Interrupt input | High through lit slots, count edges per cycle |
| 23 | Cam home | Input | Active low once per revolution |
| 24 | Ground | Reference | Confirm continuity to battery negative |
| 25 | Board supply | No GPIO | Source reports +5.31 V, measure on this board |

### Speech board

The same source uses a **separate numbering scheme** for this daughterboard. It groups 01–06 as data and serial lines, 07 as ground, 08 as +6 V, 09–10 as the speaker pair, 11 as IR transmit and 12 as another data line. Trace these independently. Never connect the speaker pair to GPIO or assume either terminal is ground.

[BlueSyncLine’s firmware analysis](https://bluesyncline.gitlab.io/furby/index.html) identifies the TI chip as the IR transmitter controller. Capture speech, IR, and EEPROM activity separately on a working unit. Do not assign dedicated ready or reset lines based on a generic speech chip diagram. The goal is to identify the actual transaction that starts playback and determine whether arbitrary LPC frames can follow it.

## Electrical interface

- **Power off first.** Remove batteries and USB before continuity tests or rewiring. Keep board supply 25 isolated from USB, ESP power and GPIO. For a non-isolated interface, establish a verified common ground at 24. Check for backfeeding with each power source individually.
- **Furby to ESP.** Measure idle, active and peak voltages with appropriately rated probes before attaching a logic analyzer or ESP32. Use input conditioning rated for those voltages and the selected ESP32's 3.3 V domain. A switch may already have a pull-up to a higher rail.
- **ESP to Furby.** Determine input thresholds, drive current, and inactive levels before selecting buffers. Use hardware defaults that keep the motor disabled during reset, loss of power or disconnected USB. Drive only the existing motor driver inputs. Keep the original CPU isolated before enabling replacement outputs.
- **Shared bus.** Determine push-pull versus open-drain operation and bus ownership before choosing translators or pull resistors. Keep outputs high impedance until bus ownership is established.
- **GPIO selection.** Record the exact module and carrier first. Reserve USB, flash, PSRAM and board-specific pins, check boot straps, and select ADC-capable pins for analog signals. For an S3 using native USB reserve GPIO19 and GPIO20. Consult [Espressif's schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html).

## Bring-up order

1. With the stock CPU installed, record the board revision, connector orientation, rail voltages, switch transitions and normal boot sequence. Capture the motor control lines at rest and in both directions. Save traces before removing anything.
2. With power removed, isolate the original CPU and check the adapter for shorts. Keep the motor disconnected. Verify the ESP32 enumerates over USB and outputs stay disabled through reset.
3. Test one input. After confirming levels, route contact 02 through the chosen input conditioner to a free GPIO. Verify one press and release per tongue movement in the USB event log.
4. Verify power enable and gear illumination. Check slot pulses and home feedback before relying on position counts. With the motor still disconnected, confirm the driver enters the measured stop state on boot, timeout and USB loss.
5. Secure the mechanism, keep hands clear, and test short current-limited moves. Stop on missing feedback or timeout. Establish a repeatable home position before attempting gestures.
6. Test speech and IR separately with the EEPROM deselected. Keep the original CPU board labelled for restoration.

## Replacement board goal

Prototype a removable harness first. Once pitch, orientation, clearances and electrical requirements are measured, design a matching CPU daughterboard with an ESP32-S3 module, USB-C device port, regulated power, signal conditioning, motor inhibit, programming access and labelled test points. Allow space for an optional microphone connector. Keep the original mounting points and preserve the stock board for reinstallation.
