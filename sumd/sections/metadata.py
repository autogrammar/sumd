"""sumd.sections.metadata — MetadataSection.

Only label input formats supported by parsed data and the provenance collected
by RenderPipeline. An input format does not imply a runtime dependency.
"""

from __future__ import annotations

from sumd.sections.base import RenderContext, Section
from sumd.sections.utils.should_render import always


class MetadataSection:
    """Render ## Metadata — always present, all profiles."""

    name: str = "metadata"
    level: int = 2
    profiles: frozenset[str] = frozenset({"minimal", "light", "rich"})

    should_render = always

    def render(self, ctx: RenderContext) -> list[str]:
        L: list[str] = []
        a = L.append
        a("## Metadata")
        a("")
        a(f"- **name**: `{ctx.name}`")
        a(f"- **version**: `{ctx.version}`")
        if ctx.py_req:
            a(f"- **python_requires**: `{ctx.py_req}`")
        if ctx.license_:
            a(f"- **license**: {ctx.license_}")
        if ctx.ai_model:
            a(f"- **ai_model**: `{ctx.ai_model}`")
        formats = ["SUMD"]
        has_doql = any(ctx.doql.get(key) for key in ("app", "entities", "workflows"))
        if has_doql and any(name in ctx.sources_used for name in ctx.doql.get("sources", [])):
            formats.append("DOQL")
        if ctx.scenarios and f"testql({len(ctx.scenarios)})" in ctx.sources_used:
            formats.append("testql")
        if ctx.tasks and "Taskfile.yml" in ctx.sources_used:
            formats.append("taskfile")
        a(f"- **ecosystem**: {' + '.join(formats)}")
        if ctx.openapi.get("title"):
            a(
                f"- **openapi_title**: {ctx.openapi['title']} v{ctx.openapi.get('version', '')}"
            )
        a(f"- **generated_from**: {', '.join(ctx.sources_used)}")
        a("")
        return L


# Verify the class satisfies the Section protocol at import time
assert isinstance(MetadataSection(), Section), (
    "MetadataSection does not satisfy Section protocol"
)

__all__ = ["MetadataSection"]
