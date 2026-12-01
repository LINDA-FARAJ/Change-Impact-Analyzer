
import json

from src.report_generator import generate_report, save_report


def test_generate_report():
    changes = {
        "added": ["new_function"],
        "removed": ["old_function"],
        "modified": ["calculate"],
        "unchanged": ["main"]
    }

    impact = {
        "direct": ["service"],
        "indirect": ["report"]
    }

    report = generate_report(changes, impact)

    assert report["changes"] == changes
    assert report["impact"] == impact


def test_generate_report_summary():
    changes = {
        "added": ["a"],
        "removed": ["b"],
        "modified": ["c", "d"],
        "unchanged": ["e", "f", "g"]
    }

    impact = {
        "direct": ["service", "controller"],
        "indirect": ["report"]
    }

    report = generate_report(changes, impact)

    assert report["summary"] == {
        "added": 1,
        "removed": 1,
        "modified": 2,
        "unchanged": 3,
        "direct_impact": 2,
        "indirect_impact": 1
    }


def test_generate_empty_report():
    changes = {
        "added": [],
        "removed": [],
        "modified": [],
        "unchanged": []
    }

    impact = {
        "direct": [],
        "indirect": []
    }

    report = generate_report(changes, impact)

    assert report["summary"]["added"] == 0
    assert report["summary"]["modified"] == 0
    assert report["summary"]["direct_impact"] == 0


def test_save_report_as_json(tmp_path):
    report = {
        "summary": {"added": 1},
        "changes": {"added": ["new_function"]},
        "impact": {"direct": []}
    }

    output_file = tmp_path / "report.json"

    save_report(report, output_file)

    assert output_file.exists()

    with open(output_file, "r", encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report == report
