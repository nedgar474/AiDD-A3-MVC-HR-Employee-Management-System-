"""User-facing view helpers for the employee CLI app.

This module provides simple functions to:
- display a menu
- prompt the user for input
- display a list of employees
- show informational/error messages

It includes a small `main()` demo that loads `employees.csv` via
`employeeData.load_employees_from_csv` and shows outputs. The demo is
non-interactive when run under automated tests.
"""

from typing import Iterable

import employee
import employeeData

def display_menu() -> None:
    #Print the main menu options.
    print('\nEmployee Management')
    print('1) Load employees from CSV')
    print('2) List loaded employees')
    print('3) Exit')



def prompt_input(prompt: str) -> str:
    """Prompt the user and return their input (stripped).

    For automated or non-interactive runs, this function can be monkey-patched
    or replaced in tests.
    """
    try:
        return input(prompt).strip()
    except EOFError:
        return ''


def display_employees(employees: Iterable[employee.Employee]) -> None:
    """Pretty-print a list/iterable of employees."""
    print('\nEmployees:')
    count = 0
    for e in employees:
        print('-', e)
        count += 1
    if count == 0:
        print(' (no employees loaded)')


def show_message(msg: str, error: bool = False) -> None:
    """Display a message to the user. `error=True` prints to stderr-style prefix."""
    prefix = 'ERROR:' if error else 'INFO:'
    print(f"{prefix} {msg}")


def main(non_interactive: bool = True) -> None:
    """Demo runner. If `non_interactive` is True it will load the bundled
    `employees.csv` and print results without prompting the user.
    """
    csv_path = 'employees.csv'
    if non_interactive:
        emps, errs = employeeData.load_employees_from_csv(csv_path)
        display_employees(emps)
        if errs:
            show_message('Some rows failed to load; see details below', error=True)
            for err in errs:
                print('-', err)
        return

    # Interactive loop
    loaded = []
    while True:
        display_menu()
        choice = prompt_input('Select option: ')
        if choice == '1':
            path = prompt_input('CSV path (default employees.csv): ') or csv_path
            emps, errs = employeeData.load_employees_from_csv(path)
            loaded = emps
            show_message(f'Loaded {len(emps)} employees')
            if errs:
                show_message(f'{len(errs)} rows failed to load', error=True)
        elif choice == '2':
            display_employees(loaded)
        elif choice == '3' or choice.lower() == 'q':
            show_message('Goodbye')
            break
        else:
            show_message('Unknown option; try again', error=True)


if __name__ == '__main__':
    main(non_interactive=True)
