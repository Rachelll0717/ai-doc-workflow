import React from 'react';
import { Upload } from 'lucide-react';
import { styles } from './styles';

export default function FileUpload({ onFileSelect, onDrag, dragActive, mode, loading }) {
  const handleDragEnter = (e) => {
    e.preventDefault();
    e.stopPropagation();
    onDrag(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    e.stopPropagation();
    onDrag(false);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    e.stopPropagation();
    onDrag(true);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    onDrag(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      const validTypes = mode === 'image' 
        ? ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp']
        : ['.docx', '.txt', '.xlsx', '.xls', '.pdf', '.pptx'];
      
      const files = Array.from(e.dataTransfer.files).filter(file => {
        const ext = '.' + file.name.split('.').pop().toLowerCase();
        return validTypes.includes(ext);
      });
      
      if (files.length > 0) {
        const fakeEvent = { target: { files } };
        onFileSelect(fakeEvent);
      }
    }
  };

  return (
    <div 
      style={{ ...styles.uploadArea, ...(dragActive ? styles.uploadAreaDragActive : {}) }}
      onDragEnter={handleDragEnter}
      onDragLeave={handleDragLeave}
      onDragOver={handleDragOver}
      onDrop={handleDrop}
    >
      <input
        type="file"
        id="file-input"
        style={styles.hiddenInput}
        onChange={onFileSelect}
        disabled={loading}
        multiple
        accept={mode === "image" ? ".jpg,.jpeg,.png,.bmp,.gif,.webp" : ".docx,.txt,.xlsx,.xls,.pdf,.pptx"}
      />
      <label htmlFor="file-input" style={styles.uploadLabel}>
        <Upload size={48} color="#9ca3af" />
        <p style={styles.uploadText}>点击或拖拽文件到此处上传</p>
        <p style={styles.uploadHint}>
          {mode === "image" 
            ? "支持 .jpg、.png、.jpeg 等格式，可批量上传" 
            : "支持 .docx、.txt、.xlsx、.pdf、.pptx 格式，可批量上传"}
        </p>
      </label>
    </div>
  );
}