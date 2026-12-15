#!/usr/bin/python3

import json
import psycopg2
import sys
import socket
import syslog
vm_hostname = socket.gethostname()
try:
    with open('/etc/healthconnect/db.json') as config_file:
        db_config = json.load(config_file)
    conn_params = {'host': '10.0.3.2', 'database': 'healthconnect_db', 'user': 'hc_admin', 'password': db_config['password']}
    conn = psycopg2.connect(**conn_params)
    cur = conn.cursor()
    cur.execute('SELECT name, status, last_visit FROM patients;')
    rows = cur.fetchall()
    print('Content-Type: text/html')
    print()
    print('<html>')
    print('<head><title>HealthConnect Live Data</title></head>')
    print('<body>')
    print('<h1>HealthConnect Secure Portal</h1>')
    print(f"<p style='color:blue;'><b>Backend Instance:</b> {vm_hostname}</p>")
    print('<hr>')
    print('<h2>Patient Data (Live Database Feed)</h2>')
    print('<ul>')
    for row in rows:
        print(f'<li><b>Patient:</b> {row[0]} | <b>Status:</b> {row[1]}</li>')
    print('</ul>')
    print("<p style='color:green;'><b>✔ Backend Connected:</b> System operational.</p>")
    print('</body></html>')
    cur.close()
    conn.close()
except Exception as e:
    syslog.syslog(syslog.LOG_ERR, f'DB_ERROR: Connection Failed - {str(e)}')
    print('Content-Type: text/html')
    print()
    print('<html><body>')
    print('<h2>HealthConnect System Error</h2>')
    print(f"<p style='color:blue;'><b>Reporting Instance:</b> {vm_hostname}</p>")
    print("<p style='color:red;'><b>✘ Connection Failed:</b> Unable to reach database.</p>")
    print(f"<pre>Error Details: {'Database temporarily unavailable.'}</pre>")
    print('</body></html>')
