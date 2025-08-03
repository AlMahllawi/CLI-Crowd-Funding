from typing import Callable, TypedDict
from pathlib import Path
from datetime import date
import utils.date


file_path = Path('projects.txt')


class Project(TypedDict):
    author: str
    title: str
    target: int
    period: tuple[str, str]
    details: str


def __parse__(line: str) -> Project:
    parsed = line.strip().split('\f')

    if len(parsed) != 6:
        return

    return {
        'author': parsed[0],
        'title': parsed[1],
        'target': int(parsed[2]),
        'period': (parsed[3], parsed[4]),
        'details': parsed[5].replace('\\n', '\n')
    }


def __compose__(project: Project) -> str:
    return (
        project['author'] + '\f' +
        project['title'] + '\f' +
        str(project['target']) + '\f' +
        project['period'][0] + '\f' +
        project['period'][1] + '\f' +
        project['details'].replace('\n', '\\n') + '\n'
    )


def __find__(match: Callable[[Project], bool], only_one: bool = True):
    projects = []
    file_path.touch()
    with open(file_path, 'r') as file:
        # TODO: replace linear search
        for line in file:
            project = __parse__(line)
            if project is None:
                continue

            if match(project):
                if only_one:
                    return project
                projects.append(project)
    return None if only_one else projects


def find(title: str) -> Project | None:
    return __find__(lambda project: project['title'] == title)


def search(start: date = None, end: date = None) -> list[Project]:
    return __find__(lambda project: (
        utils.date.in_range(
            utils.date.parse(project['period'][0]),
            start, end
        )
        or
        utils.date.in_range(
            utils.date.parse(project['period'][1]),
            start, end
        )
    ), only_one=False)


def author(email: str) -> list[Project]:
    return __find__(lambda project: project['author'] == email, only_one=False)


def create(project: Project):
    if find(project['title']) is not None:
        raise Exception("There exist a project with the same name.")
    # TODO: maintain the order when inserting
    with open(file_path, 'a') as file:
        # TODO: handle missing new line (\n)
        file.write(__compose__(project))


def edit(title: str, modification: Project):
    with open(file_path, 'r') as file:
        lines = file.readlines()

    with open(file_path, 'w') as file:
        for line in lines:
            project = __parse__(line)
            if project is None:
                continue
            file.write(__compose__(modification)
                       if project['title'] == title else line)


def delete(title: str):
    with open(file_path, 'r') as file:
        lines = file.readlines()

    with open(file_path, 'w') as file:
        for line in lines:
            project = __parse__(line)
            if project is None or project['title'] == title:
                continue
            file.write(line)
