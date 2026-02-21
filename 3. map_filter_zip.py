# scenario: Data processing pipeline
raw_data = [25, 30, 35, 40, 45, 50]
thresholds = [30, 35, 40, 45, 50, 55]

# map: Transform data
normalized_data = list(map(lambda x: x / 100, raw_data))
print("Normalized data:", normalized_data)

# filter: Filter valid data points
valid_data = list(filter(lambda x: x >= 30, raw_data))
print("Valid data (>=30):", valid_data)

# zip: Combine datasets
combined = list(zip(raw_data, thresholds))
print("Combined data:", combined)

# Practical: Create dictionary from two lists
field_names = ["id", "name", "age"]
field_types = ["integer", "string", "integer"]
schema = dict(zip(field_names, field_types))
print("Schema:", schema)
