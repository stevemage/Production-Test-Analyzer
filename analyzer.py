import csv
import argparse
from pathlib import Path

def get_station_statistics(tests: list[dict]) -> dict[str, dict[str, int]]:
    
    outcome = {}

    for test in tests:
        station = test["station"]
        result = test["result"]

        if station not in outcome:
            outcome[station] = {}
            outcome[station]["total"] = 0
            outcome[station]["passed"] = 0
            outcome[station]["failed"] = 0
        
        if result == "PASS":
            outcome[station]["passed"] += 1
        else:
            outcome[station]["failed"] += 1
        
        outcome[station]["total"] += 1

    return outcome


def calculate_pass_rates(statistics: dict[str, dict[str, int]]) -> dict[str, float | None]:

    result = {}

    for station, stats in statistics.items():
        if stats["total"] == 0:
            result[station] = None
        else:
            result[station] = round((stats["passed"] / stats["total"]) * 100, 2)

    return result


def find_problematic_stations(
    pass_rates: dict[str, float | None],
    threshold: float
) -> dict[str, float]:

    result = {}

    for station, rate in pass_rates.items():

        if rate is None:
            continue

        if rate < threshold:
            result[station] = rate

    return result


def analyze_tests(
    tests: list[dict],
    threshold: float
) -> dict[str, float]:

    stats = get_station_statistics(tests)
    rates = calculate_pass_rates(stats)
    return find_problematic_stations(rates, threshold)


def generate_report(
    problematic_stations: dict[str, float],
    threshold: float
) -> str:
    result = ["PRODUCTION TEST REPORT"]
    result.append(f"Threshold: {threshold}%")
    result.append("\nPROBLEMATIC STATIONS")

    if not problematic_stations:
        result.append("None")

    for station, rate in problematic_stations.items():
        result.append(f"{station}: {rate}%")

    result.append(f"\nTOTAL: {len(problematic_stations)}")

    return "\n".join(result)


def load_tests_from_csv(file_path: str) -> list[dict]:
    with open(file_path, encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))

def validate_tests(tests: list[dict]) -> None:
    
    for test in tests:
        if "station" not in test or "result" not in test:
            raise ValueError("Missing required field.")

        if test["station"] == "" or test["station"] is None:
            raise ValueError("Invalid station.")

        if test["result"] not in ("PASS", "FAIL"):
            raise ValueError("Invalid result.")
    return None


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("file_path", help="Path to the CSV file.")
    parser.add_argument("--threshold", type=float, default=85.0, help="Threshold for problematic stations to be included in terminal output.")
    parser.add_argument("--output", type=str, help="Path to the output TXT file." )

    return parser.parse_args()


def validate_threshold(threshold: float) -> None:
    if threshold < 0 or threshold > 100:
        raise ValueError("Threshold must be between 0 and 100.")


def save_report(report: str, file_path: str) -> None:
        with open(file_path, mode="w", encoding="utf-8") as output:
            output.write(report)


def validate_file_paths(
    input_path: str,
    output_path: str | None
) -> None:

    if output_path is None:
        return

    resolved_input_path = Path(input_path).resolve()
    resolved_output_path = Path(output_path).resolve()

    if resolved_input_path == resolved_output_path:
        raise ValueError("Input and output files must be different.")



def main() -> None:

    args = parse_arguments()
    
    try:
        validate_threshold(args.threshold)
        validate_file_paths(args.file_path, args.output)
        loaded_data = load_tests_from_csv(args.file_path)
        validate_tests(loaded_data)
       
    except FileNotFoundError:
        print(f"ERROR: File '{args.file_path}' not found.")
        return

    except ValueError as error:
        print(f"ERROR: {error}")
        return

    problematic_stations = analyze_tests(loaded_data, args.threshold)
    report = generate_report(problematic_stations, args.threshold)

    if args.output is not None:
        try:
            save_report(report, args.output)

        except OSError:
            print(f"ERROR: Cannot save report to '{args.output}'.")

        else:
            print(f"Report saved to '{args.output}'.")
    else:
        print(report)


if __name__ == "__main__":

    main()