// src/components/LanguageSwitcher.jsx
import React from 'react';
import { useTranslation } from 'react-i18next';
import { Globe } from 'lucide-react';
import { useStyles } from '../contexts/StyleContext';

export default function LanguageSwitcher() {
  const { i18n } = useTranslation();
  const styles = useStyles();
  
  const toggleLanguage = () => {
    const newLang = i18n.language === 'zh-CN' ? 'en-US' : 'zh-CN';
    i18n.changeLanguage(newLang);
    localStorage.setItem('language', newLang);
  };
  
  return (
    <button onClick={toggleLanguage} style={styles.langBtn}>
      <Globe size={16} />
      <span>{i18n.language === 'zh-CN' ? 'EN' : '中文'}</span>
    </button>
  );
}