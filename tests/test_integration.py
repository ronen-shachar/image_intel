from src.report import create_report
from src.timeline import create_timeline
from src.map_view import create_map
from src.extractor import extract_all
from src.analyzer import analyze
def test_map_time_report():
    data = extract_all("C:/f")
    timeline_html = create_timeline(data)
    assert isinstance(timeline_html, str)
    results = analyze(data)
    map_html = create_map(data)
    assert isinstance(map_html, str)
    report = create_report(data, map_html, timeline_html, results)
    assert report is not None
    assert "<html" in report.lower()
    assert "דו\"ח ניתוח" in report