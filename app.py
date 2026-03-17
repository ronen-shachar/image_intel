from flask import Flask,  request,render_template
from src.extractor import extract_all
from src.map_view import create_map
from src.timeline import create_timeline
from src.analyzer import analyze
from src.report import create_report
import os
import shutil
app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def run_analysis():
    uploaded_files = request.files.getlist('photos')
    if not uploaded_files or uploaded_files[0].filename == '':
        return "לא נבחרו קבצים", 400
    if os.path.exists(UPLOAD_FOLDER):
        shutil.rmtree(UPLOAD_FOLDER)
    os.makedirs(UPLOAD_FOLDER)
    for file in uploaded_files:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)
    images_data = extract_all(UPLOAD_FOLDER)
    map_html = create_map(images_data)
    timeline_html = create_timeline(images_data)
    analysis_results = analyze(images_data)
    print(f"3. Analysis done: {analysis_results}")

    final_report_html = create_report(images_data, map_html, timeline_html, analysis_results)
    print(f"4. Report created! Length: {len(final_report_html)}") # בדיקה 4

    return final_report_html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)