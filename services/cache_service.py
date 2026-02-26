import sqlite3
from pathlib import Path
from typing import Optional


class CacheService:

    def __init__(self, database_path: Path):
        self.database_path = database_path
        self._initialize_database()

    def _initialize_database(self)->None:
        with sqlite3.connect(self.database_path) as connection:
            connection.execute('''
                                CREATE TABLE IF NOT EXISTS file_cache(
                                 file_path text primary key,
                                 last_modified real
                                 file_hash text 
                               )
                               ''')
    
    def get_cached_entry(self, file_path:str)->Optional[tuple]:
        with sqlite3.connect(self.database_path) as connection:
            cursor = connection.execute(
                'select last_modified, file_hash from file_cache where file_path=?',
                (file_path,)
            )
            return cursor.fetchone()
        
    def update_cache(self, file_path: str, last_modified: float, file_hash: str):
        with sqlite3.connect(self.database_path) as connection:
            connection.execute('''
                INSERT OR REPLACE INTO file_cache (file_path, last_modified, file_hash) values(?, ?, ?)
            ''', (file_path, last_modified, file_hash))
    