import React from 'react';
import { Download, CheckCircle, Sparkles, XCircle, FileText } from 'lucide-react';
import { styles } from './styles';

export default function Results({ batchResults, mode, loading, onDownload, onExportPDF }) {
  if (Object.keys(batchResults).length === 0 || loading) return null;

  // 获取分析结果
  const getAnalysisResult = () => {
    for (const [filename, result] of Object.entries(batchResults)) {
      if (result.status === "success" && mode === "analyze" && result.data?.results) {
        return result.data.results;
      }
    }
    return null;
  };

  const analysisResult = getAnalysisResult();

  return (
    <div style={styles.batchResultsContainer}>
      <div style={styles.resultsHeader}>
        <h3 style={styles.sectionTitle}>处理结果</h3>
        {mode === "analyze" && analysisResult && (
          <button onClick={onExportPDF} style={styles.exportBtn}>
            <FileText size={14} /> 导出 PDF 报告
          </button>
        )}
      </div>
      
      {Object.entries(batchResults).map(([filename, result]) => (
        <div key={filename} style={styles.batchResultItem}>
          <div style={styles.batchResultInfo}>
            <span style={styles.batchResultName}>{filename}</span>
            {result.status === "success" ? (
              <span style={styles.successBadge}>✓ 成功</span>
            ) : (
              <span style={styles.errorBadge}>✗ 失败</span>
            )}
          </div>
          {result.status === "success" && mode === "translate" && result.data?.download_url && (
            <button onClick={() => onDownload(result.data.download_url)} style={styles.downloadResultBtn}>
              <Download size={14} /> 下载文件
            </button>
          )}
          {result.status === "success" && mode === "analyze" && result.data?.results?.summarize && (
            <div style={styles.batchResultText}>
              <div><strong>摘要：</strong> {result.data.results.summarize.substring(0, 200)}...</div>
              {result.data.results.keywords && (
                <div style={{ marginTop: 8 }}><strong>关键词：</strong> {result.data.results.keywords.join(", ")}</div>
              )}
            </div>
          )}
          {result.status === "error" && (
            <div style={styles.batchResultError}>{result.error}</div>
          )}
        </div>
      ))}
    </div>
  );
}