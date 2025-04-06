import pytest


def run_tests():
    pytest.main(["-s","--html=reports/report.html"])

if __name__ == "__main__":
    run_tests()
    # print(yaml_util.read_yaml('test_case.yaml'))