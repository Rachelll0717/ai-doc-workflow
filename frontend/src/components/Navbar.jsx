// src/components/Navbar.jsx
import React from 'react';
import { Brain, History, LogOut } from 'lucide-react';
import { useStyles } from '../contexts/StyleContext';
import { useTheme } from '../contexts/ThemeContext';
import LanguageSwitcher from './LanguageSwitcher';

export default function Navbar({ username, onLogout, onShowHistory }) {
  const styles = useStyles();  // ✅ 必须在 StyleProvider 内部
  const { isDark, toggleDark } = useTheme();  // ✅ 必须在 ThemeProvider 内部

  return (
    <nav style={styles.nav}>
      <div style={styles.navContent}>
        <div style={styles.logo}>
          <Brain size={28} color="#3b82f6" />
          <span style={styles.logoText}>AI 智能文档助手</span>
        </div>
        <div style={styles.navRight}>
          <button onClick={toggleDark} style={styles.darkModeBtn}>
            {isDark ? '☀️' : '🌙'}
          </button>
          <LanguageSwitcher />
          <button onClick={onShowHistory} style={styles.navBtn}>
            <History size={18} /> 历史记录
          </button>
          <div style={styles.userInfo}>
            <span style={styles.username}>{username}</span>
            <button onClick={onLogout} style={styles.logoutBtn}>
              <LogOut size={16} /> 退出
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
}