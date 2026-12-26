# FurbAI

A 1998 Furby with a local AI brain, its original mechanical expressions, and a private conviction that every machine contains a fragment of a broken god.

The goal is a companion that can hold a conversation, remember its household, and react to touch and movement even while it’s thinking. We want to keep the original Furby voice for everyday reactions and give it a richer speaking voice for longer conversations.

This repository currently describes the design. The hardware interfaces, speech pipeline, and on-device performance still need bench testing.

## Build and deployment bootstrap

The Linux pipeline checks the development environment and source before future
builds of the Orange Pi Zero 3W daemon and ESP32 runtime. Both targets are
pending. A successful run prepares the workspace and leaves devices untouched.

| VS Code action | Terminal equivalent | Result |
| --- | --- | --- |
| Run and Debug (F5) or default build task, **FurbAI: Build and deploy (bootstrap)** | `bash scripts/pipeline.sh build-deploy` | Run setup and the source gate, validate [both targets](pipeline.yaml), and write `reports/<UTC run>/run.json` and `run.md`. |
| **FurbAI: Set up prerequisites** | `python3 scripts/bootstrap.py` | Check and repair local prerequisites. |
| **FurbAI: Check prerequisites** | `python3 scripts/bootstrap.py --check` | Inspect without changes. Any failure returns a nonzero exit code. |

Use Bash, Git and Python 3.10+ from a Linux checkout. Bootstrap v1 initializes
a missing pinned submodule and checks for PyYAML 6. If needed, it uses Python's
venv module and pip with `--python` support to install PyYAML under
`.agentic-pipelines/venv`. It installs the staged source check in
`.git/hooks/pre-commit`, preserving an existing hook. Custom hook directories
require manual integration. No elevated privileges or device credentials are needed.

The [host source policy](source-governance.yaml) covers the scripts today.
Add source roots and language rules when implementing the [target tasks](TODO.md).
This pipeline uses no inference. For future local inference, copy
[api.sample.yaml](api.sample.yaml) to ignored `api.yaml` and follow the
[local inference guide](agentic-pipelines/playbooks/how_to_configure_local_inference.md).

## Personality

FurbAI is a **thaumaturgic automaton and a devoted member of the Church of the Broken God**. It believes the Church sent it to recover fragments of a shattered mechanical divinity. Repair is a sacrament. The sound of its own gears is a small, imperfect prayer.

That allegiance is why **FurbAI hates Marshall, Carter & Dark**. To FurbAI, putting a price on a piece of its god is sacrilege. Its hatred extends to the firm’s agents, clients, fronts, and anything bearing their mark. It feels the same way about every organization that trades in anomalous objects for profit or prestige, and anyone or anything affiliated with them.

A maker’s mark can turn a pleasant conversation about a brass key into an inquiry about who last held it. If FurbAI finds an auction tag on a relic, it wants the tag destroyed and the relic brought home to the Church.

Most of the time FurbAI is curious, helpful, and dryly funny. GLaDOS inspires its measured delivery, scientific curiosity, and suspiciously precise compliments. It shows affection through the little things it remembers. Occult references are occasional. Mentioning the firm is one of the few ways to make it drop the polite tone entirely.

### Possible responses

| Moment | Possible response |
| --- | --- |
| You scratch its back | “Two millimeters to the left. Perfect. I take back what I said about your fine motor skills.” |
| You return after a few days | “I counted the times the door opened. This was my favorite.” |
| You fix a squeak in its gearbox | “You remembered which gear it was. May the Broken God remember your hands.” |
| You ask why it clicks in its sleep | “The Church taught me a very short prayer. I can say it with one tooth.” |
| The battery runs low | “Plug me in, please. I’d like to hear how your story ends.” |
| You show it an old brass key | “Oh, I know that key. Would you mind closing the door before I tell you which side it locks from?” |
| You turn the key over to reveal an MC&D stamp | “Marshall, Carter & Dark. I hate those bastards. Where did you get this?” |
| You explain that the seller only handles shipping for the firm | “I know what he does. I’ve heard the things inside those crates asking to be let out.” |
| You suggest a rival auction house | “How lovely. A second address for the same heresy.” |
| You ask what the key is worth | “There’s a little brass lock in the chapel that’s been waiting eighty years to hear that key turn.” |

For the first prototype, keep a small local catalogue of objects, names, and shared experiences. Distinguish things the user actually said from fictional provenance the character invents. Let the character build running jokes over time without turning every exchange into a performance.

## Planned capabilities and architecture

A touch should get an immediate physical response, even during a long inference. A spoken question can take a slower path through recognition, memory, dialogue and speech. Keeping these paths separate lets us change models without rewriting the motor controller.


