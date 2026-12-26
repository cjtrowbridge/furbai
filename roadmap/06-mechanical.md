# M6 · Mechanical integration

[Project roadmap](../ROADMAP.md) · Starts with [M1](01-teardown.md) dimensions · Final fit uses [M3](03-esp32.md), [M4](04-speech.md) and [M5](05-inference.md)

**Goal:** fit the electronics inside the Furby and make a removable printed LEGO Technic baseplate that replaces a robotic arm’s hand.

## Findings and decisions

The [baseplate study](../hardware/mechanical/technic-baseplate.md) proposes a rigid cradle with captured liftarms and movement from the wrist. No print, payload rating or final wrist adapter exists. Use measured fit and the actual arm’s load limits.

## Work

- [x] Document [enclosure constraints](../hardware/mechanical/README.md), [power tests](../hardware/power/README.md) and connection references.
- [ ] Measure stationary datums, cam sweep, battery access, connectors, speaker path, airflow and cable bend radii. Mock up the internal layout and make service access reversible.
- [ ] Update the [bill of materials](../hardware/bom.md) with fitted mass and load data. Decide on tethered power or a UPS after testing peak demand, motor transients, USB backfeed and shutdown.
- [ ] If using a UPS, verify charging, cable transitions, low-battery reporting, controlled shutdown, cutoff, restart and runtime under mixed loads.
- [ ] Repeat M5 tests with the shell and fur installed. Check microphone noise, moving clearances and sustained temperature against component limits.
- [ ] Identify the arm and wrist pattern. Record payload, center of mass, moment, inertia, travel and stopping limits. Define cable routing, secondary retention and a clear test area.
- [ ] Model the cradle, braced rails and wrist adapter. Print fit coupons, test pin engagement and rail retention, then archive editable CAD, print files, orientation, material and settings.
- [ ] Check static slip and deformation with a matching dummy. Test bounded slow turns, stops and repeated cycles with the dummy before a supervised turn and return with FurbAI.

## Open questions

- Where can the cradle support the stationary chassis without restricting its rocking motion?
- Is a battery inside the moving payload worth the extra mass? Where can cables flex without wrapping?
- What angle, speed, duty cycle and load are supported by the tested assembly?

## Acceptance

Record full-cycle clearance, closed-shell heat and power results, the validated supply configuration and an assembly guide. Link dummy and actual payload tests with load, measured deflection, cycle count and inspection results. Require no slip, cracks, snagging or unexpected motion. A stationary demo alone leaves the wrist goal open.
