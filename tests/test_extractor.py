from src.extractor import extract_all
def test_extractor():
    data = extract_all("C:/f")
    assert len(data) > 0, "ה-Extractor לא מצא תמונות בתיקייה"