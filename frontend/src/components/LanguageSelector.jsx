import React from 'react';
import { Globe } from 'lucide-react';
import { LANGUAGES } from '../constants/languages';
import { styles } from './styles';

export default function LanguageSelector({ targetLang, setTargetLang, showLangDropdown, setShowLangDropdown, loading }) {
  const getSelectedLanguage = () => {
    const lang = LANGUAGES.find(l => l.code === targetLang);
    return lang || LANGUAGES[0];
  };

  return (
    <div style={styles.languageSection}>
      <label style={styles.languageLabel}>
        <Globe size={16} /> 目标语言：
      </label>
      <div style={styles.languageSelector}>
        <button
          style={styles.languageButton}
          onClick={() => setShowLangDropdown(!showLangDropdown)}
          disabled={loading}
        >
          <span>{getSelectedLanguage().flag}</span>
          <span>{getSelectedLanguage().name}</span>
          <span style={styles.dropdownArrow}>▼</span>
        </button>
        {showLangDropdown && !loading && (
          <div style={styles.languageDropdown}>
            {LANGUAGES.map((lang) => (
              <button
                key={lang.code}
                style={{ ...styles.languageOption, ...(targetLang === lang.code ? styles.languageOptionActive : {}) }}
                onClick={() => { setTargetLang(lang.code); setShowLangDropdown(false); }}
              >
                <span>{lang.flag}</span>
                <span>{lang.name}</span>
                <span style={styles.langCode}>{lang.code}</span>
              </button>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}