# Cognitive Helper

A Flask-based web application for identifying and reframing cognitive distortions using AI. Inspired by the book *Feeling Good* by David Burns. I used a database this time instead of saving in a JSON file.

## Features

- **Analyze thoughts** - Submit an automatic thought and receive AI-powered cognitive distortion classification
- **Full CRUD** - Create, read, update, and delete thought entries
- **Re-analyze** - Re-run AI analysis on existing entries
- **Dark-themed UI** - Clean Bootstrap 5 interface

## Technologies Used

- **Python 3** - Application logic
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM and SQLite database
- **OpenAI SDK** - DeepSeek API client for thought analysis
- **Bootstrap 5** - Front-end styling (dark theme)
- **python-dotenv** - Environment variable management

## Getting Started

### Prerequisites

- Python 3.10+
- A DeepSeek API key

### Installation

1. Clone the repository
2. Create a virtual environment:
   ```
   python -m venv .venv
   ```
3. Activate it and install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file with your API key:
   ```
   API_KEY=your_deepseek_api_key_here
   ```
5. Run the application:
   ```
   python run.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## License

MIT
