# M7 · Personality and cognition

[Project roadmap](../ROADMAP.md) · Dialogue design can start now · Runtime tests require [M5](05-inference.md)

**Goal:** sustain a recognizable character over time while keeping remembered facts, improvised mythology and physical actions distinct.

## Findings and decisions

The [character brief](../docs/personality.md) and [response examples](../README.md#possible-responses) establish FurbAI’s religious allegiance, dry humor and affection. These are creative decisions. No persistent memory or behavior engine has been demonstrated.

## Work

- [x] Record character canon, sample interactions and the distinction between remembered and invented history.
- [ ] Turn ordinary conversation, repair, absence, rival dealers and low battery into test scenarios. Include neutral questions where no occult reference is appropriate.
- [ ] Define memory records for people, objects, preferences and shared events. Store provenance and timestamps. Implement correction, deletion and bounded retrieval.
- [ ] Design idle, attentive, listening, speaking, interrupted, resting and low-power states. Define transition priority, cooldowns and triggers for spontaneous conversation.
- [ ] Map approved expressive intentions to known gestures. Send requests through a constrained behavior controller. Keep actuator limits and safety overrides independent of generated text.
- [ ] Run scripted and unscripted conversations on the M5 configuration. Review consistency, excessive repetition, invented memories, interruptions and response time. Record examples and adjustments.

## Open questions

- Which memories should survive reboot, and how can a household member inspect or remove them?
- When should FurbAI initiate an exchange, quietly react or leave someone alone?
- Does hostility toward the anomalous trade appear consistently without dominating everyday interactions?

## Acceptance

Demonstrate learning an object name, recalling it after restart, accepting a correction and forgetting it on request. Test a fictional origin story against the user’s account. Review sample transcripts for tone and memory provenance. Demonstrate a low-power interruption during a story and a rejected unsupported action.
