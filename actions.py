import utils.input
import auth
import projects


def new():
    project: projects.Project = {'author': auth.session}

    project['title'] = utils.input.prompt(
        "Title: ", r'^[^\f\n]+$',
        "Invalid title."
    )

    project['target'] = utils.input.prompt(
        "Target: ",
        lambda x: x.isdigit() and int(x) > 0,
        "Invalid amount.", int
    )

    project['period'] = [utils.input.prompt_date(), utils.input.prompt_date()]
    project['period'].sort()
    project['period'] = tuple(project['period'])

    project['details'] = utils.input.prompt(
        "Details: ", r'^[^\f\n]+$',
        "Invalid."
    )

    projects.create(project)
    print("New campaign was created successfully.")

    menu()


def __print_project__(project: projects.Project, index: int = None):
    print(
        (f'{index}. ' if index is not None else '') +
        project['title'] + ' (' + str(project['target']) + 'E£)'
        + ' [' + project['period'][0] + ' => ' + project['period'][1] + ']'
    )
    print('\n' + project['details'])


def __print_projects__(
        __projects__: list[projects.Project],
        serialize: bool = False
):
    for index, project in enumerate(__projects__):
        print('_' * 80)
        __print_project__(project, index+1 if serialize else None)
        print(f"\nContact: {project['author']}")
    else:
        print('_' * 80)


def __choose_project__(__projects__: list[projects.Project]):
    count = len(__projects__)
    if count == 1:
        return 0
    return utils.input.prompt(
        f"Select a project [1-{count}]: ",
        lambda x: x.isdigit() and int(x) in range(1, count+1),
        "Invalid choice.", int
    ) - 1


def edit(author_projects: list[projects.Project]):
    author_projects = projects.author(auth.session)
    project = author_projects[__choose_project__(author_projects)]
    modifications = project.copy()

    # TODO: change author (transfer ownership)

    if input("Edit title? [Y/N]: ").upper() == 'Y':
        while True:
            modifications['title'] = utils.input.prompt(
                "Title: ", r'^[^\f\n]+$',
                "Invalid title."
            )

            if projects.find(modifications['title']) is not None:
                print(
                    "There exists a project with the same name, " +
                    "please choose another one."
                )
            else:
                break

    if input("Edit target? [Y/N]: ").upper() == 'Y':
        modifications['target'] = utils.input.prompt(
            "Target: ",
            lambda x: x.isdigit() and int(x) > 0,
            "Invalid amount.", int
        )

    if input("Edit period? [Y/N]: ").upper() == 'Y':
        modifications['period'] = [
            utils.input.prompt_date(),
            utils.input.prompt_date()
        ]
        modifications['period'].sort()
        modifications['period'] = tuple(modifications['period'])

    if input("Edit details? [Y/N]: ").upper() == 'Y':
        modifications['details'] = utils.input.prompt(
            "Details: ", r'^[^\f\n]+$',
            "Invalid."
        )

    print("Original:-")
    print('_' * 80)
    __print_project__(project)
    print('_' * 80)
    print("Modified:-")
    print('_' * 80)
    __print_project__(modifications)
    print('_' * 80)

    if input("Perform modifications? [Y/N]: ").upper() == 'Y':
        projects.edit(project['title'], modifications)

    menu()


def delete(author_projects: list[projects.Project]):
    project = author_projects[__choose_project__(author_projects)]
    if input(F"Delete \"{project['title']}\"? [Y/N]: ").upper() != 'Y':
        menu()
        return
    projects.delete(project['title'])
    print("Deleted successfully.")
    menu()


def view_all():
    __print_projects__(projects.search())
    menu()


def search():
    points = [utils.input.prompt_date(True), utils.input.prompt_date(True)]
    points.sort()
    __print_projects__(projects.search(*points))
    menu()


def manage():
    author_projects = projects.author(auth.session)
    if not author_projects:
        print("You have not raised any campaigns yet.")
        menu()
        return
    print("Own campaigns mangement:-")
    __print_projects__(author_projects, serialize=True)
    utils.input.select(
        ('Edit', edit, author_projects),
        ('Delete', delete, author_projects),
        ('Back to actions menu', menu)
    )


def view():
    print("Campaigns viewing:-")
    utils.input.select(
        ('All', view_all),
        ('Date search', search),
        ('Back to actions menu', menu)
    )


def menu():
    print("Campaigns actions:-")
    utils.input.select(
        ('Raise New', new),
        ('Manage own', manage),
        ('View', view),
        ('Logout', lambda: print("See you."))
    )
