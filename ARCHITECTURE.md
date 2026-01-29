# Project Architecture Diagram

## How the Project Works

```
┌─────────────────────────────────────────────────────────────────────┐
│                              PROJECT                                │
└─────────────────────────────────────────────────────────────────────┘

PHASE 1: Log Counter (01_log_counter.py)
═══════════════════════════════════════════════════════════════

    logs.txt                Python Script              Output
    ┌──────────┐           ┌──────────────┐         ┌──────────┐
    │ INFO     │           │ Count each   │         │ INFO: 9  │
    │ ERROR    │  ──────>  │ log level    │  ─────> │ ERROR: 7 │
    │ WARNING  │           │ in memory    │         │ WARN: 4  │
    └──────────┘           └──────────────┘         └──────────┘

PHASE 2: SQL Database Integration (02_parse_logs_to_sql.py)
═══════════════════════════════════════════════════════════════

    logs.txt              Python Parser            SQL Database
    ┌──────────┐         ┌──────────────┐         ┌────────────────┐
    │ Raw log  │         │ 1. Read file │         │   logs.db      │
    │ entries  │ ──────> │ 2. Parse     │ ──────> │                │
    │ (text)   │         │ 3. Extract   │         │ ┌────────────┐ │
    └──────────┘         │    - time    │         │ │ logs table │ │
                         │    - level   │         │ │            │ │
                         │    - message │         │ │ id | time  │ │
                         │    - user    │         │ │ 1  | 12:34 │ │
                         │ 4. INSERT    │         │ │ 2  | 12:35 │ │
                         └──────────────┘         │ │ ...        │ │
                                                  │ └────────────┘ │
                                                  └────────────────┘
    
PHASE 3: Query & Analysis (03_query_logs.py)
═══════════════════════════════════════════════════════════════

    SQL Database                SQL Queries               Results
    ┌────────────────┐         ┌─────────────────┐     ┌──────────────┐
    │   logs.db      │         │ Query 1:        │     │ Statistics   │
    │                │ ──────> │ SELECT level,   │ ──> │ by level     │
    │ ┌────────────┐ │         │ COUNT(*)        │     └──────────────┘
    │ │ 20 records │ │         │ GROUP BY level  │     
    │ └────────────┘ │         └─────────────────┘     ┌──────────────┐
    │                │         ┌─────────────────┐     │ All errors   │
    │                │ ──────> │ Query 2:        │ ──> │ for debug    │
    │                │         │ WHERE level =   │     └──────────────┘
    │                │         │ 'ERROR'         │     
    │                │         └─────────────────┘     ┌──────────────┐
    │                │         ┌─────────────────┐     │ User         │
    │                │ ──────> │ Query 3:        │ ──> │ activity     │
    │                │         │ GROUP BY user   │     └──────────────┘
    │                │         └─────────────────┘     
    └────────────────┘         ... (8 queries total)   

```

---

## Data Flow Diagram

```
Step 1: RAW LOG FILE
┌──────────────────────────────────────────────────────────────┐
│ 2025-10-88 12:34:56 INFO User 'alice' logged in             │
│ 2025-10-88 12:35:01 ERROR Failed to connect to database     │
│ 2025-10-88 12:36:15 WARNING Disk usage at 85%               │
└──────────────────────────────────────────────────────────────┘
                            │
                            │ Python reads and parses
                            ▼
Step 2: PARSED DATA (Python Dictionary)
┌──────────────────────────────────────────────────────────────┐
│ {                                                            │
│   'timestamp': '2025-10-88 12:34:56',                       │
│   'level': 'INFO',                                          │
│   'message': "User 'alice' logged in",                      │
│   'user': 'alice'                                           │
│ }                                                            │
└──────────────────────────────────────────────────────────────┘
                            │
                            │ INSERT INTO logs
                            ▼
Step 3: SQL DATABASE
┌─────────────────────────────────────────────────────────────────┐
│ Table: logs                                                     │
├─────┬──────────────────┬─────────┬─────────────────┬──────────┤
│ id  │ timestamp        │ level   │ message         │ user     │
├─────┼──────────────────┼─────────┼─────────────────┼──────────┤
│  1  │ 2025-10-88 12:34 │ INFO    │ User 'alice'... │ alice    │
│  2  │ 2025-10-88 12:35 │ ERROR   │ Failed to...    │ NULL     │
│  3  │ 2025-10-88 12:36 │ WARNING │ Disk usage...   │ NULL     │
└─────┴──────────────────┴─────────┴─────────────────┴──────────┘
                            │
                            │ SELECT queries
                            ▼
Step 4: ANALYSIS RESULTS
┌──────────────────────────────────────────────────────────────┐
│ • INFO: 9 entries                                            │
│ • ERROR: 7 entries (35% error rate - HIGH!)                 │
│ • WARNING: 4 entries                                         │
│ • 5 active users (alice, bob, carol, dave, eve)             │
│ • 3 disk-related warnings                                    │
└──────────────────────────────────────────────────────────────┘
```

