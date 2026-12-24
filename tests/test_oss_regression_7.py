import json

from pypsa_chile.report import build_report
from pypsa_chile.run import run


def test_report_warns_when_sources_are_empty(tmp_path, cfg, generation, capacity):
    processed = tmp_path / "data" / "processed"
    processed.mkdir(parents=True)
    generation.to_csv(processed / "generation_2025.csv.gz", index=False)
    capacity.to_csv(processed / "capacity_by_region.csv", index=False)
    results = tmp_path / "results"
    summary = run(cfg, processed.parent, results)
    assert summary["sources"] == {}

    html = build_report(results).read_text(encoding="utf-8")
    sources = html.split("<h3>Data sources</h3>")[1].split("</div>")[0]
    assert "Incomplete provenance" in sources
    assert "<table" not in sources

    summary["sources"] = {
        "generation.csv": {
            "url": "https://example.org/generation.csv",
            "sha256": "a" * 64,
            "downloaded_utc": "2025-10-07T00:00:00Z",
        }
    }
    (results / "summary.json").write_text(json.dumps(summary, default=str), encoding="utf-8")
    html = build_report(results).read_text(encoding="utf-8")
    assert "generation.csv</a>" in html
    assert "Incomplete provenance" not in html
