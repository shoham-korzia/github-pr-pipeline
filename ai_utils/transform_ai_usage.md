# AI Usage Declaration - Transform Stage

## Context

Business rules were applied to the raw data to structure it into a clean format suitable for csv report.

## What AI was used for:

- Debugging a TypeError caused by iterating over an API response incorrectly.
- Clarifying the correct structure of reviews and status checks returned by the API.
- Help understand how approved reviews and successful checks were stored.

## My Process:

Wrote functions to:
- Filter all pull requests for merged requests, ["merged_at"] is not None.
- Format date to exclude time and be written in a readable format.
- Determine if each pull request passed code reviews.
- Determine if each pull request passed all required checks.
- Format all the extracted data into the format needed for the report: 'PR Number', 'PR Title', 'Author', 'Merge date', 'CR_Passed', 'CHECKS_PASSED'.

### How data was validated:

All logic was tested separately to confirm each API response was returning the correct data, and that my functions were running as expected and producing the correct outputs. This verified all code reviews and status checks were accurate.
