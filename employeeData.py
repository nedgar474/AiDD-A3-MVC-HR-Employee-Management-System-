import csv
import os
from typing import List, Tuple

import employee


def save_employees_to_csv(path: str, employees: List[employee.Employee], include_header: bool = True) -> None:
    """Save employees to CSV. Columns: id,fname,lname,department,phNumber,team_size."""
    dirname = os.path.dirname(path)
    if dirname:
        os.makedirs(dirname, exist_ok=True)

    with open(path, 'w', newline='', encoding='utf-8') as fh:
        writer = csv.writer(fh)
        if include_header:
            writer.writerow(['id', 'fname', 'lname', 'department', 'phNumber', 'team_size'])
        for e in employees:
            team = ''
            # Manager may have team_size attribute
            if hasattr(e, 'team_size'):
                team = str(getattr(e, 'team_size'))
            writer.writerow([e.id, e.fname, e.lname, e.department, e.getphNumber(), team])

def load_employees_from_csv(path: str) -> Tuple[List[employee.Employee], List[str]]:
	"""Load employees from a CSV file.

	Expected CSV columns (header optional): id,fname,lname,department,phNumber[,team_size]

	Returns a tuple (employees, errors) where `employees` is a list of created
	`employee.Employee` or `employee.Manager` objects and `errors` is a list of
	human-readable error messages for rows that failed to parse or validate.
	"""
	employees: List[employee.Employee] = []
	errors: List[str] = []

	if not os.path.exists(path):
		errors.append(f"file not found: {path}")
		return employees, errors

	with open(path, newline='', encoding='utf-8') as fh:
		reader = csv.reader(fh)
		rows = list(reader)
		if not rows:
			return employees, errors

		# Detect header row by checking for known column names
		first = rows[0]
		header_tokens = {c.strip().lower() for c in first}
		has_header = bool(header_tokens & {'id', 'fname', 'lname', 'department', 'phnumber', 'ph_number', 'phone', 'team_size', 'team size'})
		start_idx = 1 if has_header else 0

		for i, row in enumerate(rows[start_idx:], start=start_idx + 1):
			if not row or all(not cell.strip() for cell in row):
				continue
			# Ensure at least 5 columns to map to fields
			padded = (row + [''] * 6)[:6]
			id_, fname, lname, department, ph, team = [c.strip() for c in padded]

			try:
				if team:
					try:
						ts = int(team)
					except Exception:
						raise ValueError('team_size must be an integer')
					obj = employee.Manager(id_, fname, lname, department, ph, ts)
				else:
					obj = employee.Employee(id_, fname, lname, department, ph)
				employees.append(obj)
			except Exception as ex:
				errors.append(f"row {i}: {ex}")

	return employees, errors


if __name__ == '__main__':
	sample = os.path.join(os.path.dirname(__file__), 'employees.csv')
	emps, errs = load_employees_from_csv(sample)
	print(f'Loaded {len(emps)} employees')
	for e in emps:
		print('-', e)
	if errs:
		print('\nErrors:')
		for err in errs:
			print('-', err)


