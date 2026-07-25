# SO-101 Upper Arm Component

## Source and outputs

- `Upper_arm_SO101.py` is the reusable source of truth.
- `Upper_arm_SO101.step` is generated; never edit it directly.
- `reviews/` stores visual verification snapshots.
- The immutable imported base remains at
  `../../references/so101/upper_arm/Upper_arm_SO101.step`.
- The legacy editable entry point at
  `../../references/so101/upper_arm/Upper_arm_SO101_editable.py` delegates to
  this component.

## Shared motor bay

- Import and call `../st3215_motor_bay/ST3215_rear_motor_bay.py::gen_step()`.
- Do not copy or modify the bay's fit-critical cavity in this component.
- The bay's local attachment datum is `X=0`; this arm places it 0.8 mm inside
  the trimmed negative-X edge.
- Keep the arm-side rounded loft separate from the common bay generator, then
  fuse the trimmed arm, placed bay, and transition into one valid solid.
- The common bay has a closed attachment wall, so physical use still requires
  a separate cable-route decision.

## Validation

Regenerate the reusable component and legacy entry point explicitly, inspect
both, confirm their geometry is identical, and snapshot the reusable STEP.
