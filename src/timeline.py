def create_timeline(images_data: list[dict]) -> str:
    """
    יוצר ציר זמן ויזואלי של התמונות מסודר לפי תאריך.
    """
    # סינון תמונות שאין להן תאריך (לפי המפתח datetime מהחוזה)
    valid_images = [img for img in images_data if img.get('datetime')]

    # מיון התמונות מהישנה ביותר לחדשה ביותר
    sorted_images = sorted(valid_images, key=lambda x: x['datetime'])

    # אם אין תמונות עם תאריך, נחזיר הודעה מתאימה ב-HTML
    if not sorted_images:
        return "<p style='text-align:center; color: gray;'>לא נמצאו נתוני זמן להצגת ציר זמן.</p>"

    # התחלת בניית ה-HTML כולל עיצוב (CSS) מובנה
    html = """
    <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; padding: 20px; direction: rtl; max-width: 800px; margin: auto;">
        <h2 style="text-align: center; color: #333;">ציר זמן אירועים</h2>
        <div style="border-right: 4px solid #007bff; position: relative; margin: 20px 0; padding: 10px 20px;">
    """

    for img in sorted_images:
        filename = img.get('filename', 'Unknown')
        date_val = img.get('datetime', 'אין תאריך')
        device = f"{img.get('camera_make', '')} {img.get('camera_model', '')}".strip() or "מכשיר לא ידוע"

        html += f"""
            <div style="margin-bottom: 30px; position: relative;">
                <div style="position: absolute; right: -31px; top: 5px; width: 18px; height: 18px; background: #007bff; border: 3px solid white; border-radius: 50%; box-shadow: 0 0 5px rgba(0,0,0,0.2);"></div>

                <div style="background: white; border: 1px solid #e1e4e8; border-radius: 10px; padding: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                    <div style="font-weight: bold; color: #007bff; margin-bottom: 5px; font-size: 1.1em;">{date_val}</div>
                    <div style="color: #555;">
                        <strong>קובץ:</strong> {filename}<br>
                        <strong>מכשיר:</strong> {device}
                    </div>
                </div>
            </div>
        """

    html += """
        </div>
    </div>
    """
    return html