import mysql.connector
from config import (
    MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE, MYSQL_PORT,
    REDIS_ENABLED, REDIS_HOST, REDIS_PORT, REDIS_DB, REDIS_PASSWORD,
    SEARCH_CACHE_TTL, MAX_SEARCH_RESULTS_PER_PAGE, DEFAULT_SEARCH_RESULTS_PER_PAGE,
    SEARCH_WORKERS, INPUT_SANITIZATION_ENABLED, SQL_INJECTION_PROTECTION_ENABLED
)
import hashlib
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
import re
from typing import List, Dict, Any
import redis

# Redis connection (optional, used if REDIS_ENABLED is True)
redis_client = None
if REDIS_ENABLED:
    try:
        redis_client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            db=REDIS_DB,
            password=REDIS_PASSWORD
        )
        # Test connection
        redis_client.ping()
        print("Connected to Redis")
    except Exception as e:
        print(f"Redis connection error: {e}")
        redis_client = None

def create_connection():
    """Create a database connection with connection pooling support"""
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            port=MYSQL_PORT,
            charset='utf8mb4',
            autocommit=False,
            pool_name="search_pool",
            pool_size=SEARCH_WORKERS * 2
        )
        return conn
    except mysql.connector.Error as e:
        print(f"Database connection error: {e}")
        return None

def generate_cache_key(filters, page, page_size, sort_by, sort_order):
    """Generate a unique cache key for search parameters"""
    params = {
        'filters': filters,
        'page': page,
        'page_size': page_size,
        'sort_by': sort_by,
        'sort_order': sort_order
    }
    params_str = json.dumps(params, sort_keys=True)
    return hashlib.md5(params_str.encode()).hexdigest()

def get_cache(key):
    """Get cached result from Redis or in-memory cache"""
    if REDIS_ENABLED and redis_client:
        try:
            cached_data = redis_client.get(key)
            if cached_data:
                return json.loads(cached_data.decode('utf-8'))
        except Exception as e:
            print(f"Redis cache error: {e}")

    # Fallback to in-memory cache
    if key in globals().get('SEARCH_CACHE', {}):
        cache_entry = globals().get('SEARCH_CACHE', {})[key]
        if datetime.now().timestamp() - cache_entry['timestamp'] < SEARCH_CACHE_TTL:
            return cache_entry['data']

    return None

def set_cache(key, data):
    """Store result in Redis or in-memory cache"""
    if REDIS_ENABLED and redis_client:
        try:
            redis_client.setex(key, SEARCH_CACHE_TTL, json.dumps(data))
            return
        except Exception as e:
            print(f"Redis cache error: {e}")

    # Fallback to in-memory cache
    if 'SEARCH_CACHE' not in globals():
        globals()['SEARCH_CACHE'] = {}

    globals()['SEARCH_CACHE'][key] = {
        'timestamp': datetime.now().timestamp(),
        'data': data
    }

def sanitize_input(text: str) -> str:
    """Sanitize input to prevent SQL injection and XSS"""
    if not text or not INPUT_SANITIZATION_ENABLED:
        return text

    # Remove potentially malicious characters
    sanitized = re.sub(r'[^\w\s-]', '', text)
    return sanitized.strip()

