# A printed LEGO Technic baseplate for FurbAI

The goal is to replace a robotic arm’s hand with FurbAI. For the first demonstration, have the arm turn FurbAI toward a person, pause and return to center. Keep the mount rigid. Use the arm’s joints for movement so the connector never needs to act as a friction hinge.

## Proposed load path

1. **Furby to cradle.** Locate the stationary chassis inside a shallow printed cradle. Look for existing fasteners or a removable capture feature. Leave clearance for body rocking, the battery door, speaker, fur and service access. Check a full cam cycle before finalizing the shape.
2. **Cradle to Technic frame.** Start with two widely spaced, parallel Technic liftarms captured in printed channels under the plate. Give each rail a shoulder to bear against and a removable keeper to prevent it lifting out. Use ribs with rounded roots between the cradle and channels. Keeping the pin sockets in genuine liftarms makes worn parts replaceable.
3. **Frame to wrist.** Join the rails with crossmembers and use separated attachment points fore and aft on both sides. The spacing resists twisting and pitching. Add a diagonal or rigid triangular side brace if the rectangle skews under load. Keep the assembly close to the wrist to reduce leverage. A separate wrist adapter can accommodate the actual hand attachment once its geometry is known.

Use an independent, suitably rated restraint between the chassis and wrist during testing. Keep it short enough to catch a loose assembly without winding into a joint. Route the USB or power lead separately with strain relief and enough slack for the entire sweep.

## Connection references

| Design question | Where to look | How to apply it |
| --- | --- | --- |
| How do we stop the frame from skewing? | [LEGO Education — Structures](https://education.lego.com/en-us/lessons/advancing-with-spm/structures/) compares rectangular and triangular frames. | Push sideways on the unloaded mock-up. Add a diagonal across any bay that changes shape, then repeat. |
| How should beams reinforce a joint? | [LEGO Education — Building a Strong LEGO Model, p. 5](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltc44c79bdd4d43b62/613ab169ab64c62537a8113c/Engineering_Design_Notebook_Build_to_Launch.pdf?locale=en-us#page=5) illustrates overlapping seams and Technic reinforcement. | Bridge joints with continuous members and stagger the seams between layers. Avoid a single pivot line through the entire mount. |
| How do printed holes retain pins? | [KapyCAD — Technic-compatible parts](https://kapycad.com/en/academy/standards/lego-technic) illustrates pitch, collar seating, tip relief and friction pins. This is a third-party geometry reference. | Lay out neighboring hole centers on a nominal 8 mm pitch. For direct printed sockets, test both face recesses and the wall thickness so the collar seats and the split tip can expand. |
| What does the wrist have to carry? | [Universal Robots — Payload Inertia](https://www.universal-robots.com/manuals/EN/HTML/SW10_10/Content/prod-usr-man/software/PolyScopeX/polyx-application/polyx-TCP_Inertia.htm) illustrates how mass distribution affects a robot payload model. | Use the actual arm’s manual for its limits. Include the adapter, battery and electronics when measuring the installed assembly. |

### Check fit before printing the full plate

Print one short rail channel and keeper in the intended material and layer orientation. If testing printed sockets, include a row of at least three holes so a real beam checks accumulated spacing error. Vary one clearance at a time. Record the printer, material, orientation and measured fit. Check that both end pins seat simultaneously without bowing the beam, then inspect for looseness, whitening or cracks after repeated assembly.

Friction pins can help a fixed joint stay snug. Provide a positive mechanical capture against withdrawal and a separate restraint for the payload. None of the geometry references establishes a working load for this assembly.

## Before moving the arm

- Measure the wrist mounting pattern, available rotation, complete payload mass and center of mass in the most extended pose. Estimate the static wrist moment as mass × gravitational acceleration × perpendicular distance from the wrist axis to the gravity line through the center of mass. Check the actual arm’s payload, moment and inertia limits, including acceleration and stopping. Static torque alone cannot establish a safe motion envelope.
- With the arm secured and unpowered, test the mount over a padded support using a dummy with matching mass and center of mass. Look for twist, joint separation, pin migration and gradual sag. Mark the initial rail positions so any slip is visible.
- Keep people clear of the swept volume. With the dummy still fitted, use the arm’s reduced-speed mode and a small, bounded turn. Check cable slack and clearance at both ends and confirm stopping behavior according to the arm manual. Inspect the mount again after repeated cycles.
- Stop on any creep, cracking, loosening, snagging or unexpected motion. Resolve it before fitting FurbAI. Record the tested load, angle, speed, cycle count and observed deflection alongside the eventual CAD files.

The wrist model, chassis dimensions, allowable load and print settings remain open. No plate has been fabricated or load-tested.
