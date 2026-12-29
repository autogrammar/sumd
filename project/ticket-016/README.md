# Ticket 016: Derive SUMD documentation metadata from actual inputs (PLF-26116)

- **ID**: ticket-016
- **Owner**: agent:codex (implementation)
- **Status**: IN_PROGRESS
- **Workflow state**: VALIDATION
- **Created**: 2026-12-29

## Goal and scope

PLF-26116, SESSION_EXECUTION_AUTHORIZATION for local documentation work.
All projects were labelled DOQL + testql + taskfile even if no corresponding
input was read. Keep SUMD as the document format. Show the other source
formats only when the existing RenderContext provides parsed facts and their
source labels. No changes to scanners, analysis tools or publication.

## Acceptance criteria

- [x] AC-01: Missing, empty and filename-only evidence cannot assert a dependency.
- [x] AC-02: Parsed source formats appear once, in legacy order, and keep source labels.
- [x] AC-03: Rendering a supplied context is deterministic and leaves the project unchanged.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