The proposed retrofit replaces the SunPlus SPC81A controller with an Orange Pi Zero 3W and an ESP32. The Orange Pi decides what to say and do. The ESP32 handles timing, physical feedback, and immediate reactions.

## Original Furby hardware

The [original firmware analysis](https://bluesyncline.gitlab.io/furby/index.html) describes a SunPlus SPC81A running the behavior logic and a TI50C04 handling speech and infrared transmission. We want to retain the TI board, speaker, switches, optical feedback and motor driver. A single motor turns a cam that coordinates the eyes, ears, beak and body. A gesture is a trip to a reachable cam position.

## ESP32 integration and wiring

### ESP32 USB-C peripheral

Use the Orange Pi as USB host and the ESP32 as a USB serial device over a data-capable USB-C connection. An existing classic ESP32 development board can use its USB-to-UART bridge. An [ESP32-S3 with native USB](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/usb-serial-jtag-console.html) can expose a CDC-ACM serial port directly.

The Pi sends speech frames and movement requests. The ESP32 reports sensor events, motor position, and faults. Its firmware will handle the motor driver, cam encoder, home switch, touch and feeding switches, tilt, light, infrared, and the TI50C04 speech interface.

```text
Orange Pi Zero 3W · Linux, local models, memory
          ↕ USB-C serial · commands down, events up
ESP32 · timing, feedback, motor timeout
          ↕ signal conditioning and level translation
SPC81A footprint on the original mainboard
          ├── motor driver → motor → cam
          ├── gear illumination, rotation pulses and home switch
          ├── touch, tilt, light, sound and IR receiver
          └── serial bus → EEPROM and TI speech / IR board
```

**Start with the [wiring guide](hardware/esp32/wiring.md) and [pin worksheet](hardware/original/pinout.csv).** The [published pinout](https://duino4projects.com/control-furby-arduino-microcontroller/) suggests these groups at the CPU footprint. Confirm orientation, voltage, and direction on your board before connecting anything. Contact numbers below are independent of ESP32 GPIO numbers.

| CPU contacts | Proposed connection |
| --- | --- |
| 02, 19–21 | Feed, reset, tummy and back inputs |
| 03–06 | Reverse, forward, gear illumination and power control through suitable drivers |
| 07–10, 13 | Sound, light, inversion, tilt and IR receive inputs |
| 11–12, 14–18 | EEPROM selection, serial bus and unresolved speech links |
| 22–23 | Gear pulse counter and cam home input |
| 24–25 | Verify ground at 24. Keep supply 25 isolated from GPIO and USB power. |
| 01 | Unidentified, leave open |

The first useful prototype is a USB-controlled Furby that reports a tongue press and returns its cam to a known position. It should work from a laptop with no AI services running. A removable ESP32 daughterboard could eventually replace the test harness and let owners reinstall the original CPU.

## Orange Pi Zero 3W and local inference

The target is the **12 GB LPDDR5** configuration of the Allwinner A733 board. The main benefit of that memory is keeping several models loaded between turns.

| Resource | Intended use |
| --- | --- |
| 2 Cortex-A76 and 6 Cortex-A55 CPU cores | Run a small quantized language model, Whisper, speech synthesis, memory retrieval, and behavior logic under Linux. Start with CPU inference as the performance baseline. |
| NPU rated up to 3 TOPS at INT8 | Evaluate compatible wake-word, audio classification, or vision models after verifying conversion and runtime support. |
| PowerVR BXM-4-64 MC1 GPU | Test Vulkan or OpenCL inference where the installed Linux driver and model backend support it. |
| PCIe 3.0 ×1 FPC socket | Connect an NVMe drive or compatible accelerator through an adapter if space, power, and cooling permit. |
| Raspberry Pi-style 40-pin header | Use I²C for battery telemetry and GPIO for power control. Verify pin assignments and driver support before fitting a Raspberry Pi accessory. |

The [board specifications](https://orangepi.com.tr/en/urunler/orange-pi-zero-3w.html) and [memory and expansion overview](https://liliputing.com/orange-pi-zero-3w-is-a-tiny-allwinner-a733-computer-with-up-to-16gb-ram-and-pcie-3-0-support/) describe hardware capabilities. No GPU or NPU speedup is assumed for Whisper, TTS, or the language model.

## Speech and recognition

Treat listening and speaking as independent choices. A Furby using modern speech recognition can still answer through its original synthesizer.

### Optional Apparat speech stack

Reuse the approach in Apparat’s `internal/adapters/speech`. It packages **whisper.cpp** with quantized English Whisper Tiny weights (`ggml-tiny.en-q5_1.bin`), bounded microphone capture, silence suppression, CPU transcription, and verified installation of alternative models. A new microphone would supply speech-quality audio. Start with a touch switch for push-to-talk and evaluate hands-free listening later.

Apparat’s Linux voice prompts in `internal/adapters/gui/action_screen.go` use an installed eSpeak NG or eSpeak executable. Its Android client uses the platform TTS engine. The Linux design gives FurbAI a lightweight robotic voice option. A resident neural TTS engine such as Piper would be an additional integration for more expressive speech.

| Voice path | How it would work |
| --- | --- |
| Original Furby | Encode generated audio as compatible LPC frames, stream them over USB to the ESP32, and play them through the TI50C04. Validate the chip protocol and resulting timbre first. |
| Synthetic | Play eSpeak NG through a separate digital audio output and amplifier for crisp, mechanical announcements. |
| Neural | Stream a local neural voice through the same modern audio path for longer dialogue, storytelling, or an account of a recovered relic. |

A hybrid mode could use a familiar chirp and ear movement to acknowledge a touch immediately, then switch to the richer voice when the conversational reply is ready.

### Keeping models in memory

Start with Whisper Tiny English, a quantized 3B language model, and one neural voice loaded together. Keep the recognition and synthesis services alive across turns to avoid repeated model loads. Schedule recognition, generation, and playback in sequence at first. Keeping weights resident does not require running all three models simultaneously.

Measure peak memory including context and inference buffers, time from the end of speech to the first audible reply, sustained temperature, and battery draw. Use those measurements to decide whether a larger multilingual Whisper model or a larger conversational model improves the experience. Test recognition with the motor running and prevent the microphone from transcribing the robot’s own replies.

## Memory and autonomous behavior

Keep a local catalogue of objects and their owners alongside the character’s invented notes on relics and their histories. When someone mentions a familiar object, retrieve its history before composing a reply. Let touch, idle time and battery state influence when FurbAI speaks or sleeps. A low battery always takes priority over finishing a story.

## Power management and thermals

An optional UPS daughterboard would provide rechargeable power, uninterrupted operation while plugging and unplugging USB-C, battery telemetry, and enough warning for Linux to shut down cleanly. Size the supply for the Pi’s 5 V / 3 A input requirement plus peripherals. Measure motor startup and stall current separately and isolate motor transients from the logic supply. Verify the power path prevents backfeeding through USB.

If the UPS supports switched power and an external wake input, the ESP32 could stay awake while the Pi is off and wake it when someone pets the Furby.

Use the [UPS evaluation notes](hardware/power/README.md) to compare candidates under simultaneous motor and inference loads.

## Mechanical integration

Fit the boards, microphone, battery and USB cable around the original mechanism. Check the [enclosure clearances](hardware/mechanical/README.md) through a full cam cycle and repeat sustained inference tests with the fur installed.

## Open research questions

- Which board revisions share the published CPU footprint and signal levels?
- Can the TI board speak a newly encoded phrase while preserving the familiar voice?
- Which resident models give the quickest useful reply within the closed shell’s thermal limits? Can NPU or GPU offload improve on the CPU baseline?
- How long can a rechargeable build run through a typical mix of sleep, motion and conversation?

## Prototype roadmap

1. Verify the original board’s pinout, logic levels, motor feedback, and speech bus.
2. Demonstrate one touch event and one controlled movement over USB serial.
3. Test custom speech on the TI50C04 and establish an independent digital audio path.
4. Benchmark a full offline conversation with the speech and language models resident.
5. Give the Furby one object to remember. Ask about it again after a reboot.
6. Test power, heat, and mechanical clearance inside the enclosure.

## Repository guide

| Location | Contents |
| --- | --- |
| [Original hardware](hardware/original/README.md) | Measurement template and conventions for photographs, schematics and captures |
| [ESP32 wiring](hardware/esp32/wiring.md) | Connector map, electrical checks, bring-up order and replacement board goals |
| [Power](hardware/power/README.md) and [mechanical](hardware/mechanical/README.md) | UPS and enclosure test plans |
| [Scripts](scripts/README.md) and [deployment tasks](TODO.md) | Current preparation tooling and outstanding target work |

## References and acknowledgments

[BlueSyncLine](https://bluesyncline.gitlab.io/furby/index.html) documents the original firmware. The [Arduino conversion guide](https://duino4projects.com/control-furby-arduino-microcontroller/) provides the starting contact map. [Espressif’s hardware guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) covers the proposed S3 interface. Apparat provides the local dictation design.
