from flask import Flask,  request
# ייבוא המודולים לפי השמות בחוזה
from extractor import extract_all
from map_view import create_map
from timeline import create_timeline
from analyzer import analyze
from report import create_report

app = Flask(__name__)


# GET / -> דף הבית עם אפשרות בחירת תיקייה
@app.route('/')
def index():
    # כאן מחזירים טופס פשוט שמבקש מהמשתמש נתיב לתיקייה
    return '''
        <h1>Image Intelligence System</h1>
        <form action="/analyze" method="post">
            <input type="text" name="folder_path" placeholder="הכנס נתיב לתיקייה (למשל C:/images)" style="width: 300px;">
            <button type="submit">נתח תמונות</button>
        </form>
    '''


# POST /analyze -> מקבל נתיב תיקייה, מריץ את כל המודולים, מחזיר דו"ח
@app.route('/analyze', methods=['POST'])
def run_analysis():
    folder_path = request.form.get('folder_path')

    if not folder_path:
        return "נא לספק נתיב תקין", 400

    # 1. שליפת הנתונים (צוות 1, זוג A)
    images_data = extract_all(folder_path)

    # 2. יצירת המפה (צוות 1, זוג B)
    map_html = create_map(images_data)

    # 3. יצירת ציר הזמן (צוות 2, זוג A)
    timeline_html = create_timeline(images_data)

    # 4. ניתוח נתונים ותובנות (צוות 2, זוג B)
    analysis_results = analyze(images_data)

    # 5. הרכבת הדו"ח הסופי (צוות 3, זוג B)
    final_report_html = create_report(
        images_data,
        map_html,
        timeline_html,
        analysis_results
    )

    # החזרת הדו"ח הסופי כדף HTML לדפדפן
    return final_report_html


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)