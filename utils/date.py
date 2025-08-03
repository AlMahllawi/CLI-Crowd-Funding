from typing import Union
from datetime import datetime, date


format = "%Y-%m-%d"  # https://en.wikipedia.org/wiki/ISO_8601


def parse(input: str) -> date:
    try:
        return datetime.strptime(input, format).date()
    except Exception:
        return None


def in_range(check: Union[str, date], start: date = None, end: date = None) -> bool:
    if isinstance(check, str):
        try:
            check = parse(check)
        except ValueError:
            return False

    if start is None and end is None:
        return True
    elif start is None:
        start = check
    elif end is None:
        end = check

    return start <= check <= end


if __name__ == "__main__":
    date_to_check = "2023-10-15"
    start_of_range = date(2023, 10, 1)
    end_of_range = date(2023, 10, 31)

    print(f"Is '{date_to_check}' in range? {in_range(
        date_to_check, start_of_range, end_of_range)}")

    date_to_check = "2023-11-05"
    print(f"Is '{date_to_check}' in range? {in_range(
        date_to_check, start_of_range, end_of_range)}")

    print(f"Is '{date_to_check}' in a no range? {in_range(
        date_to_check)}")
