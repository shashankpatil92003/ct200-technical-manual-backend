from app.parser.tree_builder import get_section_number


def test_duplicate_heading_numbers():

    heading1 = "4.2 Error Codes"
    heading2 = "4.2 Error Codes"

    assert get_section_number(heading1) == "4.2"
    assert get_section_number(heading2) == "4.2"


def test_four_level_heading():

    heading = "2.1.1.1 Battery Life Under Typical Use"

    assert get_section_number(heading) == "2.1.1.1"


def test_non_numbered_heading():

    heading = "Introduction"

    assert get_section_number(heading) is None