def build_search_query(filters, page, page_size, sort_by, sort_order):
    """Build SQL query based on search filters with pagination and sorting"""
    base_query = """
        SELECT DISTINCT dm.document_id, dm.document_title, dm.document_date,
               dm.document_purpose, dm.document_content, dm.file_name, dm.file_path,
               GROUP_CONCAT(DISTINCT cm.category_name SEPARATOR ', ') as categories,
               GROUP_CONCAT(DISTINCT dpm.department_name SEPARATOR ', ') as departments,
               GROUP_CONCAT(DISTINCT tm.tag_name SEPARATOR ', ') as tags
        FROM document_master dm
        LEFT JOIN link_document_category ldc ON dm.document_id = ldc.document_id
        LEFT JOIN category_master cm ON ldc.category_id = cm.category_id
        LEFT JOIN link_document_department ldd ON dm.document_id = ldd.document_id
        LEFT JOIN department_master dpm ON ldd.department_id = dpm.department_id
        LEFT JOIN link_document_tag ldt ON dm.document_id = ldt.document_id
        LEFT JOIN tag_master tm ON ldt.tag_id = tm.tag_id
        WHERE dm.status = 'ACTIVE'
    """

    conditions = []
    params = []

    # Text search in title, purpose, or content (with input sanitization)
    if 'search_text' in filters and filters['search_text']:
        search_text = sanitize_input(filters['search_text']) if INPUT_SANITIZATION_ENABLED else filters['search_text']
        search_pattern = f"%{search_text}%"
        conditions.append("(dm.document_title LIKE %s OR dm.document_purpose LIKE %s OR dm.document_content LIKE %s)")
        params.extend([search_pattern, search_pattern, search_pattern])

    # Filter by tags (with input sanitization)
    if 'tags' in filters and filters['tags']:
        tag_conditions = []
        for tag in filters['tags']:
            sanitized_tag = sanitize_input(tag) if INPUT_SANITIZATION_ENABLED else tag
            if sanitized_tag:
                tag_conditions.append("tm.tag_name = %s")
                params.append(sanitized_tag)
        if tag_conditions:
            conditions.append(f"({' OR '.join(tag_conditions)})")

    # Filter by categories (with input sanitization)
    if 'categories' in filters and filters['categories']:
        category_conditions = []
        for category in filters['categories']:
            sanitized_category = sanitize_input(category) if INPUT_SANITIZATION_ENABLED else category
            if sanitized_category:
                category_conditions.append("cm.category_name = %s")
                params.append(sanitized_category)
        if category_conditions:
            conditions.append(f"({' OR '.join(category_conditions)})")

    # Filter by departments (with input sanitization)
    if 'departments' in filters and filters['departments']:
        department_conditions = []
        for dept in filters['departments']:
            sanitized_dept = sanitize_input(dept) if INPUT_SANITIZATION_ENABLED else dept
            if sanitized_dept:
                department_conditions.append("dpm.department_name = %s")
                params.append(sanitized_dept)
        if department_conditions:
            conditions.append(f"({' OR '.join(department_conditions)})")

    # Date range filter (validates date format)
    if 'date_from' in filters and filters['date_from']:
        try:
            datetime.strptime(filters['date_from'], '%Y-%m-%d')
            conditions.append("dm.document_date >= %s")
            params.append(filters['date_from'])
        except ValueError:
            pass

    if 'date_to' in filters and filters['date_to']:
        try:
            datetime.strptime(filters['date_to'], '%Y-%m-%d')
            conditions.append("dm.document_date <= %s")
            params.append(filters['date_to'])
        except ValueError:
            pass

    # Status filter (validates status values)
    if 'status' in filters and filters['status']:
        valid_statuses = ['ACTIVE', 'INACTIVE', 'PENDING']
        if filters['status'].upper() in valid_statuses:
            conditions.append("dm.status = %s")
            params.append(filters['status'].upper())

    # Apply conditions
    if conditions:
        base_query += " AND " + " AND ".join(conditions)

    # Group by document to handle multiple categories/departments/tags
    base_query += " GROUP BY dm.document_id"

    # Sorting (prevents SQL injection by validating sort columns)
    valid_sort_columns = {
        'title': 'dm.document_title',
        'date': 'dm.document_date',
        'filename': 'dm.file_name'
    }

    sort_column = valid_sort_columns.get(sort_by, 'dm.document_date')
    sort_direction = 'ASC' if sort_order.lower() == 'asc' else 'DESC'
    base_query += f" ORDER BY {sort_column} {sort_direction}"

    # Pagination (validates offsets)
    offset = (page - 1) * page_size
    base_query += " LIMIT %s OFFSET %s"
    params.extend([page_size, offset])

    return base_query, params

def get_total_count(filters):
    """Get total count of documents matching filters (for pagination info)"""
    query, params = build_search_query(filters, 1, 1, 'date', 'desc')

    count_query = query.replace(
        """SELECT DISTINCT dm.document_id, dm.document_title, dm.document_date,
               dm.document_purpose, dm.document_content, dm.file_name, dm.file_path,
               GROUP_CONCAT(DISTINCT cm.category_name SEPARATOR ', ') as categories,
               GROUP_CONCAT(DISTINCT dpm.department_name SEPARATOR ', ') as departments,
               GROUP_CONCAT(DISTINCT tm.tag_name SEPARATOR ', ') as tags
        FROM document_master dm""",
        "SELECT COUNT(DISTINCT dm.document_id) as total_count FROM document_master dm"
    ).replace(" ORDER BY dm.document_date DESC LIMIT %s OFFSET %s", "")

    conn = create_connection()
    if not conn:
        return 0

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(count_query, params[:-2])
        result = cursor.fetchone()
        return result['total_count'] if result else 0
    except Exception as e:
        print(f"Error getting total count: {e}")
        return 0
    finally:
        conn.close()

