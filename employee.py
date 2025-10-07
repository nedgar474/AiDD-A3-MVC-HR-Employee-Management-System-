import re
import logging

# configure module logger to write validation errors with timestamps
logging.basicConfig(
    filename='employee_test.log',
    level=logging.ERROR,
    format='%(asctime)s %(levelname)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
_logger = logging.getLogger(__name__)

def _log_and_raise(exc: Exception) -> None:
    """Log the exception message with timestamp and re-raise the exception."""
    _logger.error(str(exc))
    raise exc

class Employee:
    def __init__(self, id: str, fname: str, lname: str, department: str, phNumber: str):
        self._id = None
        self.id = id
        self.fname = fname
        self.lname = lname
        self.department = department
        self.phNumber = phNumber

    @property
    def id(self) -> str:
        return self._id

    @id.setter
    def id(self, value: str):
        if getattr(self, '_id', None) is not None:
            #added logging function to read only error
            _log_and_raise(AttributeError('id is read-only after creation'))
        if not isinstance(value, str) or not value:
            #added logging function to non-empty error
            _log_and_raise(ValueError('id must be a non-empty string'))
        self._id = value

    @property
    def fname(self) -> str:
        return self._fname

    @fname.setter
    def fname(self, value: str):
        if not isinstance(value, str) or not value.strip():
            #added logging to first name empty error
            _log_and_raise(ValueError('First name cannot be empty'))
        if any(char.isdigit() for char in value):
            #added logging to first name digits error
            _log_and_raise(ValueError('First name cannot contain digits'))
        self._fname = value.strip()

    @property
    def lname(self) -> str:
        return self._lname

    @lname.setter
    def lname(self, value: str):
        if not isinstance(value, str) or not value.strip():
            #added logging to last name empty error
            _log_and_raise(ValueError('Last name cannot be empty'))
        if any(char.isdigit() for char in value):
            #added logging to last name digits error
            _log_and_raise(ValueError('Last name cannot contain digits'))
        self._lname = value.strip()

    @property
    def department(self) -> str:
        return self._department

    @department.setter
    def department(self, value: str):
        if not isinstance(value, str):
            #added logging to department string error
            _log_and_raise(ValueError('Department must be a string'))
        if not re.fullmatch(r'[A-Z]{3}', value):
            #added logging to department 3 uppercase letters error
            raise ValueError('Department must be exactly 3 uppercase letters')
        self._department = value

    @property
    def phNumber(self) -> str:
        return self._phNumber

    @phNumber.setter
    def phNumber(self, value: str):
        if not isinstance(value, str) or not value.strip():
            #added logging to pHnumber non empty string error
            _log_and_raise(ValueError('phNumber must be a non-empty string'))
        digits = re.sub(r"\D", "", value)
        if len(digits) != 10:
            #added logging to phNumber not 10 digits error
            _log_and_raise(ValueError('phNumber must contain exactly 10 digits after sanitization'))
        self._phNumber = digits

    def getphNumber(self) -> str:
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
            #added logging to team size integer error
            _log_and_raise(ValueError('team_size must be an integer'))
        if value < 0:
            #added logging to team size negative error
            _log_and_raise(ValueError('team_size cannot be negative'))
        self._team_size = value

    def __str__(self) -> str:
        return f"Manager(id={self.id}, name={self.fname} {self.lname}, dept={self.department}, ph={self.getphNumber()}, team_size={self.team_size})"


if __name__ == '__main__':
    # Quick demo
    e = Employee('E001', 'Alice', 'Smith', 'HRD', '(123)-456-7890')
    print('Employee:', e)
    try:
        Employee('E002', 'Bob1', 'Jones', 'ENG', '1234567890')
    except Exception as ex:
        print('Expected invalid fname:', ex)

    m = Manager('M001', 'Grace', 'Hopper', 'ENG', '987-654-3210', 5)
    print('Manager:', m)
    try:
        Manager('M002', 'Alan', 'Turing', 'ENG', '9876543210', -1)
    except Exception as ex:
        print('Expected invalid team_size:', ex)
