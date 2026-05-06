import React from 'react';
import { History, X, File, Download } from 'lucide-react';
import { formatDate } from '../utils/helpers';
import { styles } from './styles';

export default function HistorySidebar({ history, onClose, onDownload }) {
  return (
    <div style={styles.historySidebar}>
      <div style={styles.historyHeader}>
        <h3><History size={18} /> 翻译历史</h3>
        <button onClick={onClose} style={styles.closeHistoryBtn}>
          <X size={18} />
        </button>
      </div>
      <div style={styles.historyList}>
        {history.length === 0 ? (
          <p style={styles.historyEmpty}>暂无翻译历史</p>
        ) : (
          history.map((item) => (
            <div key={item.id} style={styles.historyItem}>
              <File size={14} color="#6b7280" />
              <div style={styles.historyItemContent}>
                <div style={styles.historyItemName}>{item.filename}</div>
                <div style={styles.historyItemMeta}>
                  <span>{formatDate(item.created_at)}</span>
                  <span>{item.target_lang}</span>
                </div>
              </div>
              {item.download_url && (
                <button onClick={() => onDownload(item.download_url)} style={styles.historyDownloadBtn}>
                  <Download size={14} />
                </button>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}