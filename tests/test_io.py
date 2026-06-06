from ai_engineering_starter_kit.io import save_rows_to_csv


def test_save_rows_to_csv(tmp_path):
    output_path = tmp_path / "results.csv"
    rows = [
        {
            "topic": "Python",
            "summary": "Learn the basics.",
            "action_items": "Install Python; Create venv; Run pytest",
        }
    ]

    save_rows_to_csv(rows, str(output_path))

    content = output_path.read_text(encoding="utf-8")
    assert "topic,summary,action_items" in content
    assert "Python" in content

