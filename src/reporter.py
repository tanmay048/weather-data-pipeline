import sqlite3

def generate_report():
    conn = sqlite3.connect('database/weather.db')
    cursor = conn.cursor()

    cursor.execute('''
        SELECT c.city_name, w.temperature, w.humidity
        FROM weather w
        JOIN cities c ON w.city_id = c.city_id
        WHERE w.id IN (
            SELECT MAX(id)
            FROM weather
            GROUP BY city_id
        )
    ''')

    rows = cursor.fetchall()

    report_text = "\n📊 WEATHER REPORT\n\n"

    for r in rows:
        line = f"{r[0]} | {r[1]}°C | {r[2]}%\n"
        report_text += line

        if r[1] > 30:
            report_text += f"🔥 High Temp Alert: {r[0]}\n"

        if r[2] > 75:
            report_text += f"💧 High Humidity Alert: {r[0]}\n"

    print(report_text)

    # 👉 SAVE REPORT
    with open("reports/report.txt", "w", encoding="utf-8") as f:
     f.write(report_text)

    conn.close()