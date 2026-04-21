import csv
import json
from collections import defaultdict
from datetime import datetime

CSV_FILE = "checkins.csv"
OUTPUT_FILE = "insights_output.json"


def load_checkins(filename):
    data = []

    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append({
                "date": row["date"],
                "wellbeing_score": float(row["wellbeing_score"]),
                "screen_time_hours": float(row["screen_time_hours"]),
                "notifications": int(row["notifications"]),
                "focus_window": row["focus_window"],
                "focus_score": int(row["focus_score"])
            })

    return data


def calculate_overall_wellbeing(data):
    total = sum(item["wellbeing_score"] for item in data)
    return round(total / len(data), 1)


def calculate_average_screen_time(data):
    total = sum(item["screen_time_hours"] for item in data)
    return round(total / len(data), 1)


def calculate_peak_notifications_day(data):
    highest = max(data, key=lambda x: x["notifications"])
    day_name = datetime.strptime(highest["date"], "%Y-%m-%d").strftime("%a")
    return day_name


def calculate_best_focus_time(data):
    focus_groups = defaultdict(list)

    for item in data:
        focus_groups[item["focus_window"]].append(item["focus_score"])

    best_window = None
    best_average = -1

    for window, scores in focus_groups.items():
        avg_score = sum(scores) / len(scores)
        if avg_score > best_average:
            best_average = avg_score
            best_window = window

    return best_window


def prepare_wellbeing_chart_data(data):
    chart_data = []

    for item in data:
        day_name = datetime.strptime(item["date"], "%Y-%m-%d").strftime("%a")
        chart_data.append({
            "day": day_name,
            "wellbeing_score": item["wellbeing_score"]
        })

    return chart_data


def prepare_screen_time_chart_data(data):
    chart_data = []

    for item in data:
        day_name = datetime.strptime(item["date"], "%Y-%m-%d").strftime("%a")
        chart_data.append({
            "day": day_name,
            "screen_time_hours": item["screen_time_hours"]
        })

    return chart_data


def generate_insights(data):
    insights = {
        "overall_wellbeing": f"{calculate_overall_wellbeing(data)}/10",
        "average_screen_time": f"{calculate_average_screen_time(data)} hrs/day",
        "best_focus_time": calculate_best_focus_time(data),
        "peak_notifications": calculate_peak_notifications_day(data),
        "wellbeing_chart": prepare_wellbeing_chart_data(data),
        "screen_time_chart": prepare_screen_time_chart_data(data)
    }

    return insights


def save_output_to_json(insights, filename):
    with open(filename, mode="w", encoding="utf-8") as file:
        json.dump(insights, file, indent=4)


def main():
    checkin_data = load_checkins(CSV_FILE)
    insights = generate_insights(checkin_data)

    print("ResetU Insights Backend Output")
    print("------------------------------")
    print("Overall Well-being:", insights["overall_wellbeing"])
    print("Average Screen Time:", insights["average_screen_time"])
    print("Best focus time:", insights["best_focus_time"])
    print("Peak notifications:", insights["peak_notifications"])

    save_output_to_json(insights, OUTPUT_FILE)
    print(f"\nInsights also saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
