// src/App.jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import Login from './components/Login';
import Navbar from './components/Navbar';
import FileUpload from './components/FileUpload';
import FileList from './components/FileList';
import ModeTabs from './components/ModeTabs';
import LanguageSelector from './components/LanguageSelector';
import TaskSelector from './components/TaskSelector';
import ChatBox from './components/ChatBox';
import Results from './components/Results';
import HistorySidebar from './components/HistorySidebar';
import FilePreview from './components/FilePreview';
import { translateAPI, authAPI } from './services/api';
import { formatFileSize, getFastApiUrl } from './utils/helpers';
import { useStyles } from './contexts/StyleContext';
import { useTranslation } from 'react-i18next';
// import { wsClient } from './services/websocket';

function App() {
  // 获取全局样式
  const styles = useStyles();
  const { t } = useTranslation();

  //添加进度条
  const [progress, setProgress] = useState(0);
  const [progressMessage, setProgressMessage] = useState('');

  // 认证状态
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [username, setUsername] = useState('');
  const [token, setToken] = useState('');
  const [history, setHistory] = useState([]);
  const [showHistory, setShowHistory] = useState(false);

  // 模式状态
  const [mode, setMode] = useState('translate');
  const [files, setFiles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [dragActive, setDragActive] = useState(false);
  const [targetLang, setTargetLang] = useState('zh-CN');
  const [showLangDropdown, setShowLangDropdown] = useState(false);
  const [selectedTasks, setSelectedTasks] = useState(['summarize', 'keywords', 'classify']);
  const [question, setQuestion] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [batchResults, setBatchResults] = useState({});
  const [batchProgress, setBatchProgress] = useState({});
  const [currentFileIndex, setCurrentFileIndex] = useState(0);
  const [previewFile, setPreviewFile] = useState(null);

  // 缓存分析结果
  const [cachedAnalysisResult, setCachedAnalysisResult] = useState(null);
  const [cachedFilename, setCachedFilename] = useState(null);


  // 预览处理函数
  const handlePreview = (file) => {
    setPreviewFile(file);
  };

  const handlePreviewResult = async (downloadUrl) => {
    if (!downloadUrl) return;
    try {
      let fullUrl = downloadUrl;
      if (downloadUrl.startsWith('/')) {
        const hostname = window.location.hostname;
        fullUrl = `http://${hostname}:8000${downloadUrl}`;
      }
      const response = await fetch(fullUrl);
      const blob = await response.blob();
      const filename = downloadUrl.split('/').pop();
      const previewFileObj = new File([blob], filename, { type: blob.type });
      setPreviewFile(previewFileObj);
    } catch (error) {
      console.error('预览失败:', error);
      setError('无法预览翻译结果');
    }
  };

  useEffect(() => {
    const savedToken = localStorage.getItem('token');
    const savedUsername = localStorage.getItem('username');
    if (savedToken && savedUsername) {
      setToken(savedToken);
      setUsername(savedUsername);
      setIsLoggedIn(true);
      fetchHistory(savedToken);
    }
  }, []);

  const fetchHistory = async (authToken) => {
    try {
      const res = await authAPI.getHistory(authToken);
      if (res.data.history) setHistory(res.data.history);
    } catch (err) { console.error(err); }
  };

  const handleLogin = (newToken, newUsername) => {
    setToken(newToken);
    setUsername(newUsername);
    setIsLoggedIn(true);
    localStorage.setItem('token', newToken);
    localStorage.setItem('username', newUsername);
    fetchHistory(newToken);
  };

  const handleLogout = () => {
    setIsLoggedIn(false);
    setToken('');
    setUsername('');
    setHistory([]);
    setFiles([]);
    setBatchResults({});
    setCachedAnalysisResult(null);
    setCachedFilename(null);
    localStorage.removeItem('token');
    localStorage.removeItem('username');
  };

  const handleFileSelect = (e) => {
    const selectedFiles = Array.from(e.target.files);
    const validTypes = mode === 'image'
      ? ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp']
      : ['.docx', '.txt', '.xlsx', '.xls', '.pdf', '.pptx'];

    const validFiles = selectedFiles.filter(file =>
      validTypes.includes('.' + file.name.split('.').pop().toLowerCase())
    );

    if (validFiles.length) {
      setFiles(prev => [...prev, ...validFiles]);
      setCachedAnalysisResult(null);
      setCachedFilename(null);
    } else setError(t('error.invalid_format'));
  };

  const removeFile = (index) => {
    const newFiles = [...files];
    const removed = newFiles.splice(index, 1)[0];
    setFiles(newFiles);
    const newResults = { ...batchResults };
    delete newResults[removed.name];
    setBatchResults(newResults);
    const newProgress = { ...batchProgress };
    delete newProgress[removed.name];
    setBatchProgress(newProgress);
    if (cachedFilename === removed.name) {
      setCachedAnalysisResult(null);
      setCachedFilename(null);
    }
  };

  const clearAllFiles = () => {
    setFiles([]);
    setBatchResults({});
    setBatchProgress({});
    setCurrentFileIndex(0);
    setCachedAnalysisResult(null);
    setCachedFilename(null);
  };

  const handleDownload = async (downloadUrl) => {
    if (!downloadUrl) return;
    try {
      let fullUrl = downloadUrl;
      if (downloadUrl.startsWith('/')) {
        const hostname = window.location.hostname;
        fullUrl = `http://${hostname}:8000${downloadUrl}`;
      }
      const response = await fetch(fullUrl);
      const blob = await response.blob();
      const filename = downloadUrl.split('/').pop();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('下载失败:', error);
      window.open(downloadUrl, '_blank');
    }
  };

  const handleExportPDF = async () => {
    if (!files.length) {
      setError(t('error.select_file'));
      return;
    }
    if (!cachedAnalysisResult) {
      setError(t('error.analyze_first'));
      return;
    }
    setLoading(true);
    const formData = new FormData();
    formData.append("file", files[0]);
    formData.append("tasks", selectedTasks.join(","));
    formData.append("target_lang", targetLang);
    formData.append("skip_analysis", "true");
    formData.append("cached_summarize", cachedAnalysisResult.summarize || "");
    formData.append("cached_keywords", JSON.stringify(cachedAnalysisResult.keywords || []));
    formData.append("cached_classify", JSON.stringify(cachedAnalysisResult.classify || {}));
    try {
      const res = await axios.post(
        getFastApiUrl('/export/pdf'),
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
            ...(token && { Authorization: `Bearer ${token}` })
          },
          timeout: 60000
        }
      );
      if (res.data && res.data.download_url) {
        handleDownload(res.data.download_url);
        alert(t('common.export_success'));
      } else {
        setError("生成失败：" + (res.data.error || "未知错误"));
      }
    } catch (err) {
      console.error("导出错误:", err);
      setError(t('error.export_failed'));
    } finally {
      setLoading(false);
    }
  };

