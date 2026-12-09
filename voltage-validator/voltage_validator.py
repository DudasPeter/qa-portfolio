def evaluate_measurements(measurements, expected_value, tolerance):

    pass_counter = 0
    fail_counter = 0
    total_measurements = 0
    pass_rate = 0
    failed_measurements = []

    for measurement in measurements:
        total_measurements += 1

        if measurement < expected_value - tolerance or measurement > expected_value + tolerance:
            fail_counter += 1
            failed_measurements.append(measurement)

        else:
            pass_counter += 1

    if total_measurements > 0:
        pass_rate = round((pass_counter / total_measurements) * 100, 2)
    else:
        pass_rate = 0

    return  pass_counter, fail_counter, total_measurements, pass_rate, failed_measurements

if __name__ == "__main__":

    measurements = [5.01, 4.98, 5.03, 4.72, 5.00, 5.15]

    expected_value = 5
    tolerance = 0.1


    pass_count, fail_count, total_measurements, pass_rate, failed_measurements = evaluate_measurements(
        measurements, expected_value, tolerance
    )

    print(f"PASS: {pass_count}")
    print(f"FAIL: {fail_count}")
    print(f"TOTAL: {total_measurements}")
    print(f"PASS RATE: {pass_rate}%")
    print(f"Failed Measurements: {failed_measurements} V")