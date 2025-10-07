import re


class Employee:
	def __init__(self, id: str, fname: str, lname: str, department: str, phNumber: str):
		# set via properties to ensure validation
		self._id = None
		import re


		class Employee:
		    def __init__(self, id: str, fname: str, lname: str, department: str, phNumber: str):
		        # set via properties to ensure validation
		        self._id = None
		        self.id = id
		        self.fname = fname
		        self.lname = lname
		        self.department = department
		        self.phNumber = phNumber

		    # ID: read-only after creation
		    @property
		    def id(self) -> str:
		        return self._id

		    @id.setter
		    def id(self, value: str):
		        if getattr(self, '_id', None) is not None:
		            raise AttributeError('id is read-only after creation')
		        if not isinstance(value, str) or not value:
		            raise ValueError('id must be a non-empty string')
		        self._id = value

		    # First name
		    @property
		    def fname(self) -> str:
		        return self._fname

		    @fname.setter
		    def fname(self, value: str):
		        if not isinstance(value, str) or not value.strip():
		            raise ValueError('First name cannot be empty')
		        if any(char.isdigit() for char in value):
		            raise ValueError('First name cannot contain digits')
		        self._fname = value.strip()

		    # Last name
		    @property
		    def lname(self) -> str:
		        return self._lname

		    @lname.setter
		    def lname(self, value: str):
		        if not isinstance(value, str) or not value.strip():
		            raise ValueError('Last name cannot be empty')
		        if any(char.isdigit() for char in value):
		            raise ValueError('Last name cannot contain digits')
		        self._lname = value.strip()

		    # Department: exactly 3 uppercase letters
		    @property
		    def department(self) -> str:
		        return self._department

		    @department.setter
		    def department(self, value: str):
		        if not isinstance(value, str):
		            raise ValueError('Department must be a string')
		        if not re.fullmatch(r'[A-Z]{3}', value):
		            raise ValueError('Department must be exactly 3 uppercase letters')
		        self._department = value

		    # Phone number stored as unformatted 10-digit string
		    @property
		    def phNumber(self) -> str:
		        return self._phNumber

		    @phNumber.setter
		    def phNumber(self, value: str):
		        if not isinstance(value, str) or not value.strip():
		            raise ValueError('phNumber must be a non-empty string')
		        # strip all non-digit characters
		        digits = re.sub(r"\D", "", value)
		        if len(digits) != 10:
		            raise ValueError('phNumber must contain exactly 10 digits after sanitization')
		        self._phNumber = digits

		    def getphNumber(self) -> str:
		        """Return the unformatted 10-digit phone number."""
		        return self._phNumber

		    def __str__(self) -> str:
		        return f"Employee(id={self.id}, name={self.fname} {self.lname}, dept={self.department}, ph={self.getphNumber()})"


		class Manager(Employee):
		    def __init__(self, id: str, fname: str, lname: str, department: str, phNumber: str, team_size: int):
		        super().__init__(id, fname, lname, department, phNumber)
		        self.team_size = team_size

		    @property
		    def team_size(self) -> int:
		        return self._team_size

		    @team_size.setter
		    def team_size(self, value: int):
		        if not isinstance(value, int):
		            raise ValueError('team_size must be an integer')
		        if value < 0:
		            raise ValueError('team_size cannot be negative')
		        self._team_size = value

		    def __str__(self) -> str:
		        return f"Manager(id={self.id}, name={self.fname} {self.lname}, dept={self.department}, ph={self.getphNumber()}, team_size={self.team_size})"


		if __name__ == '__main__':
		    # simple demonstration tests
		    examples = []
		    try:
		        e = Employee('E001', 'Alice', 'Smith', 'HRD', '(123)-456-7890')
		        print('Created:', str(e))
		        examples.append(e)
		    except Exception as ex:
		        print('Failed creating valid employee:', ex)

		    # invalid examples
		    tests = [
		        ('E002', '', 'Brown', 'ENG', '1234567890'),
		        ('E003', 'Bob1', 'Brown', 'ENG', '1234567890'),
		        ('E004', 'Bob', 'Brown2', 'ENG', '1234567890'),
		        ('E005', 'Cathy', 'Jones', 'Engineering', '1234567890'),
		        ('E006', 'Dan', 'Miller', 'FIN', '123-45-678')
		    ]

		    for t in tests:
		        try:
		            emp = Employee(*t)
		            print('Unexpected success for', t[0])
		        except Exception as exc:
		            print(f'Expected failure for {t[0]}: {exc}')

		    # Manager tests
		    try:
		        m = Manager('M001', 'Grace', 'Hopper', 'ENG', '987-654-3210', 5)
		        print('Manager created:', str(m))
		    except Exception as e:
		        print('Failed creating valid manager:', e)

		    # invalid manager
		    try:
		        m2 = Manager('M002', 'Alan', 'Turing', 'ENG', '9876543210', -1)
		        print('Unexpected success for manager M002')
		    except Exception as e:
		        print('Expected failure for M002:', e)
	        except Exception as exc:
	            print(f'Expected failure for {t[0]}: {exc}')

	    # Manager tests
	    try:
	        m = Manager('M001', 'Grace', 'Hopper', 'ENG', '987-654-3210', 5)
	        print('Manager created:', str(m))
	    except Exception as e:
	        print('Failed creating valid manager:', e)

	    # invalid manager
	    try:
	        m2 = Manager('M002', 'Alan', 'Turing', 'ENG', '9876543210', -1)
	        print('Unexpected success for manager M002')
	    except Exception as e:
	        print('Expected failure for M002:', e)

