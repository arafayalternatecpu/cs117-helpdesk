# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Name:** Abdul Rafay Butt  **Registration:** 585492  **Class:** 2K26-CS16
**Instructor:** Junaid Younas  **Lab Engineer:** Eman Sohail
**GitHub repository:** `https://github.com/arafayalternatecpu/cs117-helpdesk`

All data used is fictional.

---

## 1. Design and why I chose it

I built the smallest solution that solves each problem in the use case.

- **Web page:** one static `index.html` with `style.css` and a `logo.svg`. A
  static page needs no database or server code, so it is easy to run with
  `python -m http.server`, and students always see the same simple
  instructions. The page has a title, a short description and five steps for
  reporting a problem (find the device ID, describe the fault, tell staff, no
  passwords, staff update the status).
- **Device records:** a cleaning script (`clean_data.py`) so the cleaning is
  repeatable instead of done by hand. Output goes to a CSV and a SQLite database
  because SQLite is a single file and needs no server.
- **Backup estimator:** a command-line Python program using a loop for input
  and `if` statements for decisions, in the same style as Labs 10 and 12.
- **Own feature:** multiple backup copies plus a low-space warning (less than
  10% free after the backup). Labs usually keep more than one copy, and a
  backup that "just fits" is risky.
- **Git:** README, `.gitignore`, several small commits, and the own feature
  developed on a separate branch (`feature/multiple-copies`) and merged
  through a Pull Request.

## 2. Browser evidence: 200 and 404

I ran `python -m http.server 8000` in the project folder and opened
`http://localhost:8000`. The page links to `style.css` (exists) and to
`rules.html` (does not exist, on purpose). Server log:

```
"GET / HTTP/1.1" 200 -
"GET /style.css HTTP/1.1" 200 -
code 404, message File not found
"GET /rules.html HTTP/1.1" 404 -
```

| Request | Status | Meaning |
|---------|--------|---------|
| `GET /style.css` | **200 OK** | The server found the file and sent it. |
| `GET /rules.html` | **404 Not Found** | The server is working but has no such file. |

Screenshots from the browser Network panel (Developer Tools, F12):

![200 request: style.css](screenshots/200_style_css.png)

![404 request: rules.html](screenshots/404_rules_html.png)

**Why a 404 does not mean the server is down:** a 404 is an HTTP response. For
the server to send it, the server must be running, reachable and able to read
the request. It only says that this one path has no resource. A server that was
down would give no HTTP response at all (a "connection refused" or timeout
error in the browser), not a status code.

## 3. Data cleaning decisions and query results

Raw file: 7 data rows. Clean file: 6 rows.

| Problem in raw data | Decision | Reason |
|---------------------|----------|--------|
| Extra spaces (`" desktop "`) | Trim spaces from every field | Spaces make `"desktop"` different from `"desktop "` in comparisons and SQL. |
| Mixed capitals (`LAPTOP`, `printer`, `active`) | Convert type and status to Title Case | One style means `WHERE status = 'Active'` finds every match. |
| Repeated ID `D203` (one row with status `Repair`, one with status empty) | Treat as one device and keep one row | A device ID must be unique, so it is the primary key in the database. |
| Missing status on the second `D203` row | Fill it from the other copy of the same ID (`Repair`) | The duplicate row shows the real value. Any missing status left with no source would become `Unknown`. |

Cleaned data (`devices_clean.csv`):

| device_id | device_type | status | assigned_to |
|-----------|-------------|--------|-------------|
| D201 | Laptop | Active | Ali |
| D202 | Desktop | Active | Sara |
| D203 | Printer | Repair | Lab A |
| D204 | Laptop | Active | Hina |
| D205 | Router | Spare | Store |
| D206 | Desktop | Repair | Bilal |

The file was imported into the SQLite database `devices.db`, table `devices`
(`device_id` is the primary key). The queries are in `queries.sql`.

**Q1: Which devices need repair?**

```sql
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';
```

| device_id | device_type | assigned_to |
|-----------|-------------|-------------|
| D203 | Printer | Lab A |
| D206 | Desktop | Bilal |

**Q2: How many devices of each type do we have?**

```sql
SELECT device_type, COUNT(*) AS total FROM devices
GROUP BY device_type ORDER BY total DESC, device_type;
```

| device_type | total |
|-------------|-------|
| Desktop | 2 |
| Laptop | 2 |
| Printer | 1 |
| Router | 1 |

**Q3: Which active devices are in use, by person or place?**

```sql
SELECT assigned_to, device_id, device_type FROM devices
WHERE status = 'Active' ORDER BY assigned_to;
```

| assigned_to | device_id | device_type |
|-------------|-----------|-------------|
| Ali | D201 | Laptop |
| Hina | D204 | Laptop |
| Sara | D202 | Desktop |

## 4. Program test cases

Formulas: 1 GB = 1024 MB; time (s) = (total MB x 8) / speed (Mbps). With
copies, total MB = sum of file sizes x number of copies.

