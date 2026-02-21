# scenario: Data quality checks
record = {"value": 150, "status": "pending"}

# Ternary for status classification
is_valid = True if record["value"] > 0 else False
status = "processed" if record["status"] == "pending" else record["status"]

# Nested ternary for data categorization
category = (
    "high" if record["value"] > 100 else "medium" if record["value"] > 50 else "low"
)

print(f"Valid: {is_valid}, Status: {status}, Category: {category}")
