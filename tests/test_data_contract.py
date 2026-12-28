import csv
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def header_and_rows(rel):
    with open(ROOT / rel, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = sum(1 for _ in reader)
    return header, rows


class DataContractTest(unittest.TestCase):
    def test_source_csv_shape(self):
        header, rows = header_and_rows("data/day.csv")
        self.assertEqual(rows, 731)
        for col in ("season", "temp", "cnt"):
            self.assertIn(col, header)
        header, rows = header_and_rows("data/hour.csv")
        self.assertEqual(rows, 17379)
        self.assertIn("hr", header)

    def test_dashboard_csv_columns_used_by_dashboard(self):
        header, rows = header_and_rows("dashboard/main_data.csv")
        self.assertEqual(rows, 17379)
        for col in ("season_hourly", "cnt_hourly", "temp_hourly"):
            self.assertIn(col, header)

    def test_requirements_cover_dashboard_imports(self):
        reqs = [
            line.strip().lower()
            for line in (ROOT / "requirements.txt").read_text().splitlines()
            if line.strip()
        ]
        for pkg in ("pandas", "matplotlib", "seaborn", "streamlit"):
            self.assertIn(pkg, reqs)
        self.assertNotIn("plotly.express", reqs)
        self.assertNotIn("plotly.graph_objects", reqs)


if __name__ == "__main__":
    unittest.main()
