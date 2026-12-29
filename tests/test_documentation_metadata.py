"""Metadata describes observed inputs, independent of installed tools."""
from dataclasses import replace
from pathlib import Path

import pytest

from sumd.sections.base import RenderContext
from sumd.sections.metadata import MetadataSection


def render(context):
    return "\n".join(MetadataSection().render(context))


def ecosystem(context):
    return next(line for line in render(context).splitlines() if "**ecosystem**" in line)


def test_absent_and_filename_only_evidence(tmp_path: Path):
    context = RenderContext(proj_dir=tmp_path, name="Demo", version="1.2.3")
    assert ecosystem(context) == "- **ecosystem**: SUMD"
    labels = ["app.doql", "testql(1)", "Taskfile.yml"]
    empty = replace(context, sources_used=labels, doql={"sources": ["app.doql"]})
    assert ecosystem(empty) == ecosystem(context)
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize(
    ("facts", "source", "expected"),
    [
        ({"doql": {"app": "Demo", "sources": ["app.doql"]}}, "app.doql", "DOQL"),
        ({"scenarios": [{"name": "demo"}]}, "testql(1)", "testql"),
        ({"tasks": [{"name": "demo"}]}, "Taskfile.yml", "taskfile"),
    ],
)
def test_independent_inputs_need_source_and_facts(tmp_path: Path, facts, source, expected):
    context = RenderContext(proj_dir=tmp_path, **facts)
    assert ecosystem(context) == "- **ecosystem**: SUMD"
    with_source = replace(context, sources_used=[source])
    assert ecosystem(with_source) == f"- **ecosystem**: SUMD + {expected}"
    assert f"**generated_from**: {source}" in render(with_source)


def test_full_inputs_reproduce_the_previous_order_without_scanning(tmp_path: Path):
    context = RenderContext(
        proj_dir=tmp_path / "not-created",
        doql={"workflows": [{"name": "test"}], "sources": ["app.doql.less"]},
        scenarios=[{"name": "first"}, {"name": "second"}],
        tasks=[{"name": "build"}],
        sources_used=["Taskfile.yml", "testql(2)", "app.doql.less"],
    )
    assert ecosystem(context) == "- **ecosystem**: SUMD + DOQL + testql + taskfile"
    assert render(context).encode() == render(context).encode()
    assert not list(tmp_path.iterdir())


def test_real_doql_source_collector(tmp_path: Path):
    from sumd.extractor import extract_doql
    from sumd.pipeline import _doql_sources

    source = tmp_path / "app.doql.less"
    source.write_text("app {\n  name: Demo;\n}\n", encoding="utf-8")
    doql = extract_doql(tmp_path)
    context = RenderContext(proj_dir=tmp_path, doql=doql, sources_used=_doql_sources(doql))
    assert ecosystem(context) == "- **ecosystem**: SUMD + DOQL"
    assert "**generated_from**: app.doql.less" in render(context)
    assert ecosystem(replace(context, sources_used=["other.doql"])) == "- **ecosystem**: SUMD"
    assert list(tmp_path.iterdir()) == [source]
