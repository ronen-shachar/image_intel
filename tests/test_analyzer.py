from src.extractor import extract_all
from src.analyzer import analyze
def test_analyze():
    data = extract_all("C:/f")
    results = analyze(data)
    assert results['total_images'] == len(data)
    assert 'insights' in results





