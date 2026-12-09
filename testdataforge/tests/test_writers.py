import json
from testdataforge.writers import write_records

def test_json_writer(tmp_path):
    path = tmp_path / "data.json"
    write_records([{"id": 1}], "json", str(path))
    assert json.loads(path.read_text()) == [{"id": 1}]

def test_csv_writer(tmp_path):
    path = tmp_path / "data.csv"
    write_records([{"id": 1, "name": "A"}], "csv", str(path))
    assert path.read_text().splitlines() == ["id,name", "1,A"]
