export const styles = {
  // 登录页面样式
  loginContainer: {
    minHeight: '100vh',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
  },
  loginCard: {
    width: '400px',
    padding: '40px',
    backgroundColor: 'white',
    borderRadius: '20px',
    boxShadow: '0 20px 40px rgba(0,0,0,0.2)',
    textAlign: 'center',
  },
  loginLogo: { marginBottom: '30px' },
  loginTitle: { fontSize: '24px', fontWeight: 'bold', color: '#1f2937', marginTop: '12px' },
  loginSubtitle: { fontSize: '14px', color: '#6b7280', marginTop: '4px' },
  loginTabs: { display: 'flex', gap: '12px', marginBottom: '24px', backgroundColor: '#f3f4f6', borderRadius: '12px', padding: '4px' },
  loginTab: { flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px', padding: '10px', backgroundColor: 'transparent', border: 'none', borderRadius: '8px', fontSize: '14px', cursor: 'pointer', color: '#6b7280' },
  loginTabActive: { backgroundColor: 'white', color: '#3b82f6', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' },
  loginForm: { display: 'flex', flexDirection: 'column', gap: '16px' },
  loginInput: { padding: '12px 16px', border: '1px solid #e5e7eb', borderRadius: '10px', fontSize: '14px', outline: 'none' },
  loginError: { color: '#ef4444', fontSize: '13px', textAlign: 'center' },
  loginBtn: { padding: '12px', backgroundColor: '#3b82f6', color: 'white', border: 'none', borderRadius: '10px', fontSize: '16px', fontWeight: '500', cursor: 'pointer' },
  
  // 主界面样式
  container: { minHeight: '100vh', display: 'flex', flexDirection: 'column', backgroundColor: '#f9fafb' },
  nav: { backgroundColor: 'white', boxShadow: '0 1px 3px rgba(0,0,0,0.1)', padding: '12px 0', position: 'sticky', top: 0, zIndex: 100 },
  navContent: { maxWidth: '900px', margin: '0 auto', padding: '0 24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' },
  logo: { display: 'flex', alignItems: 'center', gap: '10px' },
  logoText: { fontSize: '18px', fontWeight: 'bold', color: '#1f2937' },
  navRight: { display: 'flex', alignItems: 'center', gap: '16px' },
  navBtn: { display: 'flex', alignItems: 'center', gap: '6px', padding: '6px 12px', backgroundColor: '#f3f4f6', border: 'none', borderRadius: '8px', fontSize: '13px', cursor: 'pointer', color: '#374151' },
  userInfo: { display: 'flex', alignItems: 'center', gap: '8px' },
  username: { fontSize: '13px', color: '#6b7280' },
  logoutBtn: { display: 'flex', alignItems: 'center', gap: '4px', padding: '4px 8px', backgroundColor: '#fee2e2', border: 'none', borderRadius: '6px', fontSize: '12px', cursor: 'pointer', color: '#ef4444' },
  main: { flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '48px 24px' },
  card: { maxWidth: '750px', width: '100%', backgroundColor: 'white', borderRadius: '20px', boxShadow: '0 10px 40px rgba(0,0,0,0.1)', padding: '40px' },
  header: { textAlign: 'center', marginBottom: '32px' },
  title: { fontSize: '28px', fontWeight: 'bold', background: 'linear-gradient(135deg, #3b82f6, #8b5cf6)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', marginBottom: '8px' },
  subtitle: { color: '#6b7280', fontSize: '14px' },
  modeTabs: { display: 'flex', gap: '8px', marginBottom: '24px', backgroundColor: '#f3f4f6', borderRadius: '12px', padding: '4px' },
  modeTab: { flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '6px', padding: '10px', backgroundColor: 'transparent', border: 'none', borderRadius: '8px', fontSize: '13px', cursor: 'pointer', color: '#6b7280' },
  modeTabActive: { backgroundColor: 'white', color: '#3b82f6', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' },
  languageSection: { marginBottom: '20px' },
  languageLabel: { display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', fontWeight: '500', color: '#374151', marginBottom: '8px' },
  languageSelector: { position: 'relative' },
  languageButton: { width: '100%', padding: '10px 14px', backgroundColor: '#f9fafb', border: '1px solid #e5e7eb', borderRadius: '10px', fontSize: '13px', display: 'flex', alignItems: 'center', gap: '10px', cursor: 'pointer' },
  dropdownArrow: { marginLeft: 'auto', fontSize: '10px', color: '#9ca3af' },
  languageDropdown: { position: 'absolute', top: '100%', left: 0, right: 0, marginTop: '4px', backgroundColor: 'white', border: '1px solid #e5e7eb', borderRadius: '10px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)', zIndex: 10, maxHeight: '250px', overflowY: 'auto' },
  languageOption: { width: '100%', padding: '8px 14px', display: 'flex', alignItems: 'center', gap: '10px', border: 'none', backgroundColor: 'transparent', cursor: 'pointer', textAlign: 'left' },
  languageOptionActive: { backgroundColor: '#eff6ff', color: '#3b82f6' },
  langCode: { marginLeft: 'auto', fontSize: '11px', color: '#9ca3af' },
  tasksSection: { marginBottom: '20px' },
  tasksLabel: { display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', fontWeight: '500', color: '#374151', marginBottom: '10px' },
  tasksGrid: { display: 'flex', flexWrap: 'wrap', gap: '8px' },
  taskBtn: { display: 'flex', alignItems: 'center', gap: '6px', padding: '6px 14px', backgroundColor: '#f3f4f6', border: '1px solid #e5e7eb', borderRadius: '20px', fontSize: '12px', cursor: 'pointer' },
  taskBtnActive: { backgroundColor: '#3b82f6', borderColor: '#3b82f6', color: 'white' },
  uploadArea: { border: '2px dashed #d1d5db', borderRadius: '16px', padding: '40px 24px', textAlign: 'center', cursor: 'pointer', marginBottom: '20px' },
  uploadAreaDragActive: { border: '2px dashed #3b82f6', backgroundColor: '#eff6ff' },
  hiddenInput: { display: 'none' },
  uploadLabel: { cursor: 'pointer', display: 'block' },
  uploadText: { marginTop: '16px', fontSize: '15px', color: '#374151' },
  uploadHint: { marginTop: '8px', fontSize: '12px', color: '#9ca3af' },
  fileListContainer: { marginTop: '16px', border: '1px solid #e5e7eb', borderRadius: '12px', overflow: 'hidden' },
  fileListHeader: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '10px 14px', backgroundColor: '#f9fafb', borderBottom: '1px solid #e5e7eb', fontSize: '13px' },
  clearBtn: { display: 'flex', alignItems: 'center', gap: '4px', padding: '4px 8px', backgroundColor: '#fee2e2', color: '#ef4444', border: 'none', borderRadius: '6px', fontSize: '11px', cursor: 'pointer' },
  fileList: { maxHeight: '200px', overflowY: 'auto' },
  fileListItem: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '8px 14px', borderBottom: '1px solid #f3f4f6' },
  fileItemInfo: { display: 'flex', alignItems: 'center', gap: '10px' },
  fileItemName: { fontSize: '13px', color: '#374151', maxWidth: '250px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' },
  fileItemSize: { fontSize: '11px', color: '#9ca3af' },
  fileItemStatus: { display: 'flex', alignItems: 'center' },
  removeBtn: { background: 'none', border: 'none', cursor: 'pointer', padding: '4px' },
  errorAlert: { backgroundColor: '#fef2f2', color: '#dc2626', padding: '12px 16px', borderRadius: '10px', marginBottom: '20px', display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px' },
  questionInput: { marginTop: '16px' },
  questionField: { width: '100%', padding: '12px 14px', border: '1px solid #e5e7eb', borderRadius: '10px', fontSize: '13px', outline: 'none' },
  actionBtn: { width: '100%', padding: '12px', backgroundColor: '#3b82f6', color: 'white', border: 'none', borderRadius: '10px', fontSize: '14px', fontWeight: '500', cursor: 'pointer', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px' },
  actionBtnDisabled: { backgroundColor: '#9ca3af', cursor: 'not-allowed' },
  spinning: { animation: 'spin 1s linear infinite' },
  progressContainer: { marginTop: '16px' },
  progressBar: { height: '4px', backgroundColor: '#e5e7eb', borderRadius: '2px', overflow: 'hidden' },
  progressFill: { height: '100%', backgroundColor: '#3b82f6', transition: 'width 0.3s ease' },
  progressText: { textAlign: 'center', fontSize: '11px', color: '#6b7280', marginTop: '8px' },
  chatHistory: { marginTop: '24px' },
  sectionTitle: { fontSize: '15px', fontWeight: '600', marginBottom: '12px', color: '#374151' },
  chatItem: { marginBottom: '12px' },
  questionBubble: { padding: '10px 14px', backgroundColor: '#f3f4f6', borderRadius: '12px', marginBottom: '6px', fontSize: '13px' },
  answerBubble: { padding: '12px 14px', backgroundColor: '#eff6ff', borderRadius: '12px', fontSize: '13px', lineHeight: '1.5' },
  batchResultsContainer: { marginTop: '24px' },
  batchResultItem: { padding: '12px', backgroundColor: '#f9fafb', borderRadius: '10px', marginBottom: '8px' },
  batchResultInfo: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' },
  batchResultName: { fontSize: '13px', color: '#374151', wordBreak: 'break-all' },
  batchResultText: { fontSize: '12px', color: '#4b5563', marginTop: '6px', padding: '8px', backgroundColor: '#f3f4f6', borderRadius: '6px' },
  batchResultError: { fontSize: '11px', color: '#ef4444', marginTop: '4px' },
  successBadge: { fontSize: '11px', color: '#10b981', backgroundColor: '#e8f5e9', padding: '2px 8px', borderRadius: '20px' },
  errorBadge: { fontSize: '11px', color: '#ef4444', backgroundColor: '#ffebee', padding: '2px 8px', borderRadius: '20px' },
  downloadResultBtn: { display: 'inline-flex', alignItems: 'center', gap: '4px', padding: '4px 10px', backgroundColor: '#10b981', color: 'white', border: 'none', borderRadius: '6px', fontSize: '11px', cursor: 'pointer', marginTop: '6px' },
  historySidebar: { position: 'fixed', top: 0, right: 0, width: '320px', height: '100vh', backgroundColor: 'white', boxShadow: '-2px 0 10px rgba(0,0,0,0.1)', zIndex: 200, display: 'flex', flexDirection: 'column' },
  historyHeader: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '16px 20px', borderBottom: '1px solid #e5e7eb' },
  closeHistoryBtn: { background: 'none', border: 'none', cursor: 'pointer', padding: '4px' },
  historyList: { flex: 1, overflowY: 'auto', padding: '12px' },
  historyEmpty: { textAlign: 'center', color: '#9ca3af', padding: '40px' },
  historyItem: { display: 'flex', alignItems: 'center', gap: '10px', padding: '10px', borderBottom: '1px solid #f3f4f6' },
  historyItemContent: { flex: 1 },
  historyItemName: { fontSize: '12px', color: '#374151', fontWeight: '500' },
  historyItemMeta: { display: 'flex', gap: '10px', fontSize: '10px', color: '#9ca3af', marginTop: '4px' },
  historyDownloadBtn: { background: 'none', border: 'none', cursor: 'pointer', padding: '4px', color: '#3b82f6' },
  footer: { textAlign: 'center', padding: '20px', color: '#9ca3af', fontSize: '11px', backgroundColor: '#f9fafb' },
  resultsHeader: { display: 'flex',justifyContent: 'space-between',
  alignItems: 'center',
  marginBottom: '16px',
},
exportBtn: {
  display: 'flex',
  alignItems: 'center',
  gap: '6px',
  padding: '6px 12px',
  backgroundColor: '#8b5cf6',
  color: 'white',
  border: 'none',
  borderRadius: '8px',
  fontSize: '12px',
  cursor: 'pointer',
  transition: 'background-color 0.2s',
  '&:hover': {
    backgroundColor: '#7c3aed',
  },
},
previewBtn: {
  background: 'none',
  border: 'none',
  cursor: 'pointer',
  padding: '4px',
  color: '#3b82f6',
  marginRight: '8px',
  borderRadius: '4px',
  transition: 'all 0.2s',
  '&:hover': {
    backgroundColor: '#eff6ff',
  },
},
langBtn: {
  display: 'flex',
  alignItems: 'center',
  gap: '6px',
  padding: '6px 12px',
  backgroundColor: '#f3f4f6',
  border: 'none',
  borderRadius: '8px',
  fontSize: '12px',
  cursor: 'pointer',
  color: '#374151',
},
darkModeBtn: {
  background: 'none',
  border: 'none',
  cursor: 'pointer',
  fontSize: '18px',
  padding: '6px',
  borderRadius: '50%',
  width: '32px',
  height: '32px',
  display: 'flex',
  alignItems: 'center',
  justifyContent: 'center',
  backgroundColor: '#f3f4f6',
},
};

// 在 styles.js 末尾添加

// 响应式断点
export const responsiveStyles = {
  // 平板 (768px - 1024px)
  '@media (max-width: 1024px)': {
    navContent: {
      maxWidth: '95%',
      padding: '0 16px',
    },
    card: {
      maxWidth: '95%',
      padding: '30px',
    },
    title: {
      fontSize: '26px',
    },
  },
  
  // 手机 (小于 768px)
  '@media (max-width: 768px)': {
    nav: {
      padding: '10px 0',
    },
    navContent: {
      flexDirection: 'column',
      gap: '10px',
      textAlign: 'center',
    },
    navRight: {
      flexWrap: 'wrap',
      justifyContent: 'center',
    },
    main: {
      padding: '20px 12px',
    },
    card: {
      padding: '20px',
      borderRadius: '16px',
    },
    header: {
      marginBottom: '24px',
    },
    title: {
      fontSize: '22px',
    },
    subtitle: {
      fontSize: '12px',
    },
    modeTabs: {
      flexWrap: 'wrap',
      gap: '8px',
    },
    modeTab: {
      minWidth: '70px',
      padding: '8px 12px',
      fontSize: '11px',
    },
    languageSection: {
      marginBottom: '16px',
    },
    languageButton: {
      padding: '8px 12px',
      fontSize: '12px',
    },
    tasksGrid: {
      gap: '6px',
    },
    taskBtn: {
      padding: '5px 10px',
      fontSize: '11px',
    },
    uploadArea: {
      padding: '30px 16px',
    },
    uploadText: {
      fontSize: '14px',
    },
    uploadHint: {
      fontSize: '10px',
    },
    fileListHeader: {
      fontSize: '12px',
      padding: '8px 12px',
    },
    fileListItem: {
      padding: '6px 12px',
    },
    fileItemName: {
      fontSize: '11px',
      maxWidth: '150px',
    },
    fileItemSize: {
      fontSize: '9px',
    },
    actionBtn: {
      padding: '10px 16px',
      fontSize: '14px',
    },
    questionField: {
      padding: '10px 12px',
      fontSize: '12px',
    },
    questionBubble: {
      fontSize: '12px',
    },
    answerBubble: {
      fontSize: '12px',
    },
    batchResultName: {
      fontSize: '11px',
    },
    downloadResultBtn: {
      padding: '3px 8px',
      fontSize: '10px',
    },
    footer: {
      fontSize: '10px',
      padding: '16px',
    },
  },
  
  // 小手机 (小于 480px)
  '@media (max-width: 480px)': {
    card: {
      padding: '16px',
    },
    title: {
      fontSize: '18px',
    },
    modeTab: {
      minWidth: '60px',
      padding: '6px 8px',
      fontSize: '10px',
    },
    fileItemName: {
      maxWidth: '100px',
    },
    batchResultName: {
      fontSize: '10px',
    },
  },
};

// 暗色模式下的响应式样式
export const darkResponsiveStyles = {
  '@media (max-width: 768px)': {
    card: {
      backgroundColor: '#1a1a2e',
    },
    nav: {
      backgroundColor: '#0f0f1a',
    },
  },
};