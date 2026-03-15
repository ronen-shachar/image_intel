from src.extractor import extract_all
def analyze(images_data: list[dict]) -> dict:
    c =[]
    m = extract_all
    for img in images_data:
        if img in ['samsung']:
            c .append(img)
    return c
print(analyze(m))

