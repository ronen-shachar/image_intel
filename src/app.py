from flask import Flask,  request
from src.extractor import extract_all
from src.map_view import create_map
from src.timeline import create_timeline
from src.analyzer import analyze
from src.report import create_report

app = Flask(__name__)
@app.route('/')
def index():
    return '''
        <h1>Image Intelligence System</h1>
        <form action="/analyze" method="post">
            <input type="text" name="folder_path" placeholder="הכנס נתיב לתיקייה (למשל C:/images)" style="width: 300px;">
            <button type="submit">נתח תמונות</button>
        </form>
    '''

@app.route('/analyze', methods=['POST'])
def run_analysis():
    folder_path = request.form.get('folder_path')
    print(f"1. Folder path: {folder_path}") # בדיקה 1

    images_data = extract_all(folder_path)
    print(f"2. Extracted: {len(images_data)} images") # בדיקה 2

    map_html = create_map(images_data)
    timeline_html = create_timeline(images_data)
    analysis_results = analyze(images_data)
    print(f"3. Analysis done: {analysis_results}")

    final_report_html = create_report(images_data, map_html, timeline_html, analysis_results)
    print(f"4. Report created! Length: {len(final_report_html)}") # בדיקה 4

    return final_report_html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)