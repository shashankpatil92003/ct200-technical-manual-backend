from app.versioning.diff_engine import DiffEngine

def test_diff_engine():

    diff = DiffEngine().compare_versions(1, 2)

    assert isinstance(diff, list)

    assert len(diff) > 0