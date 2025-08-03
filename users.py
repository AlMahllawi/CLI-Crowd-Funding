from pathlib import Path

file_path = Path('users.txt')


def find_password(email: str) -> str | None:  # TODO: remove, vulnerability.
    file_path.touch()
    with open(file_path, 'r') as file:
        # TODO: replace linear search
        for line in file:
            parsed = line.strip().split('\f')
            if len(parsed) != 5:
                continue
            if parsed[2] == email:
                return parsed[4]


def add(
        email: str, password: str,
        name: tuple[str, str] = ('', ''), phone: str = ''
):
    if find_password(email) is not None:
        raise Exception("User exists.")
    # TODO: maintain the order when inserting
    with open(file_path, 'a') as file:
        # TODO: handle missing new line (\n)
        file.write(  # TODO: hash password
            f'{name[0]}\f{name[1]}\f{email}\f{phone}\f{password}\n'
        )
