# Mini Agentic System Administration Assistant

**Course:** System and Network Administration (SNA)  
**Programme:** BS Information Technology  
**Student:** Jam Sabir  
**Roll No:** BSIT-2K23-64  
**Instructor:** Dr. Bilal Sheikh

## Project overview

This is a small, rule-based agentic system administration demonstration built with Python and Flask. It accepts a user request, chooses one of two approved tools, displays the result, and stores the request/tool/result in PostgreSQL.

### Features
- Flask web interface.
- `get_system_info`: reports OS, hostname, release and architecture.
- `check_disk_space`: reports total, used and free disk space.
- PostgreSQL execution-history storage.
- `/health` endpoint for a basic service check.
- `.env`-based database credentials; `.env` is excluded from Git.

**Important:** This implementation is a rule-based tool-calling agent, not an LLM-powered AI system. If the assignment rubric explicitly requires an LLM, an LLM integration must be added and demonstrated separately.

## Requirements
- Ubuntu Server 22.04 or compatible Linux
- Python 3
- PostgreSQL
- A virtual environment

## Installation

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip postgresql
mkdir -p ~/sna-agent
```

Copy the project files into `~/sna-agent`, then:

```bash
cd ~/sna-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Database setup

Create the database and role using a secure password (do not use the example password in a real deployment):

```bash
sudo -u postgres psql
```

In the PostgreSQL prompt:

```sql
CREATE DATABASE agentic_ai_db;
CREATE USER agentuser WITH PASSWORD 'REPLACE_WITH_A_STRONG_PASSWORD';
\c agentic_ai_db
```

Then apply the schema as a database administrator:

```bash
sudo -u postgres psql -d agentic_ai_db -f schema.sql
```

If the table already exists from the original assignment setup, the schema's `CREATE TABLE IF NOT EXISTS` will preserve it. Ensure the `agentuser` role has the listed table and sequence permissions.

Create a local `.env` file:

```bash
nano .env
```

Add this line, replacing the password with the actual database password:

```env
DATABASE_URL=postgresql://agentuser:YOUR_PASSWORD@localhost:5432/agentic_ai_db
```

Protect the secret:

```bash
chmod 600 .env
```

Never upload `.env`, passwords, private keys, or database dumps containing sensitive data to a public repository.

## Run and test

```bash
source venv/bin/activate
python test_db.py
python app.py
```

Open the application at `http://YOUR_VM_PUBLIC_IP:5000` after confirming the VM's public IP and configuring the Azure Network Security Group to permit TCP 5000 only from your own public IP. The local UFW rule must also permit the port.

Test the health endpoint:

```bash
curl http://127.0.0.1:5000/health
```

Expected response:

```json
{"status":"ok"}
```

Try these requests in the web page:
- `show system information`
- `check disk space`

Verify saved requests:

```bash
sudo -u postgres psql -d agentic_ai_db -c \
"SELECT id, user_request, tool_used, result, created_at FROM execution_history ORDER BY id DESC;"
```

## Security notes
- Keep PostgreSQL on localhost; do not expose port 5432 publicly.
- Restrict SSH and application access in Azure NSG to trusted source IPs.
- Keep `.env` out of Git and restrict its permissions.
- The Flask built-in server is for a classroom demonstration, not production hosting.
- Do not run arbitrary shell commands from user input.

## Suggested assignment evidence / deliverables
1. Azure VM overview and successful SSH terminal.
2. Azure VNet/subnet and NSG configuration.
3. Linux package, user, permissions, virtual environment and Nginx evidence.
4. Agent web page showing both tool outputs.
5. PostgreSQL connection test and stored execution-history query.
6. UFW status, SSH hardening output, `.env` permissions, update service and backup listing.

Use screenshots from your own VM. Do not use sample screenshots as evidence of completed work.
