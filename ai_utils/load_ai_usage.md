# AI Usage Declaration - Load Stage

## Context

The final transformed data was exported into a CSV file, using Pandas.

## What AI was used for:

- Clarifying the correct use of Pandas.
- Debugging a CSV delimiter issue, Excel in South Africa uses a semicolon as the default delimiter. AI helped identify that 'sep = ";"' was required in df.to_csv() to produce a correctly formatted file.

## My Process:

- Use pandas over the built in CSV library to keep code clean as the transformed data was already structured as a list of dictionaries, making pd.DataFrame() a better fit.
- Call all the necessary function in main.py.
- Implement the pd.DataFrame() and .to_csv() logic in main.py.
- Confirm the final CSV output was accurate.

### Final Validation:

I executed the full pipeline and inspected the returned CSV file to confirm the correct values were being stored with accurate filtering.