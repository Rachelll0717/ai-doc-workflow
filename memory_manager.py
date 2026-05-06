"""
翻译记忆库模块
使用 SQLite 存储已翻译的句子对
"""

import sqlite3
import hashlib
from datetime import datetime

class TranslationMemory:
    def __init__(self, db_path='translation_memory.db'):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS translation_memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_hash TEXT UNIQUE NOT NULL,
                source_text TEXT NOT NULL,
                target_lang TEXT NOT NULL,
                target_text TEXT NOT NULL,
                use_count INTEGER DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_source_hash 
            ON translation_memory (source_hash, target_lang)
        ''')
        conn.commit()
        conn.close()
        print("✅ 翻译记忆库已初始化")

    def _get_hash(self, text):
        """生成文本哈希"""
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    def get(self, text, target_lang):
        """从记忆库获取翻译"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        source_hash = self._get_hash(text)
        
        cursor.execute('''
            SELECT target_text FROM translation_memory 
            WHERE source_hash = ? AND target_lang = ?
        ''', (source_hash, target_lang))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            # 更新使用次数
            self._increment_use_count(source_hash, target_lang)
            print(f"📚 [记忆库命中] {text[:30]}...")
            return result[0]
        return None

    def save(self, source_text, target_lang, target_text):
        """保存翻译到记忆库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        source_hash = self._get_hash(source_text)
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO translation_memory 
            (source_hash, source_text, target_lang, target_text, use_count, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(source_hash, target_lang) 
            DO UPDATE SET 
                target_text = excluded.target_text,
                use_count = use_count + 1,
                updated_at = excluded.updated_at
        ''', (source_hash, source_text, target_lang, target_text, 1, now, now))
        
        conn.commit()
        conn.close()
        print(f"💾 [记忆库保存] {source_text[:30]}...")

    def _increment_use_count(self, source_hash, target_lang):
        """增加使用次数"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE translation_memory 
            SET use_count = use_count + 1
            WHERE source_hash = ? AND target_lang = ?
        ''', (source_hash, target_lang))
        conn.commit()
        conn.close()

    def get_stats(self):
        """获取记忆库统计"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM translation_memory')
        total = cursor.fetchone()[0]
        cursor.execute('SELECT SUM(use_count) FROM translation_memory')
        total_uses = cursor.fetchone()[0] or 0
        conn.close()
        return {"total_entries": total, "total_uses": total_uses}

# 全局记忆库实例
memory = TranslationMemory()