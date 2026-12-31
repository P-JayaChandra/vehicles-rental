"""Portable SQLite/MySQL backup command helpers."""
from pathlib import Path
import subprocess

def backup_sqlite(database_path,destination):
    source=Path(database_path); target=Path(destination); target.parent.mkdir(parents=True,exist_ok=True)
    if not source.exists(): raise FileNotFoundError(source)
    target.write_bytes(source.read_bytes()); return target

def mysql_dump_command(host,user,database,destination):
    return ["mysqldump","--host",host,"--user",user,"--result-file",str(destination),database]
