from monitor import classify_status

assert classify_status(199) == "Unexpected HTTP status"
assert classify_status(299) == ""
assert classify_status(300) == "Unexpected HTTP status"

assert classify_status(400) == "HTTP client error"
assert classify_status(499) == "HTTP client error"

assert classify_status(500) == "HTTP server error"
assert classify_status(599) == "HTTP server error"
assert classify_status(600) == "Unexpected HTTP status"

print("All tests pass")