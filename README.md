# WohnungAgent

Automated apartment hunting tool for the German rental market.

## Overview

WohnungAgent monitors rental websites, filters listings based on criteria, and automatically submits applications via email or web forms.

Supported platforms:
- WG-Gesucht
- ImmobilienScout24
- Immonet  
- Immowelt

## Installation

### Setup
```bash
# Clone repository
git clone https://github.com/yourusername/WohnungAgent.git
cd WohnungAgent

# Quick setup
python quick_setup.py

# Manual setup (alternative)
python -m venv .venv
.venv\Scripts\activate  # Windows

# source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
playwright install chromium
```

## Running the Application

```bash
# Demo version (recommended)
streamlit run app_simple.py

# Full version (requires email configuration)
streamlit run app.py
```

Access at: `http://localhost:8501`

## Configuration

### Demo Mode
Default mode uses mock data for safe testing.

### Production Mode
1. Copy `templates/email_template.html.default` to `templates/email_template.html`
2. Edit template with your information
3. Configure email settings via UI or `.env` file

Example `.env`:
```
EMAIL_ADDRESS=your.email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
```

## Architecture

### Components
- **Scrapers**: Web scraping modules for each platform (`scrapers/`)
- **Database**: SQLite storage for listings and applications (`database/`)
- **Application Manager**: Email/form submission handling (`utils/`)
- **Search Manager**: Scraping coordination and filtering (`utils/`)

### Tech Stack
- **Web Scraping**: Playwright
- **Database**: SQLAlchemy + SQLite
- **Frontend**: Streamlit
- **Processing**: asyncio for concurrent operations

### Database Schema
```sql
CREATE TABLE listings (
    id INTEGER PRIMARY KEY,
    title VARCHAR NOT NULL,
    price FLOAT NOT NULL,
    size FLOAT NOT NULL,
    location VARCHAR NOT NULL,
    url VARCHAR UNIQUE NOT NULL,
    source VARCHAR NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE applications (
    id INTEGER PRIMARY KEY,
    listing_id INTEGER REFERENCES listings(id),
    status VARCHAR DEFAULT 'pending',
    method VARCHAR NOT NULL,
    application_date DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Project Structure
```
WohnungAgent/
├── app.py                 # Main application
├── app_simple.py          # Demo version
├── database/
│   ├── models.py          # SQLAlchemy models
│   └── operations.py      # Database operations
├── scrapers/
│   ├── base_scraper.py    # Base scraper class
│   ├── wg_gesucht_scraper.py
│   ├── immoscout_scraper.py
│   └── ...
├── utils/
│   ├── search_manager.py
│   ├── application_manager.py
│   └── email_sender.py
└── templates/
    ├── email_template.html
    └── form_template.txt
```

## Features

### Scraping
- Real-time monitoring of multiple platforms
- Duplicate detection across websites
- Configurable filtering (location, price, size, amenities)
- Anti-detection measures (delays, user agents, rate limiting)

### Applications
- Automated email applications
- Web form submission
- Document attachment support
- Application tracking and history

### Interface
- Search results display
- Favorites management
- Application status tracking
- Real-time progress updates

## Limitations

- Some platforms implement bot detection
- Email applications more reliable than form submissions
- Manual CAPTCHA solving may be required
- German rental websites only

## Testing

Use `app_simple.py` for testing with mock data.

