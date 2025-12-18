# Governance Drafting Agent (GDA)

Official document drafting system for the **Government of Odisha** with AI-powered generation and bilingual support.

## Features

🏛️ **6 Document Types**
- Office Notes
- Official Letters
- Office Orders
- Government Resolutions (GR)
- Circulars
- Minutes of Meeting (MoM)

🌐 **Language Support**
- English
- Odia (ଓଡ଼ିଆ)
- Bilingual (Both languages)

🌿 **Nature-Themed Interface**
- Beautiful forest-inspired design
- Light green color scheme
- Animated background elements

🤖 **AI-Powered**
- OpenAI GPT-4 integration
- Strict government writing style enforcement
- Uses only provided information (no hallucinations)

## Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation & Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd GDA
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

3. **Start the application:**
   ```bash
   ./start_all.sh
   ```

   The script will automatically:
   - Check Python installation
   - Install dependencies
   - Verify configuration
   - Kill any existing servers
   - Start the Flask server on port 5002

4. **Access the application:**
   Open your browser to: **http://localhost:5002**

## Manual Setup

If you prefer manual setup:

```bash
# Install dependencies
pip3 install -r requirements.txt

# Start the server
python3 app.py
```

## Usage

1. Select document type from dropdown
2. Enter department name (optional)
3. Add subject line (optional)
4. Choose output language (English/Odia/Bilingual)
5. Enter content details and points
6. Click "Generate Draft"
7. Copy or download the generated document

## Project Structure

```
GDA/
├── agent.py              # Core GDA logic with OpenAI integration
├── app.py                # Flask backend with REST API
├── requirements.txt      # Python dependencies
├── start_all.sh         # Automated startup script
├── .env                 # Environment configuration (not in git)
├── .env.example         # Example environment file
├── .gitignore          # Git ignore rules
├── static/              # Frontend files
│   ├── index.html      # Main HTML interface
│   ├── css/
│   │   └── style.css   # Styling with nature theme
│   └── js/
│       └── app.js      # Frontend JavaScript logic
└── uploads/            # Upload directory (empty, for future use)
```

## API Endpoints

- `GET /` - Serve main application
- `GET /api/health` - Health check endpoint
- `GET /api/document-types` - List available document types
- `POST /api/generate` - Generate draft document

### Generate Endpoint Request Format

```json
{
  "document_type": "note|letter|order|gr|circular|mom",
  "language": "en|or|bilingual",
  "input_data": "Content points to include...",
  "department": "Department name (optional)",
  "subject": "Subject line (optional)"
}
```

## Configuration

Edit `.env` file to configure:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4
TEMPERATURE=0.2

# Flask Configuration
FLASK_ENV=development
FLASK_PORT=5002
```

## Dependencies

- `flask==3.0.0` - Web framework
- `flask-cors==4.0.0` - CORS support
- `python-dotenv==1.0.0` - Environment variable management
- `openai==1.54.0` - OpenAI API client
- `httpx==0.27.2` - HTTP client
- `werkzeug==3.0.1` - WSGI utilities

## Troubleshooting

### Port Already in Use
If port 5002 is in use:
1. Change `FLASK_PORT` in `.env` file to another port
2. Or stop the process using port 5002:
   ```bash
   lsof -i :5002
   kill -9 <PID>
   ```

### Dependencies Not Installing
```bash
pip3 install --upgrade pip
pip3 install -r requirements.txt
```

### API Key Issues
Ensure your `.env` file has a valid OpenAI API key:
```bash
OPENAI_API_KEY=sk-...
```

## Development

### Running in Debug Mode
Debug mode is enabled by default in development:
```bash
FLASK_ENV=development python3 app.py
```

### Adding New Document Types
1. Add document type to `DOCUMENT_TYPES` in `agent.py`
2. Add format guidelines in `_build_system_prompt()`
3. Update frontend dropdown in `static/index.html`

## Security Notes

- Never commit `.env` file to version control
- Keep your OpenAI API key secure
- Use production WSGI server (like Gunicorn) for deployment
- This is a development server - not for production use

## License

For official use by Government of Odisha.

## Version

**v1.0.0** - Initial Release

---

**Powered by AI** | Government of Odisha | ଓଡ଼ିଶା ସରକାର