def execute_search_query(query: str, params: List[Any]) -> List[Dict]:
    """Execute search query in a separate thread for parallel processing"""
    conn = create_connection()
    if not conn:
        return []

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    except Exception as e:
        print(f"Query execution error: {e}")
        return []
    finally:
        conn.close()

def perform_search(filters):
    """
    Main search function that handles multiple filters, pagination, sorting, and caching.

    Args:
        filters: Dictionary containing search parameters with optional fields:
            - search_text: Text to search in title, purpose, or content
            - tags: List of tag names to filter by
            - categories: List of category names to filter by
            - departments: List of department names to filter by
            - date_from: Start date for date range filter (YYYY-MM-DD)
            - date_to: End date for date range filter (YYYY-MM-DD)
            - status: Document status filter (ACTIVE, INACTIVE, PENDING)
            - page: Page number for pagination (default: 1)
            - page_size: Number of results per page (default: 10)
            - sort_by: Column to sort by (title, date, filename; default: date)
            - sort_order: Sort order (asc or desc; default: desc)

    Returns:
        Dictionary with search results and pagination information
    """
    # Default values
    page = filters.get('page', 1)
    page_size = filters.get('page_size', DEFAULT_SEARCH_RESULTS_PER_PAGE)
    sort_by = filters.get('sort_by', 'date')
    sort_order = filters.get('sort_order', 'desc')

    # Validate inputs
    page = max(1, int(page))
    page_size = max(1, min(int(page_size), MAX_SEARCH_RESULTS_PER_PAGE))

    # Generate cache key
    cache_key = generate_cache_key(filters, page, page_size, sort_by, sort_order)

    # Check cache first
    cached_result = get_cache(cache_key)
    if cached_result:
        return cached_result

    try:
        # Build search query
        query, params = build_search_query(filters, page, page_size, sort_by, sort_order)

        # Execute search and count in parallel
        with ThreadPoolExecutor(max_workers=SEARCH_WORKERS) as executor:
            search_future = executor.submit(execute_search_query, query, params)
            count_future = executor.submit(get_total_count, filters)

            results = search_future.result(timeout=30)
            total_count = count_future.result(timeout=30)

        total_pages = max(1, (total_count + page_size - 1) // page_size)

        # Format results
        formatted_results = []
        for doc in results:
            formatted_results.append({
                'document_id': doc['document_id'],
                'document_title': doc['document_title'],
                'document_date': doc['document_date'].isoformat() if doc['document_date'] else None,
                'document_purpose': doc['document_purpose'],
                'document_content': doc['document_content'],
                'file_name': doc['file_name'],
                'file_path': doc['file_path'],
                'categories': [cat.strip() for cat in doc['categories'].split(',')] if doc['categories'] else [],
                'departments': [dept.strip() for dept in doc['departments'].split(',')] if doc['departments'] else [],
                'tags': [tag.strip() for tag in doc['tags'].split(',')] if doc['tags'] else []
            })

        # Prepare response
        response = {
            'success': True,
            'results': formatted_results,
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': total_count,
                'total_pages': total_pages
            },
            'query_executed': 'success'
        }

        # Cache the result
        set_cache(cache_key, response)

        return response

    except Exception as e:
        print(f"Search error: {e}")
        return {
            'success': False,
            'error': str(e),
            'results': [],
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': 0,
                'total_pages': 0
            }
        }

def create_indexes():
    """Create indexes to improve search performance"""
    conn = create_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()

        indexes = [
            "CREATE INDEX idx_document_title ON document_master(document_title)",
            "CREATE FULLTEXT INDEX idx_document_content ON document_master(document_title, document_purpose, document_content)",
            "CREATE INDEX idx_document_date ON document_master(document_date)",
            "CREATE INDEX idx_document_status ON document_master(status)",
            "CREATE INDEX idx_link_document_category ON link_document_category(document_id)",
            "CREATE INDEX idx_link_document_department ON link_document_department(document_id)",
            "CREATE INDEX idx_link_document_tag ON link_document_tag(document_id)"
        ]

        for index_query in indexes:
            try:
                cursor.execute(index_query)
            except mysql.connector.Error as e:
                if e.errno != 1061:
                    print(f"Error creating index: {e}")

        conn.commit()
        return True

    except Exception as e:
        print(f"Error creating indexes: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

# Initialize indexes on module load (optional)
# create_indexes()
