# AI Usage Declaration - Extract Stage

## Context

Prior to completing this project, I had no experience in GitHub REST API or python based data extraction workflows. AI was used as a learning aid to help me better understand these concepts before implementing the extraction logic myself.

## What AI was used for:

- How Github REST API's are structured and how endpoints are organised:
(api.github.com/repos/{owner}/{repo}/pulls") for pull requests.
- Interpret the nested json response returned by the API.
- Identify which endpoints to use for review data and status checks.

## My Process:

- Tested all API requests using the requests library.
- Inspected the responses to confirm if the correct fields were being returned.
- Determine which fields to extract based on the requirements given.

## Data fields

Raw API responses were inspected to identify how each required field was being stored:

- PR Number: ["number"]
- PR Title: ["title"]
- Author: ["user"],["login"]
- Merge date: ["merged_at"]

### Review Data

fetched for each pull request
- As CR_Passed.
- /repos/{owner}/{repo}/pulls/{pr_number}/reviews.
- A pull request is considered to have passed code review if at least one review has state == "APPROVED".

### Status Check Data

Fetched for each pull request
- As CHECKS_PASSED
- Using the statuses_url value from the pull request
- A pull request is considered to have passed all checks if every status object has state == "success"
