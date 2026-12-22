• HDFS GUI Management System

A lightweight graphical interface for managing Hadoop Distributed File System (HDFS) using Docker Desktop.

--> Features
- Browse HDFS directories.
- Create directories.
- Rename directories.
- Delete directories.
- Upload files to HDFS.
- Download files from HDFS.
- View file metadata.

--> Technologies
- Python
- CustomTkinter
- Requests
- Apache Hadoop HDFS
- Docker Desktop
- Docker Compose

--> Requirements
- Windows 10/11
- Docker Desktop
- Python 3.10 or later
- PowerShell

--> Installation

 1. Clone the repository
```powershell
git clone YOUR_REPOSITORY_URL
```

 2. Start HDFS
```powershell
cd "1- hdfs"
.\start-hdfs.ps1
```

 3. Create Python virtual environment
```powershell
cd hdfs-gui
python -m venv venv
```

 4. Activate environment
```powershell
.\venv\Scripts\Activate.ps1
```

 5. Install dependencies
```powershell
pip install -r requirements.txt
```

 6. Run the application
```powershell
python main.py
```

--> Access HDFS
- NameNode Web UI: http://localhost:9870
- HDFS RPC: localhost:9000

--> Stop HDFS
From the project root:
```powershell
docker compose stop
```

--> Notes
- HDFS data is stored in Docker named volumes.
- Avoid `docker compose down -v` unless you intend to delete stored HDFS data.
- The project uses a standalone HDFS setup with NameNode and DataNode.