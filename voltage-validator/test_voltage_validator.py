import pytest
from voltage_validator import evaluate_measurements

expected_value = 5
tolerance = 0.1

@pytest.mark.parametrize(
    "measurements, expected_pass_count, expected_fail_count", 
    [
        ([5.0, 4.72, 5.15], 1, 2),
        ([4.72, 5.15], 0, 2),
        ([5.0, 4.72, 5.15], 1, 2),
        ([5.0, 5.02, 4.95], 3, 0),
        ([], 0, 0),
        ([4.9], 1, 0),
        ([5.1], 1, 0)
    ],
    ids=["test_case_1", "test_case_2", "test_case_3", "test_case_4", "test_empty_measurements", 
         "test_lower_boundry_measurement", "test_upper_boundary_measurement"]
)
def test_evaluate_measurements(measurements, expected_pass_count, expected_fail_count):
    pass_count, fail_count, total_measurements, pass_rate, failed_measurements = evaluate_measurements(
        measurements, expected_value, tolerance
    )

    assert pass_count == expected_pass_count
    assert fail_count == expected_fail_count
    assert total_measurements == len(measurements)  

    expected_pass_rate = round((expected_pass_count / total_measurements) * 100, 2) if total_measurements > 0 else 0 
    assert pass_rate == expected_pass_rate
    
    expected_failed_measurements = [
        measurement for measurement in measurements if abs(measurement - expected_value) > tolerance
    ]
    assert failed_measurements == expected_failed_measurements