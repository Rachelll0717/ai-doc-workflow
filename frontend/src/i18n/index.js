// src/i18n/index.js
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

const resources = {
  'zh-CN': {
    translation: {
      'app.title': 'AI 智能文档助手',
      'app.subtitle': '支持翻译、摘要、关键词提取、文档问答、图片OCR、批量处理',
      'mode.translate': '翻译模式',
      'mode.analyze': '智能分析',
      'mode.chat': '文档问答',
      'mode.image': '图片翻译',
      'common.start': '开始',
      'common.processing': '处理中',
      'common.success': '成功',
      'common.failed': '失败',
      'common.complete': '处理完成',
      'common.progress': '正在处理第',
      'common.export_success': '报告生成成功',
      'error.select_file': '请选择文件',
      'error.invalid_format': '没有有效的文件格式',
      'error.analyze_first': '请先进行智能分析，再导出报告',
      'error.export_failed': '导出失败，请稍后重试',
      'error.upload_first': '请先上传文档',
      'error.question_empty': '请输入问题',
      'error.chat_failed': '问答失败，请稍后重试',
      'chat.history': '💬 对话历史',
      'chat.you': '你',
      'chat.assistant': '助手',
      'footer.text': '支持翻译、摘要、关键词、问答、图片OCR、批量处理',
      'footer.logged_in': '已登录'
    }
  },
  'en-US': {
    translation: {
      'app.title': 'AI Smart Document Assistant',
      'app.subtitle': 'Support Translate, Summary, Keywords, Q&A, Image OCR, Batch Processing',
      'mode.translate': 'Translate',
      'mode.analyze': 'Analysis',
      'mode.chat': 'Chat',
      'mode.image': 'Image OCR',
      'common.start': 'Start',
      'common.processing': 'Processing',
      'common.success': 'Success',
      'common.failed': 'Failed',
      'common.complete': 'Complete',
      'common.progress': 'Processing',
      'common.export_success': 'Report generated successfully',
      'error.select_file': 'Please select a file',
      'error.invalid_format': 'No valid file format',
      'error.analyze_first': 'Please analyze first',
      'error.export_failed': 'Export failed',
      'error.upload_first': 'Please upload a document first',
      'error.question_empty': 'Please enter a question',
      'error.chat_failed': 'Chat failed',
      'chat.history': '💬 Chat History',
      'chat.you': 'You',
      'chat.assistant': 'Assistant',
      'footer.text': 'Support Translate, Summary, Keywords, Q&A, Image OCR, Batch',
      'footer.logged_in': 'Logged in'
    }
  }
};

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: 'zh-CN',
    interpolation: {
      escapeValue: false,
    },
  });

export default i18n;