from datetime import datetime

# FUNCTION TO FILTER FOR MERGED REQUESTS
def filter_merged_requests(pull_requests):

    merged_requests = []

    for request in pull_requests:
        if request["merged_at"] is not None:
            merged_requests.append(request)
    
    return merged_requests


# FUNCTION TO FORMAT THE DATE DATA
def format_date(merge_date):

    if not merge_date:
        return None
    
    dt = datetime.fromisoformat(merge_date.replace("Z","+00:00"))
    return dt.strftime("%Y-%m-%d")


# FUNCTION TO DETERMINE IF MERGE REQUEST PASSED CODE REVIEW
def approved_review(reviews):

    for request in reviews:        
        if request["state"] == "APPROVED":
            return True
        
    return False

# FUNCTION TO DETERMINE IF MERGE REQUEST PASSED REQUIRED CHECKS
def checks_passed(statuses):

    for request in statuses:
        if request["state"] != "success":
            return False
        
    return True


# FUNCTION TO TRANSFORM DATA INTO THE FINAL OUTPUT FORMAT
def transform_data(pull_requests, reviews, statuses):

    return{
        "PR Number": pull_requests["number"],
        "PR Title": pull_requests["title"],
        "Author": pull_requests["user"]["login"],
        "Merge date": format_date(pull_requests["merged_at"]),
        "CR_Passed": approved_review(reviews),
        "CHECKS_PASSED": checks_passed(statuses)
    }
