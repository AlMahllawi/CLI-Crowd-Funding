from typing import Callable, TypeVar, ParamSpec, Unpack
from datetime import date
import utils.date
import re
import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


T = TypeVar("T")


def prompt(
    prompt: str = "",
    valid: Callable[[str], bool] | str = lambda i: True,
    invalid_msg: str = "Invalid Input.",
    cast: Callable[[str], T] = lambda x: x
) -> T:
    validate = (
        lambda i: re.match(valid, i)
        is not None
    ) if isinstance(valid, str) else valid

    while True:
        data = input(prompt)
        if not validate(data):
            print(invalid_msg)
            continue
        return cast(data)


def prompt_email() -> str:
    return prompt(
        "E-Mail: ",
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
        "Invalid E-Mail."
    )


def prompt_date(parse: bool = False) -> date | str:
    return prompt(
        "Date: ",
        lambda i: re.match(r'^\d{4}-\d{2}-\d{2}$',
                           i) and utils.date.parse(i) is not None,
        "Invalid Date.",
        utils.date.parse if parse else str
    )


P = ParamSpec("P")


def select(*selections: tuple[str, Callable[P, None], Unpack[P.args]]):
    count = len(selections)
    if count < 2:
        raise Exception("Two selections at least are required.")
    # TODO: validate selections

    for i, selection in enumerate(selections):
        print(f"{i+1}. {selection[0]}")

    selection = selections[prompt(
        f"Select [1-{count}]: ",
        lambda x: x.isdigit() and int(x) in range(1, count+1),
        "Invalid choice.", int
    ) - 1]
    selection[1](*selection[2:])


if __name__ == '__main__':
    print("Select a prompt test:")
    select(
        ('E-Mail', prompt_email),
        ('Date', prompt_date)
    )
