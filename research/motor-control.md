# Motor control and position feedback

The [code comparison](findings.md#what-to-borrow-for-movement) distinguishes timed motor tests from feedback positioning and identifies a possible mismatch between homing edges.

The [Arduino conversion and Brown drawing](related-projects.md) describe a stock motor stage, gear illumination, rotation sensing and a cam reference. Brown marks direction names as uncertain. [Spirit’s PCB](pinout-comparison.md) carries both motor controls and both feedback labels. [FurPy](https://github.com/gsswrk/furpy-v2) uses a TB6612FNG and conditioned feedback on its own board. Its reported pulse count is a comparison point, never a calibration constant for FurbAI.

| Observation on the stock unit | Decision it informs |
| --- | --- |
| Record both control lines, actual motion and the coast or brake interval during start, reversal and stop. | Determine what the existing driver requires to stop safely. |
| Compare illumination state, rotation edges and home transitions across several full cycles. Record which edges were counted. | Establish repeatability, missed pulses and an independent reference. |
| Record beak, eyelid, ear and body positions at the same count when approached from either direction. | Quantify backlash and identify reachable poses. |

[Planet-Laterna](https://github.com/Planet-Laterna/Furby-Modification) exposes separate eye and mouth commands. Software commands do not establish independent actuators. A future controller must demonstrate a safe stop on reset, missing feedback and host loss before unattended motion.