| # | Input | Predicted result | Actual result |
|---|-------|------------------|---------------|
| 1 (normal) | 3 files: 500, 1500, 2000 MB; storage 10 GB; speed 100 Mbps; 2 copies | Files total 4000 MB. Two copies need 8000 MB = 7.812 GB, which fits in 10 GB with 2.188 GB (21.9%) left, no warning. Time = 8000 x 8 / 100 = 640 s = 10 min 40 s. | Matches: fits, 2.188 GB left (21.9%), no warning, 640 s (0 h 10 min 40 s). |
| 2 (invalid) | 2 files; first size entered as `-5`, then `0`, then `abc`, then `300`; second file `700`; storage 5 GB; speed 80 Mbps; 1 copy | `-5` and `0` rejected ("must be greater than 0"), `abc` rejected ("valid number"), program asks again. Then 300 + 700 = 1000 MB, fits, time = 1000 x 8 / 80 = 100 s. | Matches: three rejections, then total 1000.00 MB, fits (80.5% left), 100 s. |
| 3 (low space) | Same files as test 1; storage 8 GB; speed 100 Mbps; 2 copies | Needs 7.812 GB of 8 GB, fits, 0.188 GB (2.3%) left, so the low-space warning appears. Time 640 s. | Matches: fits, WARNING shown, 640 s. |
| 4 (does not fit) | 1 file of 6000 MB; storage 5 GB; speed 50 Mbps; 1 copy | 6000 MB = 5.859 GB, which is more than 5 GB, so it does not fit (short by 0.859 GB). Time = 6000 x 8 / 50 = 960 s = 16 min. | Matches: does NOT fit, short by 0.859 GB, 960 s. |

## 5. Cloud and virtual machine plan

### What goes where

| Location | What | Why |
|----------|------|-----|
| **Local (lab computer)** | The working copy of `devices.db` and the CSV files while staff edit them; `index.html` for testing with `python -m http.server`. | Fast, works without internet, and staff control the live records. |
| **Cloud** | A backup copy of `devices_clean.csv` and `devices.db` in the approved cloud storage; the project code in GitHub. | Protects against a failed disk or a stolen computer, and the data is reachable from anywhere. |
| **Virtual machine** | An Ubuntu Linux VM (VirtualBox on a lab PC, or a cloud VM) for practising Linux and Git commands. | A mistake in a VM can be undone by deleting or restoring a snapshot, so real lab computers stay safe. |

### Service models

| Service | Model | Explanation |
|---------|-------|-------------|
| Cloud file storage (for example Google Drive or OneDrive) | **SaaS** | Ready-made application; we only use it and manage our files and sharing. |
| GitHub | **SaaS** | Hosted Git service used through the browser; we manage only our repositories. |
| Cloud virtual machine (for example AWS EC2 or Azure VM) | **IaaS** | Provider supplies the virtual hardware; we install and secure the OS and software. |
| Hosting the help desk page on a web app platform (optional, for example Azure App Service) | **PaaS** | Provider manages the servers and OS; we only deploy the page or code. |

### View-only sharing exercise (fictional file)

Fill this in after you do it:

1. File shared: `fictional_backup_note.txt` (fictional content only).
2. Shared with: `<abdulrafaybutt.rb@gmail.com>` as **Viewer** (view-only).
3. Confirmed the person could open the file but not edit it: `<yes>`.
4. Access removed on `<21-12-2016/3:00>`, and confirmed the link no longer opens: `<yes>`.



### Risks and how to reduce them

| # | Risk | How to reduce it |
|---|------|------------------|
| 1 | A backup file is shared too widely (for example "anyone with the link"). | Share only with named people, use Viewer access, set an expiry, and review and remove access when finished. |
| 2 | Data is lost because there is only one copy, or the single cloud account is lost. | Keep the local copy plus one cloud copy, back up regularly, and use two-factor login on the cloud account. |
| 3 | Passwords or personal records get committed to GitHub by mistake. | Use fictional data only, list secret files in `.gitignore`, and review changes before each commit. |

(A fourth risk worth noting: a cloud VM left running can cost money, so stop
or delete it when finished and set a budget alert.)

## 6. One problem I faced, how I solved it, and what I would improve

**Problem:** One problem I faced during this lab was handling duplicate device records and missing information in the CSV file. The device ID D203 appeared twice, and one of the records had a missing status. This could cause confusion when importing the data into the SQLite database.

**Solution:** To solve this problem, I checked the CSV file, identified the duplicate entry, and cleaned the data by removing the repeated record. I also handled the missing status by marking it as "Unknown" instead of assuming its value. After cleaning the file, I imported it into the database and checked the results using SQL queries.

**Improvement:** In the future, I would improve this process by adding automatic validation to detect duplicate IDs, missing values, and incorrect data before importing the CSV file. This would make the system more accurate, reliable, and easier to maintain.

## Optional challenge: the page does not open on a classmate's computer

Check in this order, stopping at the first thing that fails:

1. **Connection:** are both computers on the same network (same Wi-Fi/LAN)?
   Can the classmate open any other website? If not, fix the network first.
2. **IP address:** the classmate must not use `localhost`, because `localhost`
   always means the computer you are using, so on their machine it points to
   *their* computer. On my computer run `ipconfig` (Windows) or `ip a`
   (Linux/Mac) to find my IPv4 address (for example `192.168.1.20`). Then they
   open `http://192.168.1.20:8000`. Test with `ping 192.168.1.20`.
3. **Server:** is `python -m http.server 8000` still running on my computer,
   in the project folder, and listening on that port? Is a firewall blocking
   port 8000? Allow it for the private network.
4. **HTTP status:** now read what the browser gets. `200` means it works.
   `404` means the server is running but the file or path is wrong (for example
   wrong folder or `index.html` missing). A timeout or "connection refused"
   means the problem is earlier, in steps 1 to 3.
