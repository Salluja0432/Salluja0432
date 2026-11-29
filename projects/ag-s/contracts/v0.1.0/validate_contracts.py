#!/usr/bin/env python3
"""Validate AG-S adopted shared-record contract v0.1.0 JSON Schemas, examples, and semantic rules.

Run from the repository root or any working directory:
    python contracts/v0.1.0/validate_contracts.py

Install the pinned dependency first:
    python -m pip install -r contracts/v0.1.0/requirements.txt
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent
SCHEMA_DIR = ROOT / "schemas"
EXAMPLE_DIR = ROOT / "examples"

SAMPLE_SCHEMAS = {
    "project-profile.example.json": "project-profile.schema.json",
    "task.example.json": "task.schema.json",
    "task-completed.example.json": "task.schema.json",
    "agent-profile.example.json": "agent-profile.schema.json",
    "mcp-server.example.json": "mcp-server.schema.json",
    "artifact-manifest.example.json": "artifact-manifest.schema.json",
    "evidence.example.json": "evidence.schema.json",
}

SOURCE_METHODS = {
    "USER_REPORT": {"USER_DIRECT_OBSERVATION"},
    "POWERSHELL_OUTPUT": {"LOCAL_COMMAND_OUTPUT"},
    "GITHUB_READBACK": {"CONNECTOR_READBACK", "GIT_COMMIT_OR_DIFF"},
    "AGENT_RESPONSE": {"AGENT_SELF_REPORT"},
    "AUTOMATED_TEST": {"AUTOMATED_TEST"},
    "SCREENSHOT": {"USER_DIRECT_OBSERVATION"},
}


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not load valid JSON from {path}: {exc}") from exc


def load_schemas() -> dict[str, dict[str, Any]]:
    schemas = {
        path.name: load_json(path)
        for path in sorted(SCHEMA_DIR.glob("*.schema.json"))
    }
    expected = {
        "common.schema.json",
        "project-profile.schema.json",
        "task.schema.json",
        "agent-profile.schema.json",
        "mcp-server.schema.json",
        "artifact-manifest.schema.json",
        "evidence.schema.json",
    }
    missing = expected - set(schemas)
    if missing:
        raise ValueError(f"Missing schema files: {sorted(missing)}")
    return schemas


def build_registry(schemas: dict[str, dict[str, Any]]) -> Registry:
    resources = []
    for name, schema in schemas.items():
        schema_id = schema.get("$id")
        if not isinstance(schema_id, str) or not schema_id:
            raise ValueError(f"Schema {name} has no absolute $id")
        resources.append((schema_id, Resource.from_contents(schema)))
    return Registry().with_resources(resources)


def schema_errors(validator: Draft202012Validator, instance: Any) -> list[str]:
    errors = sorted(
        validator.iter_errors(instance),
        key=lambda err: (list(map(str, err.absolute_path)), err.message),
    )
    return [
        f"/{'/'.join(map(str, err.absolute_path))}: {err.message}"
        if err.absolute_path else err.message
        for err in errors
    ]


def semantic_errors(record: dict[str, Any], schema_name: str) -> list[str]:
    errors: list[str] = []

    if schema_name == "project-profile.schema.json":
        if record.get("id") != record.get("project_id"):
            errors.append("id must equal project_id")

    elif schema_name == "artifact-manifest.schema.json":
        if record.get("id") != record.get("manifest_id"):
            errors.append("id must equal manifest_id")
        for index, artifact in enumerate(record.get("artifacts", [])):
            location = artifact.get("location", "")
            # Remote URIs require a separate approved retrieval/hash process.
            if "://" in location:
                continue
            path = (ROOT / location).resolve()
            try:
                path.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"artifacts[{index}].location escapes the contract package")
                continue
            if not path.is_file():
                errors.append(f"artifacts[{index}].location does not resolve to a file: {location}")
                continue
            content = path.read_bytes()
            if len(content) != artifact.get("byte_size"):
                errors.append(f"artifacts[{index}].byte_size does not match file length")
            digest = hashlib.sha256(content).hexdigest()
            if digest.lower() != str(artifact.get("sha256", "")).lower():
                errors.append(f"artifacts[{index}].sha256 does not match file content")

    elif schema_name == "evidence.schema.json":
        if record.get("id") != record.get("evidence_id"):
            errors.append("id must equal evidence_id")
        source_type = record.get("source_type")
        method = record.get("verification_method")
        allowed = SOURCE_METHODS.get(source_type)
        if allowed is not None and method not in allowed:
            errors.append(
                f"verification_method {method!r} is inconsistent with source_type {source_type!r}"
            )

    elif schema_name == "task.schema.json":
        criteria = record.get("acceptance_criteria", [])
        criterion_ids = [item.get("criterion_id") for item in criteria]
        if len(criterion_ids) != len(set(criterion_ids)):
            errors.append("acceptance criterion IDs must be unique within a task")
        aggregate_refs = set(record.get("evidence_refs", []))
        for item in criteria:
            criterion_refs = set(item.get("evidence_refs", []))
            if not criterion_refs.issubset(aggregate_refs):
                errors.append(
                    f"evidence_refs for criterion {item.get('criterion_id')} are missing from task-level evidence_refs"
                )
            if item.get("status") == "MET" and not criterion_refs:
                errors.append(
                    f"criterion {item.get('criterion_id')} is MET but has no evidence_refs"
                )
            if record.get("status") == "COMPLETED" and item.get("status") != "MET":
                errors.append(
                    f"criterion {item.get('criterion_id')} is not MET on a COMPLETED task"
                )
        if record.get("status") == "COMPLETED" and not aggregate_refs:
            errors.append("a COMPLETED task must include at least one evidence_refs entry")

    elif schema_name == "mcp-server.schema.json":
        names = [tool.get("name") for tool in record.get("tools", [])]
        if len(names) != len(set(names)):
            errors.append("MCP tool names must be unique within one server")

    return errors


def main() -> int:
    schemas = load_schemas()
    for name, schema in schemas.items():
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            raise ValueError(f"{name} does not declare Draft 2020-12")
        Draft202012Validator.check_schema(schema)

    registry = build_registry(schemas)
    checker = FormatChecker()
    validators = {
        name: Draft202012Validator(schema, registry=registry, format_checker=checker)
        for name, schema in schemas.items()
        if name != "common.schema.json"
    }

    examples: dict[str, dict[str, Any]] = {}
    sample_results: dict[str, dict[str, Any]] = {}
    for sample_name, schema_name in SAMPLE_SCHEMAS.items():
        record = load_json(EXAMPLE_DIR / sample_name)
        examples[sample_name] = record
        structural = schema_errors(validators[schema_name], record)
        semantic = semantic_errors(record, schema_name)
        sample_results[sample_name] = {
            "schema": "PASS" if not structural else "FAIL",
            "schema_errors": structural,
            "semantics": "PASS" if not semantic else "FAIL",
            "semantic_errors": semantic,
        }

    negative_schema_tests = []

    bad = copy.deepcopy(examples["task.example.json"])
    bad["status"] = "INVALID_STATUS"
    negative_schema_tests.append((
        "unsupported task status",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["unlisted_field"] = True
    negative_schema_tests.append((
        "undeclared root property",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["project-profile.example.json"])
    del bad["name"]
    negative_schema_tests.append((
        "missing required property",
        bool(schema_errors(validators["project-profile.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["evidence.example.json"])
    bad["observed_at"] = "not-a-date"
    negative_schema_tests.append((
        "invalid date-time",
        bool(schema_errors(validators["evidence.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["mcp-server.example.json"])
    bad["tools"][0]["classification"] = "UNSAFE_UNKNOWN"
    negative_schema_tests.append((
        "unknown MCP tool classification",
        bool(schema_errors(validators["mcp-server.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["mcp-server.example.json"])
    bad["endpoint_class"] = "REMOTE"
    bad["transport"] = "STDIO"
    negative_schema_tests.append((
        "remote server cannot claim STDIO transport",
        bool(schema_errors(validators["mcp-server.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["mcp-server.example.json"])
    bad["transport"] = "CUSTOM"
    negative_schema_tests.append((
        "custom transport requires a custom transport name",
        bool(schema_errors(validators["mcp-server.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["status"] = "COMPLETED"
    bad["evidence_refs"] = ["evidence.example.json"]
    negative_schema_tests.append((
        "completed task cannot retain a pending criterion",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["acceptance_criteria"][0]["status"] = "MET"
    negative_schema_tests.append((
        "MET criterion requires evidence references",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["approval"]["status"] = "PENDING"
    negative_schema_tests.append((
        "approval not required must use NOT_REQUIRED status",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    bad = copy.deepcopy(examples["task-completed.example.json"])
    bad["approval"]["required"] = True
    bad["approval"]["status"] = "PENDING"
    negative_schema_tests.append((
        "completed task with required approval must be approved",
        bool(schema_errors(validators["task.schema.json"], bad)),
    ))

    negative_semantic_tests = []

    bad = copy.deepcopy(examples["project-profile.example.json"])
    bad["id"] = "different-project-id"
    negative_semantic_tests.append((
        "project ID mismatch",
        bool(semantic_errors(bad, "project-profile.schema.json")),
    ))

    bad = copy.deepcopy(examples["artifact-manifest.example.json"])
    bad["artifacts"][0]["sha256"] = "0" * 64
    negative_semantic_tests.append((
        "artifact digest mismatch",
        bool(semantic_errors(bad, "artifact-manifest.schema.json")),
    ))

    bad = copy.deepcopy(examples["evidence.example.json"])
    bad["source_type"] = "AGENT_RESPONSE"
    negative_semantic_tests.append((
        "evidence source/method mismatch",
        bool(semantic_errors(bad, "evidence.schema.json")),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["status"] = "COMPLETED"
    bad["evidence_refs"] = []
    negative_semantic_tests.append((
        "completed task without evidence",
        bool(semantic_errors(bad, "task.schema.json")),
    ))

    bad = copy.deepcopy(examples["mcp-server.example.json"])
    bad["tools"].append(copy.deepcopy(bad["tools"][0]))
    negative_semantic_tests.append((
        "duplicate tool name",
        bool(semantic_errors(bad, "mcp-server.schema.json")),
    ))

    bad = copy.deepcopy(examples["task.example.json"])
    bad["acceptance_criteria"][1]["criterion_id"] = bad["acceptance_criteria"][0]["criterion_id"]
    negative_semantic_tests.append((
        "duplicate acceptance criterion ID",
        bool(semantic_errors(bad, "task.schema.json")),
    ))

    bad = copy.deepcopy(examples["task-completed.example.json"])
    bad["evidence_refs"] = []
    negative_semantic_tests.append((
        "criterion evidence missing from task aggregate",
        bool(semantic_errors(bad, "task.schema.json")),
    ))

    all_examples_pass = all(
        item["schema"] == "PASS" and item["semantics"] == "PASS"
        for item in sample_results.values()
    )
    all_negative_pass = all(
        rejected for _, rejected in negative_schema_tests + negative_semantic_tests
    )

    report = {
        "dialect": "JSON Schema Draft 2020-12",
        "schema_meta_validation": {name: "PASS" for name in schemas},
        "examples": sample_results,
        "all_examples_pass": all_examples_pass,
        "negative_schema_tests": [
            {"name": name, "rejected": rejected}
            for name, rejected in negative_schema_tests
        ],
        "negative_semantic_tests": [
            {"name": name, "rejected": rejected}
            for name, rejected in negative_semantic_tests
        ],
        "all_negative_tests_pass": all_negative_pass,
        "manual_review_limits": [
            "Criterion-level evidence references are linked and rolled up at task level; a human must still inspect whether each referenced item genuinely proves its criterion",
            "The validator does not resolve every evidence_refs entry to an existing evidence record or verify cross-record referential integrity",
            "Human review must ensure an AGENT_SELF_REPORT is not described as independent verification",
            "External artifact URIs are not downloaded or hashed by this offline validator",
        ],
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if all_examples_pass and all_negative_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
