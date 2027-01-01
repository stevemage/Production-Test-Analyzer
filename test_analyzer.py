import unittest
import tempfile
from pathlib import Path
from analyzer import get_station_statistics, calculate_pass_rates, find_problematic_stations, generate_report, analyze_tests, validate_threshold, validate_tests, save_report

# ROOT = Path(__file__).resolve().parent

class TestAnalyzer(unittest.TestCase):

    def test_get_station_statistics_for_single_station(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "ST01", "result": "FAIL"},
            {"station": "ST01", "result": "PASS"}
        ]

        expected = {
            "ST01": {
                "total": 3,
                "passed": 2,
                "failed": 1
            }
        }
        self.assertEqual(get_station_statistics(tests), expected)

#-------------------------------------------------------------------------------------------------------------
    def test_calculate_pass_rates_returns_none_for_zero_tests(self):

        statistics = {
        "ST01": {
            "total": 0,
            "passed": 0,
            "failed": 0
                }
            }

        expected = {"ST01": None}
        
        self.assertEqual(calculate_pass_rates(statistics), expected)

#-------------------------------------------------------------------------------------------------------------
    def test_find_problematic_stations_excludes_rate_equal_to_threshold(self):
        pass_rates = {"ST01": 85.0}
        threshold = 85.0

        self.assertEqual(find_problematic_stations(pass_rates, threshold), {})

#-------------------------------------------------------------------------------------------------------------
    def test_generate_report_with_problematic_stations(self):
        problematic_stations = {
            "ST01": 66.67,
            "ST02": 33.33
        }
        
        threshold = 85.0

        expected = "PRODUCTION TEST REPORT\nThreshold: 85.0%\n\nPROBLEMATIC STATIONS\nST01: 66.67%\nST02: 33.33%\n\nTOTAL: 2"

        self.assertEqual(generate_report(problematic_stations, threshold), expected)


    def test_generate_report_without_problematic_stations(self):
        problematic_stations = {}
        threshold = 85.0

        expected = "PRODUCTION TEST REPORT\nThreshold: 85.0%\n\nPROBLEMATIC STATIONS\nNone\n\nTOTAL: 0"

        self.assertEqual(generate_report(problematic_stations, threshold), expected)

#-------------------------------------------------------------------------------------------------------------
    def test_analyze_tests_returns_only_problematic_stations(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "ST01", "result": "FAIL"},
            {"station": "ST02", "result": "PASS"},
            {"station": "ST02", "result": "PASS"},
            {"station": "ST03", "result": "FAIL"},
            {"station": "ST03", "result": "FAIL"}
        ]

        threshold = 80.0

        expected = {
            "ST01": 50.0,
            "ST03": 0.0
        }

        self.assertEqual(analyze_tests(tests, threshold), expected)


    def test_analyze_tests_returns_empty_dict_for_empty_input(self):
        tests = []
        threshold = 80.0

        self.assertEqual(analyze_tests(tests, threshold), {})

#-------------------------------------------------------------------------------------------------------------
    def test_validate_threshold_rejects_negative_value(self):
        with self.assertRaises(ValueError):
            validate_threshold(-0.01)

    def test_validate_threshold_rejects_value_above_100(self):
        with self.assertRaises(ValueError):
            validate_threshold(100.01)

    def test_validate_threshold_accepts_zero(self):
        self.assertIsNone(validate_threshold(0))

    def test_validate_threshold_accepts_100(self):
        self.assertIsNone(validate_threshold(100))

#-------------------------------------------------------------------------------------------------------------
    def test_validate_tests_returns_none_for_ok_list(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "ST01", "result": "FAIL"},
            {"station": "ST02", "result": "PASS"},
            {"station": "ST02", "result": "PASS"},
            {"station": "ST03", "result": "FAIL"},
            {"station": "ST03", "result": "FAIL"}
        ]

        self.assertIsNone(validate_tests(tests))


    def test_validate_tests_returns_none_for_empty_list(self):
        tests = []
        self.assertIsNone(validate_tests(tests))


    def test_validate_tests_raises_value_error_for_missing_key_station(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"result": "FAIL"},
            {"station": "ST01", "result": "PASS"}
        ]
        with self.assertRaises(ValueError):
            validate_tests(tests)


    def test_validate_tests_raises_value_error_for_missing_key_result(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "ST01"},
            {"station": "ST01", "result": "PASS"}
        ]
        with self.assertRaises(ValueError):
            validate_tests(tests)


    def test_validate_tests_raises_value_error_for_empty_station_id(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "", "result": "PASS"},
            {"station": "ST01", "result": "PASS"}
        ]
        with self.assertRaises(ValueError):
            validate_tests(tests)


    def test_validate_tests_raises_value_error_for_error_result(self):
        tests = [
            {"station": "ST01", "result": "PASS"},
            {"station": "ST01", "result": "ERROR"},
            {"station": "ST01", "result": "PASS"}
        ]
        with self.assertRaises(ValueError):
            validate_tests(tests)

#-------------------------------------------------------------------------------------------------------------    
    def test_save_report_writes_expected_content(self):
        report =    ("PRODUCTION TEST REPORT\n"
                    "Threshold: 85.0%\n"
                    "\n"
                    "PROBLEMATIC STATIONS\n"
                    "ST01: 66.67%\n"
                    "ST02: 33.33%\n"
                    "\n"
                    "TOTAL: 2\n")
        
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "report.txt"
            save_report(report, file_path)

            with open(file_path, encoding="utf-8") as file:
                source = file.read()
                self.assertEqual(source, report)


    def test_save_report_overwrites_existing_file(self):
        old_report =    ("PRODUCTION TEST REPORT\n"
                    "Threshold: 85.0%\n"
                    "\n"
                    "PROBLEMATIC STATIONS\n"
                    "ST01: 66.67%\n"
                    "ST02: 33.33%\n"
                    "\n"
                    "TOTAL: 2\n")        

        new_report =    ("PRODUCTION TEST REPORT\n"
                    "Threshold: 60.0%\n"
                    "\n"
                    "PROBLEMATIC STATIONS\n"
                    "ST02: 33.33%\n"
                    "\n"
                    "TOTAL: 1\n")

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "report.txt"
            file_path.write_text(old_report, encoding="utf-8")
            save_report(new_report, file_path)

            with open(file_path, encoding="utf-8") as file:
                source = file.read()
                self.assertEqual(source, new_report)

if __name__ == "__main__":
    unittest.main()