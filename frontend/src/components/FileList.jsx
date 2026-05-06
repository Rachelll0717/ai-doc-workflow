import React from 'react';
import { FileText, Trash2, Loader2, CheckCircle, XCircle, Eye } from 'lucide-react';
import { styles } from './styles';

export default function FileList({ files, loading, batchProgress, batchResults, onRemove, onClear, onPreview, onPreviewResult, formatFileSize }) {
  if (files.length === 0) return null;

  return (
    <div style={styles.fileListContainer}>
      <div style={styles.fileListHeader}>
        <span>已选择 {files.length} 个文件</span>
        {!loading && (
          <button onClick={onClear} style={styles.clearBtn}>
            <Trash2 size={14} /> 清空全部
          </button>
        )}
      </div>
      <div style={styles.fileList}>
        {files.map((file, index) => {
          const result = batchResults[file.name];
          const isSuccess = result?.status === "success";
          const downloadUrl = result?.data?.download_url;
          
          return (
            <div key={index} style={styles.fileListItem}>
              <div style={styles.fileItemInfo}>
                <FileText size={16} color="#6b7280" />
                <div>
                  <div style={styles.fileItemName}>{file.name}</div>
                  <div style={styles.fileItemSize}>{formatFileSize(file.size)}</div>
                </div>
              </div>
              <div style={styles.fileItemStatus}>
                {/* 预览翻译结果按钮 - 翻译成功后显示 */}
                {isSuccess && downloadUrl && (
                  <button onClick={() => onPreviewResult(downloadUrl)} style={styles.previewBtn} title="预览翻译结果">
                    <Eye size={14} />
                  </button>
                )}
                {batchProgress[file.name] === "processing" && <Loader2 size={16} style={styles.spinning} color="#3b82f6" />}
                {batchProgress[file.name] === "success" && <CheckCircle size={16} color="#10b981" />}
                {batchProgress[file.name] === "error" && <XCircle size={16} color="#ef4444" />}
                {!loading && !batchProgress[file.name] && (
                  <button onClick={() => onRemove(index)} style={styles.removeBtn}>
                    <XCircle size={16} color="#9ca3af" />
                  </button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}