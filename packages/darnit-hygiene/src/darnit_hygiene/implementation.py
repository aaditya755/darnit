"""Code Hygiene compliance implementation for darnit."""

from pathlib import Path


class HygieneImplementation:
    """Code Hygiene Standard implementation."""

    @property
    def name(self) -> str:
        return "hygiene"

    @property
    def display_name(self) -> str:
        return "Code Hygiene Standard"

    @property
    def version(self) -> str:
        return "0.1.0"

    @property
    def spec_version(self) -> str:
        return "Hygiene v1.0"

    def get_framework_config_path(self) -> Path | None:
        # hygiene.toml sits next to this module; importlib.resources finds it
        # under both editable and wheel installs.
        from importlib.resources import files

        return Path(str(files(__package__) / "hygiene.toml"))

    def register_handlers(self) -> None:
        """Optional hook for custom step types and MCP tool handlers.

        Every control in hygiene.toml uses built-in step types, so there is
        nothing to register. Controls, SARIF rules, and remediations all come
        from hygiene.toml.
        """
