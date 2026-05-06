"""
翻译缓存管理模块 - 使用 SQLite
"""

import sqlite3
import hashlib
from datetime import datetime

class TranslationCache:
    def __init__(self, db_path='translation_cache.db'):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """初始化缓存表"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # 添加 UNIQUE 约束到 (source_hash, target_lang)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS translation_cache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_hash TEXT NOT NULL,
                source_text TEXT NOT NULL,
                target_lang TEXT NOT NULL,
                translated_text TEXT NOT NULL,
                hit_count INTEGER DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(source_hash, target_lang)
            )
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_cache_hash 
            ON translation_cache (source_hash, target_lang)
        ''')
        conn.commit()
        conn.close()
        print("✅ 翻译缓存表已初始化")

    def _get_hash(self, text):
        """生成文本哈希"""
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    def get(self, text, target_lang):
        """获取缓存翻译"""
        if not text:
            return None
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        source_hash = self._get_hash(text)
        
        cursor.execute('''
            SELECT translated_text FROM translation_cache 
            WHERE source_hash = ? AND target_lang = ?
        ''', (source_hash, target_lang))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            # 更新命中次数
            self._update_hit_count(source_hash, target_lang)
            print(f"✅ [缓存命中] {text[:30]}...")
            return result[0]
        return None

    def set(self, text, target_lang, translated_text):
        """保存缓存翻译 - 使用 INSERT OR REPLACE"""
        if not text:
            return
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        source_hash = self._get_hash(text)
        now = datetime.now().isoformat()
        
        # 使用 INSERT OR REPLACE（兼容旧版 SQLite）
        cursor.execute('''
            INSERT OR REPLACE INTO translation_cache 
            (source_hash, source_text, target_lang, translated_text, created_at, updated_at)
            VALUES (?, ?, ?, ?, COALESCE((SELECT created_at FROM translation_cache WHERE source_hash = ? AND target_lang = ?), ?), ?)
        ''', (source_hash, text[:500], target_lang, translated_text, 
              source_hash, target_lang, now, now))
        
        conn.commit()
        conn.close()
        print(f"💾 [缓存保存] {text[:30]}...")

    def _update_hit_count(self, source_hash, target_lang):
        """更新命中次数"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE translation_cache 
            SET hit_count = hit_count + 1
            WHERE source_hash = ? AND target_lang = ?
        ''', (source_hash, target_lang))
        conn.commit()
        conn.close()

    def get_stats(self):
        """获取缓存统计"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM translation_cache')
        total = cursor.fetchone()[0]
        cursor.execute('SELECT SUM(hit_count) FROM translation_cache')
        total_hits = cursor.fetchone()[0] or 0
        conn.close()
        return {"total_entries": total, "total_hits": total_hits}

    def clear_old(self, days=30):
        """清理旧缓存"""
        import time
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM translation_cache 
            WHERE julianday('now') - julianday(created_at) > ?
        ''', (days,))
        deleted = cursor.rowcount
        conn.commit()
        conn.close()
        print(f"🗑️ 已清理 {deleted} 条旧缓存")

# 全局实例
cache = TranslationCache()