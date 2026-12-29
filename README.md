# Python IT System Monitor

A Python-based system monitoring tool that collects computer hardware, system resource, and network information. It displays monitoring results in the terminal and generates a timestamped system health report.

## Features

- **System Information:** Computer name, operating system, version, architecture, and processor.
- **CPU Monitoring:** CPU usage, logical and physical core counts, and frequency.
- **Memory Monitoring:** Total, used, and available RAM.
- **Disk Monitoring:** Total, used, and free disk space.
- **Network Monitoring:** Internet connectivity checks, ping tests, and network interface information.
- **Website Monitoring:** HTTP status codes, response times, and final URLs.
- **Report Generation:** Saves collected monitoring results in timestamped text reports.
- **Error Handling:** Handles common errors during data collection.

## Technologies Used

- Python
- psutil
- Requests
- Socket
- Subprocess
- Git and GitHub

## Project Structure

```text
python-it-system-monitor/
│
├── tests/                  # Individual test scripts
├── reports/                # Generated system reports
│
├── main.py                 # Main application entry point
├── system_info.py          # System information
├── cpu.py                  # CPU monitoring
├── memory.py               # Memory monitoring
├── disk.py                 # Disk monitoring
├── network.py              # Network monitoring
├── websites.py             # Website monitoring
├── report.py               # Report generation
│
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

## Requirements

- Python 3
- pip
- Git (optional, for cloning the repository)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/karteverything/python-it-system-monitor.git
```

### 2. Navigate into the project directory

```bash
cd python-it-system-monitor
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the main application:

```bash
python main.py
```

The application collects system information, performs network and website checks, displays the results in the terminal, and generates a report inside the `reports/` directory.

## Running Tests

Individual test scripts are available in the `tests/` directory.

For example:

```bash
python .\tests\test_cpu.py
```

You can run other test scripts in the same way by replacing `test_cpu.py` with the relevant filename.

## Generated Reports

Reports are saved in the `reports/` directory and contain:

1. System information
2. CPU information
3. Memory information
4. Disk information
5. Network connectivity
6. Ping test results
7. Network interface information
8. Website monitoring results

Each report includes a timestamp in its filename.

## Platform Notes

This project was developed and tested on Windows.

Some operations are Windows-specific:
- The ping command uses the Windows `-n` option.
- Disk monitoring currently checks the `C:\` drive.

Changes may be required to support other operating systems.

## Project Purpose

This project was developed as a practical learning exercise to strengthen my understanding of Python programming, modular application development, system administration, networking, error handling, and Git version control.

## Author

**KArtEverything**

GitHub: [@karteverything](https://github.com/karteverything)

## License

No licence has been specified yet.
