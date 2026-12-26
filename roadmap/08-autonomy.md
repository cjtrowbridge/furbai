# M8 · Autonomous operation

[Project roadmap](../ROADMAP.md) · Requires [M3](03-esp32.md), [M4](04-speech.md), [M5](05-inference.md), [M6](06-mechanical.md) and [M7](07-personality.md)

**Goal:** demonstrate an offline companion that listens, responds, remembers and moves within the limits of the tested assembly.

## Findings and decisions

The [current bootstrap](../README.md#build-and-deployment-bootstrap) validates preparation only. Device deployment and flashing stay disabled until the [target contracts](../TODO.md), hardware checks and recovery procedures exist. A model response cannot authorize unrestricted motor or arm control.

## Work

- [ ] Freeze a tested hardware, firmware, OS, model and configuration manifest. Verify both build artifacts and rehearse recovery before enabling deployment.
- [ ] Define startup order, health checks, USB negotiation, time synchronization and degraded operation when a component is absent. Start stationary with outputs inhibited.
- [ ] Integrate microphone, touch, gesture and speech events. Check audible response timing, interruption, self-trigger suppression and movement while inference is busy.
- [ ] Demonstrate a complete stationary session offline, including memory recall after reboot, idle behavior, sleep, wake and orderly shutdown.
- [ ] Integrate an arm controller that accepts only tested poses and motion bounds. Define who enables motion, who can stop it and how restart is authorized. Test with simulation and a dummy before supervised use.
- [ ] Inject USB loss, missing feedback, inference stalls, invalid requests, power warnings and arm communication loss. Log expected versus actual stop, fallback and recovery behavior.
- [ ] Run repeated sessions within M6 limits. Record latency, temperatures, power, recurring faults and mechanical wear. Publish setup, rollback, diagnostics and known limitations.

## Open questions

- Which interactions remain available if speech, the Pi or the arm goes offline?
- How are competing gestures, speech interruptions and power events ordered?
- What evidence supports the operating duration and movement limits we publish?

## Acceptance

Reproduce a cold boot, greeting, remembered object, touch reaction, bounded turn and return, interruption, controlled stop and restart from the documented configuration. Include a results matrix for each injected fault. No unexpected motion on boot, after disconnect or on reconnection. Record the tested operating envelope and any supervision still required.