const handleBatchProcess = async () => {
  if (!files.length) { setError(t('error.select_file')); return; }

  setLoading(true);
  setError('');
  setBatchResults({});
  setBatchProgress({});
  
  let successCount = 0, failCount = 0;  // ✅ 添加变量声明
  
  for (let i = 0; i < files.length; i++) {  // ✅ 循环处理所有文件
    const file = files[i];
    setCurrentFileIndex(i + 1);
    setBatchProgress(prev => ({ ...prev, [file.name]: 'processing' }));
    
    const formData = new FormData();
    formData.append('file', file);
    formData.append('target_lang', targetLang);
    if (mode === 'analyze') formData.append('tasks', selectedTasks.join(','));
    
    try {
      let res;
      if (mode === 'translate') res = await translateAPI.translateFile(formData, token);
      else if (mode === 'image') res = await translateAPI.translateImage(formData, token);
      else if (mode === 'analyze') {
        res = await translateAPI.analyzeFile(formData, token);
        if (res.data && res.data.status === 'success' && res.data.results) {
          setCachedAnalysisResult(res.data.results);
          setCachedFilename(file.name);
        }
      }
      else continue;
      
      if (res.data && res.data.status === 'success') {
        setBatchResults(prev => ({ ...prev, [file.name]: { status: 'success', data: res.data } }));
        setBatchProgress(prev => ({ ...prev, [file.name]: 'success' }));
        successCount++;
        if (token) fetchHistory(token);
        
        // ✅ 成功提示
        if (files.length === 1) {
          alert(`✅ 翻译成功！\n文件：${file.name}\n\n可在「处理结果」区域下载文件。`);
        }
      } else {
        throw new Error(res.data?.error || '处理失败');
      }
    } catch (err) {
      console.error(`处理失败: ${file.name}`, err);
      setBatchResults(prev => ({ ...prev, [file.name]: { status: 'error', error: err.message } }));
      setBatchProgress(prev => ({ ...prev, [file.name]: 'error' }));
      failCount++;
    }
  }
  
  setLoading(false);
  
  // ✅ 批量完成提示
  if (files.length > 1) {
    alert(`✅ 批量翻译完成！成功: ${successCount} 个，失败: ${failCount} 个`);
  }
};


  const handleChat = async () => {
    if (!files.length) { setError(t('error.upload_first')); return; }
    if (!question.trim()) { setError(t('error.question_empty')); return; }
    setLoading(true);
    const formData = new FormData();
    formData.append('file', files[0]);
    formData.append('question', question);
    try {
      const res = await translateAPI.chatWithDoc(formData, token);
      if (res.data && res.data.status === 'success') {
        setChatHistory([...chatHistory, { question, answer: res.data.answer, timestamp: new Date() }]);
        setQuestion('');
      } else setError('问答失败：' + (res.data.error || '未知错误'));
    } catch (err) { setError(t('error.chat_failed')); }
    finally { setLoading(false); }
  };

  const handleAction = () => {
    if (mode === 'chat') {
      if (!question.trim()) setError(t('error.question_empty'));
      else if (!files.length) setError(t('error.upload_first'));
      else handleChat();
    } else {
      if (!files.length) setError(t('error.select_file'));
      else handleBatchProcess();
    }
  };

  if (!isLoggedIn) return <Login onLogin={handleLogin} />;

  // 获取按钮文字
  const getButtonText = () => {
    if (loading) return `${t('common.processing')}... (${currentFileIndex}/${files.length})`;
    if (mode === 'translate') return t('mode.translate');
    if (mode === 'analyze') return t('mode.analyze');
    if (mode === 'chat') return t('mode.chat');
    if (mode === 'image') return t('mode.image');
    return t('common.start');
  };

  return (
    <div style={styles.container}>
      <Navbar username={username} onLogout={handleLogout} onShowHistory={() => setShowHistory(true)} />
      <main style={styles.main}>
        <div style={styles.card}>
          <div style={styles.header}>
            <h1 style={styles.title}>{t('app.title')}</h1>
            <p style={styles.subtitle}>{t('app.subtitle')}</p>
          </div>

          <ModeTabs mode={mode} setMode={setMode} setFiles={setFiles} setBatchResults={setBatchResults} />

          {(mode === 'translate' || mode === 'analyze' || mode === 'image') && (
            <LanguageSelector
              targetLang={targetLang}
              setTargetLang={setTargetLang}
              showLangDropdown={showLangDropdown}
              setShowLangDropdown={setShowLangDropdown}
              loading={loading}
            />
          )}

          {mode === 'analyze' && <TaskSelector selectedTasks={selectedTasks} setSelectedTasks={setSelectedTasks} />}

          <FileUpload
            onFileSelect={handleFileSelect}
            onDrag={setDragActive}
            dragActive={dragActive}
            mode={mode}
            loading={loading}
          />

          {files.length > 0 && (
            <FileList
              files={files}
              loading={loading}
              batchProgress={batchProgress}
              batchResults={batchResults}
              onRemove={removeFile}
              onClear={clearAllFiles}
              onPreview={handlePreview}
              onPreviewResult={handlePreviewResult}
              formatFileSize={formatFileSize}
            />
          )}

          {error && <div style={styles.errorAlert}><span>{error}</span></div>}

          {mode === 'chat' && <ChatBox question={question} setQuestion={setQuestion} loading={loading} />}

          <button
            onClick={handleAction}
            disabled={loading || (mode === 'chat' && !question.trim())}
            style={{ ...styles.actionBtn, ...((loading || (mode === 'chat' && !question.trim())) ? styles.actionBtnDisabled : {}) }}
          >
            {getButtonText()}
          </button>
          {/* 👇 进度条 - 添加在这里 */}
          {progress > 0 && progress < 100 && (
            <div style={styles.progressContainer}>
              <div style={styles.progressBar}>
                <div style={{ ...styles.progressFill, width: `${progress}%` }} />
              </div>
              <p style={styles.progressText}>{progressMessage} ({Math.round(progress)}%)</p>
            </div>
          )}
          {loading && files.length > 1 && (
            <div style={styles.progressContainer}>
              <div style={styles.progressBar}>
                <div style={{ ...styles.progressFill, width: `${(currentFileIndex / files.length) * 100}%` }} />
              </div>
              <p style={styles.progressText}>{t('common.progress')} {currentFileIndex}/{files.length}</p>
            </div>
          )}

          {mode === 'chat' && chatHistory.length > 0 && (
            <div style={styles.chatHistory}>
              <h3 style={styles.sectionTitle}>{t('chat.history')}</h3>
              {chatHistory.map((item, idx) => (
                <div key={idx} style={styles.chatItem}>
                  <div style={styles.questionBubble}><strong>{t('chat.you')}：</strong> {item.question}</div>
                  <div style={styles.answerBubble}><strong>{t('chat.assistant')}：</strong> {item.answer}</div>
                </div>
              ))}
            </div>
          )}

          <Results
            batchResults={batchResults}
            mode={mode}
            loading={loading}
            onDownload={handleDownload}
            onExportPDF={handleExportPDF}
          />
        </div>
      </main>

      {showHistory && (
        <HistorySidebar history={history} onClose={() => setShowHistory(false)} onDownload={handleDownload} />
      )}
      {previewFile && (
        <FilePreview file={previewFile} onClose={() => setPreviewFile(null)} />
      )}

      <footer style={styles.footer}>
        <p>{t('footer.text')} | {t('footer.logged_in')}: {username}</p>
      </footer>
    </div>
  );
}

export default App;