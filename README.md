# Meal Planner

> **⚠️ Note: This project is incomplete work and is no longer under active development.**

A Python script to generate weekly meal plans and save them to Google Calendar events.

## Overview

Meal Planner is a CLI tool that integrates with Google Calendar to help you organize your weekly meal planning. It connects to your Google Calendar using service account credentials and can create meal planning events for specified date ranges.

## Features

- **Google Calendar Integration**: Connects to Google Calendar using service account authentication
- **Event Management**: Create and manage meal planning events
- **CLI Interface**: Simple command-line interface using Click
- **Configuration Support**: Supports configuration files for easy setup
- **Date Range Planning**: Generate meal plans for specific date ranges

## Installation

### Prerequisites

- Python 3.9 or higher
- Poetry (for dependency management)
- Google Cloud Service Account credentials

### Setup

1. **Install dependencies**:
   ```bash
   poetry install
   ```

2. **Google Calendar Setup**:
   - Create a Google Cloud service account
   - Enable the Google Calendar API
   - Download the credentials JSON file
   - Copy the `credentials.json` to `~/.local/mealplanner/credentials.json`

3. **Configuration**:
   - Copy the `mealplannerrc.sample` to `~/.config/mealplannerrc`
   - Add your Google Calendar ID and other required configuration

## Usage

### Basic Usage

```bash
# Run with configuration file
mealplanner

# Run with explicit parameters
mealplanner --credentials /path/to/credentials.json --menu-calendar-id your-calendar-id
```

### Command Options

- `--credentials`: Path to Google service account credentials JSON file
- `--menu-calendar-id`: The ID of the Google Calendar where meal events will be created

## Configuration File

Create a configuration file at `~/.config/mealplannerrc`:

```ini
credentials=/path/to/your/credentials.json
menu-calendar-id=your-google-calendar-id@google.com
```

## Development

### Project Structure

```
mealplanner/
├── mealplanner/           # Main package
│   ├── __init__.py       # Package version
│   ├── mealplanner.py    # CLI entry point
│   ├── calendar.py       # Google Calendar integration
│   └── planner.py        # Meal plan generation logic
├── tests/                # Test suite
├── tools/                # Utility scripts
└── credentials/          # Google credentials (not in git)
```

### Running Tests

The project uses pytest for testing:

```bash
# Quick test run (development)
pytest -q --maxfail=1 --tb=line

# Full test suite
pytest -q --tb=short

# Test specific file
pytest tests/test_calendar.py -q --maxfail=1 --tb=line
```

### Code Quality

The project includes several code quality tools:

- **Black**: Code formatting
- **isort**: Import sorting
- **Flake8**: Linting
- **mypy**: Type checking
- **pre-commit**: Git hooks for code quality

Run code formatting:
```bash
poetry run black .
poetry run isort .
```

### Architecture

#### Core Components

1. **Calendar Class** (`mealplanner/calendar.py:34`): Handles Google Calendar API interactions
   - Authenticates with service account credentials
   - Manages calendar events (create, retrieve)
   - Handles timezone information

2. **Event Class** (`mealplanner/calendar.py:10`): Represents calendar events
   - Contains event details (start, end, summary, description)
   - Converts to Google Calendar API format

3. **Planner Class** (`mealplanner/planner.py:6`): Generates meal planning events
   - Currently creates basic placeholder events
   - Extensible for more sophisticated meal planning logic

4. **CLI Interface** (`mealplanner/mealplanner.py:19`): Command-line entry point
   - Uses Click for argument parsing
   - Supports configuration files
   - Integrates all components

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite and ensure all tests pass
6. Run code quality checks
7. Submit a pull request

### Coding Guidelines

- Follow PEP 8 style guidelines
- Use type hints for function signatures
- Write tests for new functionality
- Update documentation for new features

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

Simone Gaiarin (simgunz@gmail.com)
