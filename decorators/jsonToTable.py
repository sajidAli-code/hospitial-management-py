from functools import wraps


def json_to_table(json_data):
    if not json_data:
        return "No data available."

    if isinstance(json_data, dict):
        json_data = [json_data]

    headers = list(json_data[0].keys())
    rows = [
        [str(item.get(header, "")) for header in headers]
        for item in json_data
    ]

    widths = [
        max(len(str(header)), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]

    def format_row(values):
        return "| " + " | ".join(
            str(value).ljust(widths[index])
            for index, value in enumerate(values)
        ) + " |"

    separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"
    table = [
        separator,
        format_row(headers),
        separator,
    ]

    for row in rows:
        table.append(format_row(row))

    table.append(separator)

    return "\n".join(table)


def json_table(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        json_data = func(*args, **kwargs)
        return json_to_table(json_data)

    return wrapper
