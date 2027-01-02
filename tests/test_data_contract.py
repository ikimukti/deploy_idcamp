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


class DashboardUiTest(unittest.TestCase):
    def test_ui_bahasa_indonesia(self):
        src = (ROOT / "dashboard/dashboard.py").read_text(encoding="utf-8")
        for teks in ("Dasbor Berbagi Sepeda", "Analisis Data Berbagi Sepeda",
                     "Masukan Pengguna", "Musim Semi", "Musim Panas",
                     "Musim Gugur", "Musim Dingin"):
            self.assertIn(teks, src)
        for teks in ("Bike Sharing Dashboard", "Bike Sharing Data Analysis",
                     "User Inputs", '"Spring"', '"Summer"', '"Fall"', '"Winter"',
                     "(temperature)"):
            self.assertNotIn(teks, src)

    def test_tidak_memakai_pillow_imagemath(self):
        # Advisory pillow GHSA-rr9w-vmjp-9cg9 ada di ImageMath; pengecualian
        # di AGENTS.md hanya sah selama tidak ada yang memakainya (issue #19).
        src = (ROOT / "dashboard/dashboard.py").read_text(encoding="utf-8")
        for teks in ("ImageMath", "from PIL", "import PIL"):
            self.assertNotIn(teks, src)
        import json
        nb = json.loads((ROOT / "notebook.ipynb").read_text(encoding="utf-8"))
        nb_src = "\n".join("".join(c.get("source", [])) for c in nb["cells"])
        self.assertNotIn("ImageMath", nb_src)
        self.assertNotIn("PIL", nb_src)

    def test_devcontainer_tanpa_install_tanpa_pin(self):
        dc = (ROOT / ".devcontainer/devcontainer.json").read_text(encoding="utf-8")
        self.assertIn("pip3 install --user -r requirements.lock.txt", dc)
        self.assertNotIn("pip3 install --user streamlit", dc)


if __name__ == "__main__":
    unittest.main()
