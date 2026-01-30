from flask import Flask, request, jsonify
from flask_cors import CORS
from search_logic import perform_search

app = Flask(__name__)
CORS(app)

@app.route('/search', methods=['POST'])
def search():
    try:
        filters = request.get_json()
        if not isinstance(filters, dict):
            return jsonify({
                'success': False,
                'error': 'Invalid JSON format',
                'results': [],
                'pagination': {
                    'page': 1,
                    'page_size': 10,
                    'total_count': 0,
                    'total_pages': 0
                }
            }), 400

        results = perform_search(filters)
        return jsonify(results)

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'results': [],
            'pagination': {
                'page': 1,
                'page_size': 10,
                'total_count': 0,
                'total_pages': 0
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True)
