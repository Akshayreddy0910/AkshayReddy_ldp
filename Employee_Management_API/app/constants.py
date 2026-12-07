APP_TITLE = "Employee Management API"
API_PREFIX = "/employees"
HOME_PATH = "/"

COLLECTION_PATH = "/"
EMPLOYEE_ID_PATH = "/{employee_id}"

DATABASE_URL = "sqlite:///./employees.db"
SQLITE_CONNECT_ARGS = {"check_same_thread": False}

DEFAULT_SKIP = 0
DEFAULT_LIMIT = 10

HTTP_CREATED = 201
HTTP_BAD_REQUEST = 400
HTTP_NOT_FOUND = 404

HOME_MESSAGE = "Employee Management API is running"
DUPLICATE_EMAIL_MESSAGE = "Email already exists"
EMPLOYEE_NOT_FOUND_MESSAGE = "Employee not found"
EMPLOYEE_DELETED_MESSAGE = "Employee deleted successfully"
