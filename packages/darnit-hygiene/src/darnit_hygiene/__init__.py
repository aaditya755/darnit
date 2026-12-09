"""darnit-hygiene: Code Hygiene compliance checks."""


def register():
    """Register the Hygiene implementation with darnit.

    Called by darnit's plugin discovery via entry points.
    """
    from .implementation import HygieneImplementation

    return HygieneImplementation()


def get_framework_path():
    """Return the path to hygiene.toml for the darnit.frameworks entry point."""
    from pathlib import Path

    return Path(__file__).parent / "hygiene.toml"
