import requests

class TestCase:
    def __init__(self, name, url, method, expected_status, body=None):
        self.name = name
        self.url = url
        self.method = method
        self.expected_status = expected_status
        self.body = body

    # Returns a readable description of the test case
    def __str__(self):
        return(f"Name: {self.name}\n"
               f"URL: {self.url}\n"
               f"Method: {self.method}\n"
               f"Expected Status: {self.expected_status}")

    def execute(self):
        # Send the request and handle specific request errors
        try:
            response = requests.request(self.method, self.url, timeout=5, json=self.body)
        except requests.exceptions.Timeout:
            print("Result: ERROR — request timed out")
            return {
                    "name": self.name,
                    "result": "ERROR",
                    "expected_status": self.expected_status,
                    "actual_status": None,
                    "response_time_ms": None,
                    "error_message": "The request timed out."
                }
        except requests.exceptions.ConnectionError:
            print("Result: ERROR — could not connect")
            return {
                    "name": self.name,
                    "result": "ERROR",
                    "expected_status": self.expected_status,
                    "actual_status": None,
                    "response_time_ms": None,
                    "error_message": "Could not connect to the server."
                }
        except requests.exceptions.MissingSchema:
            print("Result: ERROR — URL must start with http:// or https://")
            return {
                    "name": self.name,
                    "result": "ERROR",
                    "expected_status": self.expected_status,
                    "actual_status": None,
                    "response_time_ms": None,
                    "error_message": "URL must start with http:// or https://."
                }
        except requests.exceptions.InvalidURL:
            print("Result: ERROR — Invalid URL")
            return {
                    "name": self.name,
                    "result": "ERROR",
                    "expected_status": self.expected_status,
                    "actual_status": None,
                    "response_time_ms": None,
                    "error_message": "The URL is invalid. Check its format."
                }

        #print(f"Response body: {response.text}")
        print(f"Actual Status: {response.status_code}")
        print(f"Response Time: {response.elapsed.total_seconds() * 1000:.2f} ms")

        # Compares the response's status code with the expected status and returns result and responce time

        if response.status_code == self.expected_status:
            outcome = "PASSED"
        else:
            outcome = "FAILED"

        return {
                "name": self.name,
                "result": outcome,
                "expected_status": self.expected_status,
                "actual_status": response.status_code,
                "response_time_ms": response.elapsed.total_seconds() * 1000,
                "error_message": None
            }