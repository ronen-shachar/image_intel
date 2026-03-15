import datetime

def create_report(images_data, map_html, timeline_html, analysis):
    images_cards = ""
    for img in images_data:
        # 1. תאריך: בנתונים שלך המפתח הוא 'datetime'
        img_date = img.get('datetime') or "אין תאריך"

        # 2. מיקום: בנתונים שלך המפתחות הם 'latitude' ו-'longitude'
        lat = img.get('latitude', 'N/A')
        lon = img.get('longitude', 'N/A')

        images_cards += f"""
            <div style="border: 1px solid #ddd; padding: 10px; margin: 10px; border-radius: 8px; width: 250px;">
                <h4>תמונה: {img.get('filename', 'N/A')}</h4>
                <p><strong>תאריך:</strong> {img_date}</p>
                <p><strong>מיקום:</strong> {lat}, {lon}</p>
            </div>
            """
    insights_html = ""
    if "insights" in analysis and analysis["insights"]:
        raw_insights = analysis["insights"]
        if isinstance(raw_insights, list) and len(raw_insights) == 1 and raw_insights[0].startswith('['):
            import ast
            try:
                actual_list = ast.literal_eval(raw_insights[0])
                for item in actual_list:
                    insights_html += f"<li>{item}</li>"
            except:
                insights_html += f"<li>{raw_insights[0]}</li>"
        else:
            for item in raw_insights:
                insights_html += f"<li>{item}</li>"
    else:
        insights_html = "<li>אין תובנות זמינות</li>"
    report_html = f"""
    <!DOCTYPE html>
    <html dir="rtl" lang="he">
    <head>
        <meta charset="UTF-8">
        <title>דו"ח ניתוח נתונים</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f4f4f9; }}
            .section {{ background: white; padding: 20px; margin-bottom: 20px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
            h1 {{ color: #2c3e50; text-align: center; }}
            h2 {{ color: #34495e; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
            ul {{ padding-right: 20px; }}
        </style>
    </head>
    <body>
        <h1>דו"ח ניתוח נתוני תמונות</h1>

        <div class="section">
            <h2>תובנות מרכזיות (Analysis)</h2>
            <ul>
                <li><strong>סה"כ תמונות במערכת:</strong> {analysis.get('total_images', 0)}</li>
                <li><strong>תמונות עם מיקום GPS:</strong> {analysis.get('images_with_gps', 0)}</li>
                {insights_html}
            </ul>
            <p><strong>טווח תאריכים:</strong> {analysis.get('date_range', {}).get('start', 'חסר')} עד {analysis.get('date_range', {}).get('end', 'חסר')}</p>
        </div>

        <div class="section">
            <h2>מפת מיקומים</h2>
            <div style="width: 100%; height: 500px; border: 1px solid #ccc;">{map_html}</div>
        </div>

        <div class="section">
            <h2>ציר זמן</h2>
            <div>{timeline_html}</div>
        </div>

        <div class="section">
            <h2>פירוט תמונות</h2>
            <div style="display: flex; flex-wrap: wrap; justify-content: center;">
                {images_cards}
            </div>
        </div>

        <footer style="text-align: center; margin-top: 50px; color: #7f8c8d;">
            הופק באופן אוטומטי בתאריך: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}
        </footer>
    </body>
    </html>
    """
    return report_html
