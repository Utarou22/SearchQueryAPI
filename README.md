# Document Search System

A high-performance document search system with advanced filtering, pagination, and caching capabilities.

## Features

### 🔍 **Advanced Search Capabilities**

- **Full-Text Search**: Search across document titles, purposes, and contents
- **Multiple Filters**:
  - Tags filtering
  - Categories filtering
  - Departments filtering
  - Date range filtering
  - Status filtering (ACTIVE/INACTIVE/PENDING)

### ⚡ **Performance Optimizations**

- **Caching System**:
  - Redis for production
  - In-memory cache as fallback
  - Configurable TTL (default: 5 minutes)

- **Parallel Processing**:
  - ThreadPoolExecutor for search and count operations
  - Configurable worker count (default: 4)

- **SQL Optimization**:
  - Indexed fields for faster queries
  - Connection pooling
  - Optimized query construction

- **Pagination**:
  - Configurable page sizes (1-100)
  - Total count calculation for UI display

### 🛡️ **Security Features**

- **Input Sanitization**:
  - SQL injection protection
  - XSS prevention
  - Date format validation

- **SQL Injection Protection**:
  - Parameterized queries
  - Input validation
  - Whitelisting of valid sort columns

### 📊 **Scalability**

- Horizontal scalability with Redis caching
- Connection pooling for database connections
- Efficient memory management
- Query optimization for large datasets

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Caching**: Redis (optional)
- **Concurrency**: ThreadPoolExecutor
- **Security**: Cryptography library

## Installation

### Prerequisites

- Python 3.8+
- MySQL 5.7+
- Redis (optional but recommended for production)

### Setup

1. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure the database**:
   - Import the schema from `database/schema.sql`
   - Update `config.py` with your database credentials

3. **Configure Redis (optional)**:
   - Install Redis server
   - Set `REDIS_ENABLED = True` in `config.py`
   - Update Redis connection parameters

4. **Create indexes**:
   ```bash
   python -c "from search_logic import create_indexes; create_indexes()"
   ```

## Usage

### Starting the Server

```bash
python app.py
```

The API will be available at `http://localhost:5000/search`

### API Endpoint

**POST /search**

Request JSON body:

```json
{
  "search_text": "report",
  "tags": ["finance", "quarterly"],
  "categories": ["documents"],
  "departments": ["Sales"],
  "date_from": "2023-01-01",
  "date_to": "2023-12-31",
  "status": "ACTIVE",
  "page": 1,
  "page_size": 20,
  "sort_by": "date",
  "sort_order": "desc"
}
```

Response:

```json
{
  "success": true,
  "results": [
    {
      "document_id": 1,
      "document_title": "Q3 Financial Report",
      "document_date": "2023-09-30T00:00:00",
      "document_purpose": "Quarterly financial report for Q3 2023",
      "document_content": "Full report content...",
      "file_name": "q3_financial_report.pdf",
      "file_path": "/documents/reports/q3_2023.pdf",
      "categories": ["Financial Reports"],
      "departments": ["Sales", "Finance"],
      "tags": ["quarterly", "finance"]
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total_count": 150,
    "total_pages": 8
  },
  "query_executed": "success"
}
```

## Configuration

### Key Configuration Parameters in `config.py`

```python
# Database Configuration
MYSQL_HOST = "localhost"
MYSQL_PORT = 3306
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_DATABASE = "ids"

# Redis Configuration
REDIS_ENABLED = False
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0

# Search Configuration
SEARCH_CACHE_TTL = 300  # 5 minutes
MAX_SEARCH_RESULTS_PER_PAGE = 100
SEARCH_WORKERS = 4

# Security Configuration
INPUT_SANITIZATION_ENABLED = True
SQL_INJECTION_PROTECTION_ENABLED = True
```

## Performance Recommendations

### For Large Datasets (100,000+ documents)

1. **Enable Redis Caching**:

   ```python
   REDIS_ENABLED = True
   ```

2. **Adjust Worker Count**:

   ```python
   SEARCH_WORKERS = 8  # Based on CPU cores
   ```

3. **Optimize MySQL Configuration**:

   ```ini
   [mysqld]
   innodb_buffer_pool_size = 2G
   key_buffer_size = 256M
   max_connections = 200
   query_cache_size = 128M
   ```

4. **Add More Indexes**:
   ```sql
   CREATE INDEX idx_document_department ON link_document_department(department_id, document_id);
   CREATE INDEX idx_document_category ON link_document_category(category_id, document_id);
   CREATE INDEX idx_document_tag ON link_document_tag(tag_id, document_id);
   ```

### Query Optimization Tips

1. **Use Specific Filters**: Combine multiple filters to reduce result set size
2. **Limit Result Size**: Use pagination with reasonable page sizes (10-50)
3. **Avoid Wildcard Prefixes**: Use "report" instead of "%report" for faster searches
4. **Date Range Optimization**: Use specific date ranges to limit scanned rows

## Monitoring and Maintenance

### Cache Monitoring

```python
import redis

r = redis.Redis(host='localhost', port=6379, db=0)
print("Cache hits:", r.info()['keyspace_hits'])
print("Cache misses:", r.info()['keyspace_misses'])
```

### Database Performance Monitoring

```sql
-- Show slow queries
SHOW VARIABLES LIKE 'slow_query_log';
SET GLOBAL slow_query_log = ON;

-- Check index usage
EXPLAIN SELECT * FROM document_master WHERE document_title LIKE '%report%';
```

## Architecture Overview

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend API                          │
│  - Flask HTTP Server                                     │
│  - Request/Response Handling                             │
│  - Error Handling                                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                Search Logic                              │
│  - Query Building with Parameterization                  │
│  - Input Validation & Sanitization                        │
│  - Cache Management (Redis/In-Memory)                     │
│  - Parallel Processing (ThreadPoolExecutor)              │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         ▼                       ▼
┌──────────────────┐    ┌──────────────────┐
│    MySQL         │    │    Redis         │
│  - Document Data │    │  - Cached Results│
│  - Search Indexes│    │  - Session Data  │
└──────────────────┘    └──────────────────┘
```

## Scalability Roadmap

### Phase 1 - Current Implementation

- In-memory caching
- Parallel processing
- Connection pooling
- Index optimization

### Phase 2 - Performance Improvements

- Redis Cluster for distributed caching
- Elasticsearch integration for full-text search
- Load balancing with Nginx
- Horizontal scaling with Docker Swarm/Kubernetes

### Phase 3 - Advanced Features

- Real-time search with WebSocket
- Advanced analytics and reporting
- User behavior tracking
- AI-powered search recommendations

## Contributing

Please read `CONTRIBUTING.md` for details on our code of conduct, and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## Support

For support, please create an issue in the GitHub repository or contact the development team.
