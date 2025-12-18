"""
Flask Backend for Governance Drafting Agent (GDA)
Handles draft generation API
"""

import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from agent import GovernanceDraftingAgent
from pathlib import Path

app = Flask(__name__, static_folder='static')
CORS(app)

# Initialize GDA
agent = GovernanceDraftingAgent()

@app.route('/')
def index():
    """Serve the main page."""
    return send_from_directory('static', 'index.html')

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Serve CSS files."""
    return send_from_directory('static/css', filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JavaScript files."""
    return send_from_directory('static/js', filename)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Governance Drafting Agent',
        'version': '1.0.0'
    })

@app.route('/api/document-types', methods=['GET'])
def get_document_types():
    """Get available document types."""
    return jsonify({
        'document_types': agent.DOCUMENT_TYPES
    })

@app.route('/api/generate', methods=['POST'])
def generate_draft():
    """Generate government draft."""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['document_type', 'language', 'input_data']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Validate document type
        if data['document_type'] not in agent.DOCUMENT_TYPES:
            return jsonify({
                'error': f'Invalid document type. Must be one of: {", ".join(agent.DOCUMENT_TYPES.keys())}'
            }), 400
        
        # Validate language
        valid_languages = ['en', 'or', 'bilingual']
        if data['language'] not in valid_languages:
            return jsonify({
                'error': f'Invalid language. Must be one of: {", ".join(valid_languages)}'
            }), 400
        
        # Generate draft
        result = agent.generate_draft(
            document_type=data['document_type'],
            language=data['language'],
            input_data=data['input_data'],
            department=data.get('department'),
            subject=data.get('subject')
        )
        
        if result['status'] == 'success':
            return jsonify({
                'success': True,
                'result': result
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5002))
    debug = os.getenv('FLASK_ENV') == 'development'
    
    print(f"🏛️  Governance Drafting Agent starting on http://localhost:{port}")
    print(f"🤖 LLM configured: {agent.client is not None}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
