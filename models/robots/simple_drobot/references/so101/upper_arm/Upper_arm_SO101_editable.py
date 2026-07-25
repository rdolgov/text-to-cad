"""Compatibility entry point for the reusable SO-101 upper-arm component.

The editable implementation now lives under ``simple_drobot/components`` so
other robot generators can reuse the complete fused arm without importing a
reference-folder implementation.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType

from build123d import Location, Shape


UPPER_ARM_COMPONENT_SOURCE = (
    Path(__file__).parents[3]
    / "components"
    / "so101_upper_arm"
    / "Upper_arm_SO101.py"
)


def _load_upper_arm_component() -> ModuleType:
    spec = spec_from_file_location(
        "simple_drobot_so101_upper_arm",
        UPPER_ARM_COMPONENT_SOURCE,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError(
            f"Could not load upper-arm component source: {UPPER_ARM_COMPONENT_SOURCE}"
        )
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_UPPER_ARM_COMPONENT = _load_upper_arm_component()


def gen_step() -> Shape:
    """Return the reusable upper-arm component for this legacy entry point."""
    return _UPPER_ARM_COMPONENT.gen_step()


def st3215_preview_location() -> Location:
    """Return the shared component's installed-servo preview pose."""
    return _UPPER_ARM_COMPONENT.st3215_preview_location()


if __name__ == "__main__":
    from ocp_vscode import show

    show(gen_step())
