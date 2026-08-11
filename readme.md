# PostgreSQL Schema & Table Inspector

A lightweight Python utility script to inspect database tables, schema definitions, column data types, nullability, and row counts for a PostgreSQL database.

## 📁 Project Structure

```
POC/
├── .env                # Local environment variables (git-ignored)
├── .env.example        # Example environment variables template
├── .gitignore          # Git ignore rules
├── main.py             # Main database inspection script
├── readme.md           # Project documentation
└── requirements.txt    # Python package dependencies
```

## 📋 Prerequisites

- **Python**: 3.8 or higher
- **PostgreSQL**: Running instance with target database
- **Python Dependencies**:
  - `psycopg2` or `psycopg2-binary`
  - `python-dotenv` (optional, for loading `.env` automatically)

## ⚙️ Setup & Configuration

1. **Configure Environment Variables:**
   Copy `.env.example` to `.env` if not already present:
   ```bash
   cp .env.example .env
   ```

2. **Update Database Credentials in `.env`:**
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=postgres
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

Execute the inspection script:

```bash
python main.py
```

### Features:
- Fetches all public base tables.
- Reports total column counts and row counts for each table.
- Details column name, data type, and nullability flags.

## 📄 License

MIT
