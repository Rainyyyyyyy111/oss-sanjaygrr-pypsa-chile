import pytest

from pypsa_chile.config import load_config


@pytest.mark.parametrize("link", ["[centro, sur]", "[centro, sur, 100, 200]"])
def test_load_config_reports_invalid_link_length(tmp_path, link):
    path = tmp_path / "config.yaml"
    path.write_text(
        f"transmission:\n  links:\n    - [centro, sur, 50]\n    - {link}\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError) as exc:
        load_config(path)

    assert "transmission.links[1]" in str(exc.value)
    assert "exactly 3 fields" in str(exc.value)
