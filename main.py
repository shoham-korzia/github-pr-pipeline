from extract import fetch_pull_requests, fetch_reviews, fetch_statuses
from transform import transform_data, filter_merged_requests
import pandas as pd
import os
import json

def main():

    print("-- STARTING PIPELINE--\n")
    print("-- EXTRACTING DATA --\n")

    # FETCH ALL PULL REQUESTS
    pull_requests = fetch_pull_requests()

    os.makedirs("output/extract", exist_ok = True)
    with open("output/extract/pull_requests.json", "w", encoding = "utf-8") as f:
        json.dump(pull_requests, f, indent = 2)
    
    print("-- RAW DATA SAVED --\n")

    print("-- TRANSFORMING DATA --\n")
    print("-- FILTERING MERGED REQUESTS --\n")
    print("-- PROCESSING REVIEWS AND STATUSES\n")

    # FILTER FOR MERGED REQUESTS 
    merged_requests = filter_merged_requests(pull_requests)

    report = []

    # LOOP THROUGH MERGED REQUESTS 
    for pr in merged_requests:

        pr_number = pr["number"]
    
        reviews = fetch_reviews(pr_number)
        statuses = fetch_statuses(pr["statuses_url"])

        cleaned_data = transform_data(pr, reviews, statuses)
        report.append(cleaned_data)

    print("TOTAL MERGED PULL REQUESTS: ", len(report))
    print("\n-- SAVING TRANSFORMED DATA --\n")

    os.makedirs("output/transform", exist_ok = True)
    with open("output/transform/cleaned_data.json", "w", encoding = "utf-8") as f:
        json.dump(report, f, indent = 2)

    os.makedirs("output/load", exist_ok = True)

    print("-- LOADING DATA --")
    df = pd.DataFrame(report)
    df.to_csv("output/load/pull_request_report.csv", index = False, sep =";")

    print("-- DATA LOADED TO output/load SUCCESSFULLY --\n")
    print("-- ETL PIPELINE COMPLETE --")


if __name__ == "__main__":
    main()     