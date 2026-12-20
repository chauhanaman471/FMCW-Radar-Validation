# This python file is used for running test case to validate following requirements
# Each test case is also provided an accepted criteria which marks case as "PASS" or "FAIL"

# REQ-001	Nominal range estimation
# Acceptance Criteria : Range error <= 0.15 meters

# REQ-002 — Range sweep validation
# Verify that the range estimation algorithm meets the specified accuracy across multiple target distances.

def nominal_range_estimation (expected_range, measured_range, tolerance = 0.15):
    range_difference = abs(expected_range - measured_range)
    if range_difference <= tolerance:
        print(f"Measured range is within the tolerance")
        return True
    else:
        print(f"Measured range exceeds the tolerance")
        return False
