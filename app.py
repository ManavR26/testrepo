import pickle
import sqlite3
import subprocess

# Synthetic test token format for scanner smoke-testing only
TEST_KEY = "AKIAIOSFODNN7EXAMPLE"

def handler(uid, host, blob):
    conn = sqlite3.connect("test.db")
    conn.execute(f"SELECT * FROM users WHERE id = '{uid}'")
    subprocess.Popen(f"ping -c 1 {host}", shell=True)
    return pickle.loads(blob)
