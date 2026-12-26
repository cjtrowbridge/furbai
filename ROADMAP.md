# FurbAI roadmap

Build a locally intelligent 1998 Furby that recognizes its household, speaks in character and can turn toward someone from the wrist of a robotic arm.

**Start with [M1](roadmap/01-teardown.md).** Give the donor an ID, photograph it and record what works before opening it. Keep the original controller installed through the stock electrical captures in M2. Published research is complete for the first design comparison. No donor measurements, prototype runs or payload tests have been recorded.

## Milestones

This is the canonical sequence and dependency map. Each linked roadmap owns its checklist, findings, open questions and completion criteria. The last column gives the evidence needed to finish.

| Milestone | Current position | Depends on | Completion evidence |
| --- | --- | --- | --- |
| [M1 · Original Furby teardown](roadmap/01-teardown.md) | Ready | Donor access | Identified specimen, stock behavior recordings, photos and inventory |
| [M2 · Electrical reverse engineering](roadmap/02-electrical.md) | Published sources compared | M1 | Revision-specific measurements, captures and reviewed interface choice |
| [M3 · ESP32 prototype](roadmap/03-esp32.md) | Design proposed | M2 for live wiring | USB input, repeatable positioning, fault stops and recovery |
| [M4 · Original speech hardware](roadmap/04-speech.md) | Protocol evidence reviewed | M2 captures and M3 for driven tests | Separate replay and synthesis results, selected voice path and fallback |
| [M5 · Orange Pi AI benchmarking](roadmap/05-inference.md) | CPU baseline pending | Target board, independent of M1–M4 | Reproducible offline measurements and selected model set |
| [M6 · Mechanical integration](roadmap/06-mechanical.md) | Mount concept documented | M1 dimensions, M3–M5 hardware and load data | Fit, power, heat and wrist tests on the assembled payload |
| [M7 · Personality and cognition](roadmap/07-personality.md) | Character defined | M5 for runtime tests | Reproducible dialogue, memory and behavior tests |
| [M8 · Autonomous operation](roadmap/08-autonomy.md) | Integration pending | M3–M7 | Documented offline demonstration, fault recovery and repeatable setup |

M5 benchmarking and M7 dialogue design can begin during the teardown. M6 fit studies can start with M1 dimensions. Final packaging depends on the selected electronics. Run M4’s passive observations during M2 so the stock controller is still available. M8 starts on a stationary bench before using the arm.

## Decisions and evidence

- The [published comparison](research/findings.md) favors testing a removable harness while retaining the original mainboard. M2 owns the decision to adopt or reject it for each revision. Published pad numbers are research references.
- The [character brief](docs/personality.md) defines FurbAI’s identity. The [Technic baseplate](hardware/mechanical/technic-baseplate.md) is a project goal. Neither a working dialogue service nor a load-rated printed part exists yet.
- The [build and deployment tasks](TODO.md) belong to M3, M5 and M8. Follow the [operator guide](README.md#build-and-deployment-bootstrap). Complete target-specific prerequisites as soon as the corresponding work needs device access. M8 owns the final combined recovery test. The current pipeline prepares the workspace and checks source. It does not build, deploy or flash either target.

### Recording a finding

Add each result to its owning milestone with **date, specimen or software revision, question, method, result, evidence link, decision and limitations**. Use the [research evidence rules](research/README.md#evidence-rules) for published claims. Keep design choices distinct from measurements. A failed experiment is a useful result when the conditions and remaining alternatives are explicit.

When evidence changes a decision, link the superseded result and explain why. Update affected downstream milestones and the status here in the same change. Check off a task when its evidence exists. Mark a milestone complete only when its acceptance criteria are met. Keep task execution plans in [plans](plans/current/index.md) and the activity history in the journal.

[Project overview](README.md) · [Research library](research/README.md) · [Bill of materials](hardware/bom.md)
