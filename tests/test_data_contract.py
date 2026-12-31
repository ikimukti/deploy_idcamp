import csv
import datetime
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
            line.strip().lower().split(">")[0].split("<")[0].split("=")[0].strip()
            for line in (ROOT / "requirements.txt").read_text().splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        for pkg in ("pandas", "matplotlib", "seaborn", "streamlit"):
            self.assertIn(pkg, reqs)
        # plotly hanya kebutuhan notebook (issue #17), bukan dashboard
        self.assertNotIn("plotly", reqs)
        nb_reqs = [
            line.strip().lower().split(">")[0].split("<")[0].split("=")[0].strip()
            for line in (ROOT / "requirements-notebook.txt").read_text().splitlines()
            if line.strip() and not line.strip().startswith(("#", "-r"))
        ]
        self.assertIn("plotly", nb_reqs)

class DataValueInvariantTest(unittest.TestCase):
    def rows(self, rel):
        with open(ROOT / rel, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def test_hourly_values(self):
        rows = self.rows("data/hour.csv")
        self.assertEqual(len({r["instant"] for r in rows}), len(rows))
        for r in rows:
            self.assertIn(r["season"], {"1", "2", "3", "4"})
            self.assertTrue(0 <= float(r["temp"]) <= 1)
            self.assertEqual(int(r["cnt"]), int(r["casual"]) + int(r["registered"]))
            d = datetime.date.fromisoformat(r["dteday"])
            self.assertTrue(datetime.date(2011, 1, 1) <= d <= datetime.date(2012, 12, 31))

    def test_main_data_values(self):
        rows = self.rows("dashboard/main_data.csv")
        for r in rows:
            self.assertIn(r["season_hourly"], {"1", "2", "3", "4"})
            self.assertTrue(0 <= float(r["temp_hourly"]) <= 1)
            self.assertEqual(
                int(r["cnt_hourly"]),
                int(r["casual_hourly"]) + int(r["registered_hourly"]),
            )
            self.assertNotEqual(r["cnt_hourly"], "")


if __name__ == "__main__":
    unittest.main()