---

## Database Schema Visualization

```
Table: logs
┌─────────────────────────────────────────────────────────────┐
│ Column Name  │ Data Type │ Description                      │
├──────────────┼───────────┼──────────────────────────────────┤
│ id           │ INTEGER   │ Primary Key (auto-increment)     │
│              │           │ Unique identifier for each log   │
├──────────────┼───────────┼──────────────────────────────────┤
│ timestamp    │ TEXT      │ When the log event happened      │
│              │           │ Format: "YYYY-MM-DD HH:MM:SS"    │
├──────────────┼───────────┼──────────────────────────────────┤
│ level        │ TEXT      │ Severity level                   │
│              │           │ Values: INFO, ERROR, WARNING     │
├──────────────┼───────────┼──────────────────────────────────┤
│ message      │ TEXT      │ Full log message text            │
│              │           │ Contains details of the event    │
├──────────────┼───────────┼──────────────────────────────────┤
│ user         │ TEXT      │ Username (if found in message)   │
│              │           │ Can be NULL if no user mentioned │
├──────────────┼───────────┼──────────────────────────────────┤
│ created_at   │ TIMESTAMP │ When record was inserted to DB   │
│              │           │ Auto-generated by SQLite         │
└──────────────┴───────────┴──────────────────────────────────┘

Indexes: Primary key on 'id' column
Constraints: timestamp and level are NOT NULL
```

---

## SQL Query Examples - Visual

```
QUERY 1: Count by Level (Aggregation)
════════════════════════════════════════
SQL: SELECT level, COUNT(*) FROM logs GROUP BY level;

Database Table          Processing              Result
┌────┬───────┐          ┌──────────┐          ┌─────────┬───────┐
│ id │ level │          │ GROUP BY │          │ level   │ count │
├────┼───────┤   ────>  │ level    │   ────>  ├─────────┼───────┤
│ 1  │ INFO  │          │          │          │ INFO    │ 9     │
│ 2  │ ERROR │          │ COUNT(*) │          │ ERROR   │ 7     │
│ 3  │ WARN  │          │ for each │          │ WARNING │ 4     │
│ ...│ ...   │          └──────────┘          └─────────┴───────┘
└────┴───────┘


QUERY 2: Filter Errors (Filtering)
════════════════════════════════════════
SQL: SELECT * FROM logs WHERE level = 'ERROR';

All Records              Filter               Errors Only
┌────┬───────┐          ┌────────┐          ┌────┬───────┐
│ 1  │ INFO  │          │ Keep   │          │ 2  │ ERROR │
│ 2  │ ERROR │  ─────>  │ only   │  ─────>  │ 4  │ ERROR │
│ 3  │ WARN  │          │ ERROR  │          │ 8  │ ERROR │
│ 4  │ ERROR │          │ level  │          │ ...│ ...   │
│ ...│ ...   │          └────────┘          └────┴───────┘
└────┴───────┘


QUERY 3: User Activity (Grouping & Counting)
════════════════════════════════════════
SQL: SELECT user, COUNT(*) FROM logs WHERE user IS NOT NULL 
     GROUP BY user;

Database                Processing              Result
┌────┬───────┐          ┌──────────┐          ┌───────┬───────┐
│ id │ user  │          │ Filter   │          │ user  │ count │
├────┼───────┤   ────>  │ NOT NULL │   ────>  ├───────┼───────┤
│ 1  │ alice │          │          │          │ alice │ 2     │
│ 2  │ NULL  │          │ GROUP BY │          │ bob   │ 2     │
│ 3  │ bob   │          │ user     │          │ carol │ 2     │
│ 4  │ alice │          │          │          │ dave  │ 1     │
│ ...│ ...   │          │ COUNT(*) │          │ eve   │ 1     │
└────┴───────┘          └──────────┘          └───────┴───────┘
```

