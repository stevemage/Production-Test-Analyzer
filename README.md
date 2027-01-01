# Production Test Analyzer

A Python command-line application for analyzing production test results,
calculating station pass rates and identifying problematic test stations.

## Features

- CSV file processing
- Input data validation
- Pass/fail statistics for individual test stations
- Configurable pass rate threshold
- Automatic identification of problematic stations
- Text-based report generation
- Report export to UTF-8 encoded text files
- Command-line interface (CLI)
- Exception handling
- 19 automated unit tests

## Technologies

- Python 3.10+
- argparse
- csv
- unittest
- Git

The application uses only the Python standard library.
No external dependencies are required.

## Project Structure

| File | Description |
|---|---|
| analyzer.py | Application logic and CLI |
| test_analyzer.py | Automated unit tests |
| test_results.csv | Sample production test data |
| .gitignore | Git exclusion rules |
| README.md | Project documentation |

## Input Data

The application processes UTF-8 encoded CSV files.

```csv
station,result
ST01,PASS
ST02,FAIL
ST01,PASS
ST03,PASS
ST02,PASS
ST01,FAIL
ST03,PASS
ST02,FAIL
```

Each record represents one production test.

| Field | Description |
|---|---|
| station | Non-empty station identifier |
| result | Test result (PASS or FAIL) |

## Usage

Run the application with the default threshold of 85%.

```powershell
python analyzer.py test_results.csv
```

Specify a custom threshold.

```powershell
python analyzer.py test_results.csv --threshold 50
```

Specify an output report file.

```powershell
python analyzer.py test_results.csv --output report.txt
```

Specify a custom threshold and an output report file.

```powershell
python analyzer.py test_results.csv --threshold 50 --output report.txt
```
When the `--output` argument is specified, the report is saved
to a UTF-8 encoded text file instead of being displayed in the console.

**Warning:** If the output file already exists, its contents
will be overwritten.


Display command-line help.

```powershell
python analyzer.py --help
```

## Command-Line Arguments

| Argument | Required | Default | Description |
|---|---|---|---|
| file_path | Yes | - | Path to the input CSV file |
| --threshold | No | 85.0 | Minimum acceptable pass rate |
| --output | No | - | Path to the output text file |
| --help | No | - | Display help information |

The threshold must be between 0 and 100 inclusive.

## Example Output

```text
PRODUCTION TEST REPORT
Threshold: 85.0%

PROBLEMATIC STATIONS
ST01: 66.67%
ST02: 33.33%

TOTAL: 2
```

## Analysis Logic

The pass rate is calculated separately for each test station.

Pass rate = (Passed tests / Total tests) * 100

Pass rates are rounded to two decimal places before comparison.

A station is classified as problematic when its pass rate is
strictly below the specified threshold.

### Sample Statistics

| Station | Total | Passed | Failed | Pass Rate |
|---|---:|---:|---:|---:|
| ST01 | 3 | 2 | 1 | 66.67% |
| ST02 | 3 | 1 | 2 | 33.33% |
| ST03 | 2 | 2 | 0 | 100.00% |

## Data Validation and Error Handling

The application handles the following conditions.

- Missing input file
- Missing required record fields
- Empty station identifier
- Invalid test result
- Invalid threshold value
- Invalid command-line arguments
- Report export errors

Example error messages:

```text
ERROR: File 'missing.csv' not found.
ERROR: Missing required field.
ERROR: Invalid station.
ERROR: Invalid result.
ERROR: Threshold must be between 0 and 100.
ERROR: Cannot save report to '/protected/report.txt'.
```

## Automated Testing

The project contains 19 automated unit tests implemented
using the Python unittest framework.

Test coverage includes:

- Station statistics
- Pass rate calculation
- Empty input data
- Threshold boundary values
- Problematic station filtering
- Report generation
- Report file creation and overwriting
- Input data validation
- Expected exceptions

Run all tests:

```powershell
python -m unittest -v
```

Expected result:

```text
Ran 19 tests

OK
```

## Project Purpose

This project demonstrates practical Python development and
software testing skills in the context of industrial production
test data analysis.

It focuses on modular application design, data processing,
input validation, exception handling and automated testing.

## Author

Vit Hovorka

GitHub: https://github.com/stevemage
