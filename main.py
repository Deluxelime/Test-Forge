from test_case import TestCase

# Creates the test cases
test1 = TestCase(
    name="Create User",
    url="https://jsonplaceholder.typicode.com/users",
    method="POST",
    expected_status=201,
    body={"name": "Ian", "email": "ian@example.com"}
)

test2 = TestCase(
    name="Get Users",
    url="https://jsonplaceholder.typicode.com/users",
    method="GET",
    expected_status=200,
)

test3 = TestCase(
    name="Unexpected Status",
    url="https://jsonplaceholder.typicode.com/users",
    method="GET",
    expected_status=300,
)

test4 = TestCase(
    name="Missing URL Scheme",
    url="jsonplaceholder.typicode.com/users",
    method="GET",
    expected_status=200,
)

# Stores the test cases in a list
tests = [test1, test2, test3, test4]

# Sets up counters for the results
passed = 0
failed = 0
errors = 0
results = []

# Iterates through the list of test cases
for test in tests:
    print(test)
    # Runs the test and stores the returned result
    result = test.execute()
    results.append(result)
    # Increments the appropriate counter based on the result
    if result["result"] == "PASSED":
        passed += 1
    elif result["result"] == "FAILED":
        failed += 1
    elif result["result"] == "ERROR":
        errors += 1

    print()

for result in results:
    if result["response_time_ms"] is None:
        response_time = "N/A"
    else:
        response_time = f"{result['response_time_ms']:.2f} ms"

    if result['actual_status'] is None:
        status = "N/A"
    else:
        status = result['actual_status']

    if result['error_message'] is None:
        error = "N/A"
    else:
        error = result['error_message']

    print(f"{result['name']}: {result['result']} | "
        f"Status: {status} | Expected: {result['expected_status']} | Time: {response_time} | Error: {error}")


print(f"Total: {len(tests)}")
print(f"PASSED: {passed}\nFAILED: {failed}\nERRORS: {errors}")

