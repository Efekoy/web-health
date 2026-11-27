import requests
import time
from datetime import datetime, timezone
import csv
from pathlib import Path
import argparse

results_path = Path(__file__).resolve().parent / "results_with_errors.csv"


def show_website(url):
    print(f"Checkling: {url}")

def classify_status(code):
    if 200 <= code < 300:
        return ""
    elif 400 <= code < 500:
        return "HTTP client error"
    elif 500 <= code < 600:
        return "HTTP server error"
    else:
        return "Unexpected HTTP status"



urls = [
    "https://example.com",
    "https://example.org",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://github.com",
]


def check_website(url):

    timestamp = datetime.now(timezone.utc)
    status_code = None
    error = ""
    duration = None


    try:
        start = time.perf_counter()
        response = requests.get(url, timeout=10)
        duration = time.perf_counter() - start
        status_code = response.status_code
        print(f"{timestamp} | Website {url} Code: {response.status_code} | Time: {duration} seconds")

        error = classify_status(status_code)

        if error == "":
            print("Request successful")
        else:
            print(error)
            


    except requests.exceptions.Timeout:
        error = "Timeout"
        print(f"{timestamp} | Website: {url} | Request timed out")


    except requests.exceptions.ConnectionError:
        error = " Connection error"
        print(f"{timestamp} | Website: {url} | Could not connect")   


    with open(results_path, "a", newline="", encoding="utf-8") as file:
        writer=csv.writer(file)

        if file.tell() == 0:
            writer.writerow(["timestamp", "wesbite", "status_code", "duration_seconds", "error"])

        writer.writerow([timestamp,url,status_code,duration,error])


def main(once=False):
    while True:
        for url in urls:
            check_website(url)

        if once:
            return

        print("Waiting 5 minutes before checking")
        time.sleep(300)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true")
    args=parser.parse_args()

    try:
        main(once=args.once)

    except KeyboardInterrupt:
        print("\n Monitor Stopped")