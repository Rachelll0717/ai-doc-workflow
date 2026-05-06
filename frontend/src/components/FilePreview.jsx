// src/components/FilePreview.jsx
import React, { useState, useEffect } from 'react';
import { Eye, X, FileText, Image, File, XCircle } from 'lucide-react';

export default function FilePreview({ file, onClose }) {
  const [previewUrl, setPreviewUrl] = useState(null);
  const [previewType, setPreviewType] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!file) return;
    
    const ext = file.name.split('.').pop().toLowerCase();
    setPreviewType(ext);
    
    // 图片直接预览
    if (['jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'].includes(ext)) {
      const url = URL.createObjectURL(file);
      setPreviewUrl(url);
      setLoading(false);
    }
    // 文本文件
    else if (ext === 'txt') {
      const reader = new FileReader();
      reader.onload = (e) => {
        setPreviewUrl(e.target.result);
        setLoading(false);
      };
      reader.readAsText(file);
      setLoading(false);
    }
    // PDF 使用浏览器原生预览
    else if (ext === 'pdf') {
      const url = URL.createObjectURL(file);
      setPreviewUrl(url);
      setLoading(false);
    }
    // Word/Excel 提示下载
    else {
      setLoading(false);
    }
  }, [file]);

  const getFileIcon = () => {
    const ext = file?.name.split('.').pop().toLowerCase();
    if (['jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'].includes(ext)) return <Image size={48} color="#3b82f6" />;
    if (ext === 'pdf') return <FileText size={48} color="#ef4444" />;
    if (ext === 'txt') return <FileText size={48} color="#10b981" />;
    return <File size={48} color="#6b7280" />;
  };

  return (
    <div style={styles.overlay}>
      <div style={styles.modal}>
        <div style={styles.header}>
          <h3 style={styles.title}>文件预览 - {file?.name}</h3>
          <button onClick={onClose} style={styles.closeBtn}>
            <X size={20} />
          </button>
        </div>
        
        <div style={styles.content}>
          {loading ? (
            <div style={styles.loading}>加载中...</div>
          ) : previewUrl && previewType === 'txt' ? (
            <pre style={styles.textPreview}>{previewUrl}</pre>
          ) : previewUrl && (previewType === 'pdf' || ['jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'].includes(previewType)) ? (
            previewType === 'pdf' ? (
              <iframe src={previewUrl} style={styles.pdfPreview} title="PDF预览" />
            ) : (
              <img src={previewUrl} alt="预览" style={styles.imagePreview} />
            )
          ) : (
            <div style={styles.placeholder}>
              {getFileIcon()}
              <p style={styles.placeholderText}>暂不支持预览此文件格式</p>
              <p style={styles.placeholderHint}>请下载后查看</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

const styles = {
  overlay: {
    position: 'fixed',
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    backgroundColor: 'rgba(0,0,0,0.5)',
    zIndex: 1000,
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
  },
  modal: {
    backgroundColor: 'white',
    borderRadius: '12px',
    width: '80%',
    maxWidth: '900px',
    height: '80%',
    display: 'flex',
    flexDirection: 'column',
    overflow: 'hidden',
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: '16px 20px',
    borderBottom: '1px solid #e5e7eb',
  },
  title: {
    fontSize: '16px',
    fontWeight: '600',
    color: '#1f2937',
  },
  closeBtn: {
    background: 'none',
    border: 'none',
    cursor: 'pointer',
    padding: '4px',
  },
  content: {
    flex: 1,
    overflow: 'auto',
    padding: '20px',
  },
  textPreview: {
    fontFamily: 'monospace',
    fontSize: '12px',
    whiteSpace: 'pre-wrap',
    wordBreak: 'break-all',
    backgroundColor: '#f9fafb',
    padding: '16px',
    borderRadius: '8px',
    margin: 0,
  },
  pdfPreview: {
    width: '100%',
    height: '100%',
    border: 'none',
  },
  imagePreview: {
    maxWidth: '100%',
    maxHeight: '100%',
    objectFit: 'contain',
  },
  placeholder: {
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    justifyContent: 'center',
    height: '100%',
    gap: '16px',
  },
  placeholderText: {
    fontSize: '14px',
    color: '#6b7280',
  },
  placeholderHint: {
    fontSize: '12px',
    color: '#9ca3af',
  },
  loading: {
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    height: '100%',
    color: '#6b7280',
  },
};