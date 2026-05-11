def required_fields(data, fields):
    missing = [field for field in fields if field not in data or data[field] in ('', None)]
    return missing
