# DT - log analyzer for user activity
(Flask + Python + SQL + HTML)

DT is a data tracker (hence the name DT!) that takes an upload of user activity logs and analyzes it. By importing CSV logs, it stores them in an SQL database and then generates real-time usage reports!

# Features 
- Upload CSV use logs via the web interface
- Store logs in SQLite using SQLAlchemy ORM
- Generate activity reports (most active users, total events, and more!)
- Future: add downloadable reports and visualizations

# Requirements 
- pip
- Python 3.8+
- CSV format must include user_id, action, timestamp

