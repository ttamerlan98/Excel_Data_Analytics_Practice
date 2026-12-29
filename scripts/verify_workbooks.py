import csv
import pathlib
import xml.etree.ElementTree as ET
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
NS = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def check_csvs():
    expected = {
        "products.csv": 12,
        "orders_raw.csv": 122,
        "monthly_budget.csv": 16,
    }
    for name, expected_rows in expected.items():
        path = ROOT / "data" / name
        with path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        assert len(rows) == expected_rows, f"{name}: expected {expected_rows}, got {len(rows)}"
        print(f"OK csv: data/{name} ({len(rows)} rows)")

    # Verify raw duplicate count and blank regions
    with (ROOT / "data" / "orders_raw.csv").open("r", encoding="utf-8", newline="") as f:
        raw_rows = list(csv.DictReader(f))
    tuples = [tuple(r.values()) for r in raw_rows]
    dups = len(tuples) - len(set(tuples))
    blank_regions = sum(1 for r in raw_rows if not r["region"].strip())
    print(f"   orders_raw checks: {dups} exact duplicate(s), {blank_regions} blank/whitespace region(s)")


def check_workbook(xlsx_path):
    assert xlsx_path.exists(), f"missing {xlsx_path}"
    with zipfile.ZipFile(xlsx_path, "r") as z:
        names = z.namelist()
        bad = z.testzip()
        assert bad is None, f"corrupt zip member {bad} in {xlsx_path}"

        # Parse every XML part inside the workbook
        for part in names:
            if part.endswith(".xml") or part.endswith(".rels"):
                ET.fromstring(z.read(part))

        wb_root = ET.fromstring(z.read("xl/workbook.xml"))
        sheet_names = [el.attrib["name"] for el in wb_root.findall(".//main:sheets/main:sheet", NS)]

        formula_count = 0
        cached_count = 0
        for part in names:
            if part.startswith("xl/worksheets/sheet") and part.endswith(".xml"):
                s_root = ET.fromstring(z.read(part))
                for f_el in s_root.findall(".//main:f", NS):
                    formula_count += 1
                    assert not (f_el.text or "").startswith("="), f"Leading '=' in formula in {part}: {f_el.text}"
                for c_el in s_root.findall(".//main:c", NS):
                    if c_el.find("main:f", NS) is not None and c_el.find("main:v", NS) is not None:
                        cached_count += 1

    assert formula_count == cached_count, f"{xlsx_path.name}: {formula_count} formulas vs {cached_count} cached values"
    print(f"OK xlsx: {xlsx_path.relative_to(ROOT).as_posix()} | sheets={sheet_names} | formulas={formula_count}")


def main():
    check_csvs()
    for xlsx in sorted(ROOT.rglob("*.xlsx")):
        check_workbook(xlsx)
    print("\nAll CSVs and Excel workbooks passed integrity checks.")


if __name__ == "__main__":
    main()
