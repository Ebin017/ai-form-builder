def validate_fields(schema, data):

    errors = []

    for field in schema:

        label = field["label"]

        if field["required"] and not data.get(label):
            errors.append(f"{label} is required")

    return errors