from app.parser.tree_builder import get_section_number

def test_section_number():

    assert get_section_number("2.1 Battery") == "2.1"

    assert get_section_number("4 Alarm") == "4"