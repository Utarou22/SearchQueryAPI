MYSQL_USER = "remote_admin"
MYSQL_PASSWORD = "nlp_pass"
MYSQL_DATABASE = "doc_management_system"
MYSQL_PORT = 3306

IS_HOST=True

if IS_HOST:
    MYSQL_HOST = "localhost"
else:
    MYSQL_HOST = "192.168.192.182"

# Redis Configuration for caching
REDIS_ENABLED = False
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
REDIS_PASSWORD = ""

# Search Configuration
SEARCH_CACHE_TTL = 300  # 5 minutes
MAX_SEARCH_RESULTS_PER_PAGE = 100
DEFAULT_SEARCH_RESULTS_PER_PAGE = 10
SEARCH_WORKERS = 4  # Number of parallel search workers

# Security Configuration
INPUT_SANITIZATION_ENABLED = True
SQL_INJECTION_PROTECTION_ENABLED = True
