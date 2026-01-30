# Search Query API Test Interface

This is a simplified web interface to test the Search Query API Python application. It provides a user-friendly UI to search for documents in the database using various filters.

## Features

- **Text Search**: Search in document titles, purposes, or content
- **Filters**:
  - Tags (comma-separated values)
  - Categories (comma-separated values)
  - Departments (comma-separated values)
  - Date range
- **Pagination**: Results per page selection (10, 25, 50, 100)
- **Responsive Design**: Works on desktop and mobile devices
- **Loading Indicator**: Shows search progress
- **Error Handling**: Displays meaningful error messages

## Requirements

- A running instance of the Search Query API (see main project README)
- A web browser (Chrome, Firefox, Safari, Edge)
- Internet connection (to load Bootstrap and jQuery from CDNs)

## Usage

1. Ensure the Search Query API is running at `http://localhost:5000`
2. Open `index.php` in a web browser
3. Enter your search criteria:
   - **Search Text**: Enter keywords to search in document titles, purposes, or content
   - **Tags**: Enter comma-separated tags (e.g., "research, project")
   - **Categories**: Enter comma-separated categories (e.g., "report, presentation")
   - **Departments**: Enter comma-separated departments (e.g., "computer science, engineering")
   - **Date From/To**: Select a date range to filter by document date
4. Click the **SEARCH** button or press Enter in the search text field
5. View results in the table
6. Use pagination controls to navigate through pages of results

## Technical Details

### API Endpoint

The interface connects to:

- **URL**: `http://localhost:5000/search`
- **Method**: POST
- **Content Type**: application/json

### Search Parameters

```json
{
  "search_text": "keyword",
  "tags": ["tag1", "tag2"],
  "categories": ["category1", "category2"],
  "departments": ["dept1", "dept2"],
  "date_from": "2023-01-01",
  "date_to": "2023-12-31",
  "page": 1,
  "page_size": 25,
  "sort_by": "date",
  "sort_order": "desc"
}
```

### Response Format

```json
{
  "success": true,
  "results": [
    {
      "document_id": 1,
      "document_title": "Sample Document",
      "document_date": "2023-05-15",
      "document_purpose": "Test document",
      "document_content": "This is a test document",
      "file_name": "sample.docx",
      "file_path": "/documents/sample.docx",
      "categories": ["report"],
      "departments": ["computer science"],
      "tags": ["test", "sample"]
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 25,
    "total_count": 100,
    "total_pages": 4
  }
}
```

## Design

- **Bootstrap 4.5**: Responsive grid system and components
- **jQuery 3.6.0**: DOM manipulation and AJAX calls
- **Custom CSS**: Modern styling with clean design

## Browser Support

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## Troubleshooting

### API Connection Errors

- Check if the API is running at `http://localhost:5000`
- Verify that CORS is enabled (should be by default in the API)
- Check your firewall settings
- Look at browser console for detailed error messages

### No Results Found

- Check your search criteria
- Verify that documents exist in the database with the specified criteria
- Check the API logs for any errors

### Pagination Issues

- Results per page: Try selecting a smaller number
- Check that you're not on the last page

## Development

To modify or enhance the interface:

1. Edit `index.php` - Main HTML structure and JavaScript
2. Modify CSS styles in the `<style>` section
3. Update JavaScript functions to add new features
4. Ensure all dependencies are properly loaded from CDNs

## License

See main project license.
