// src/contexts/StyleContext.jsx
import React, { createContext, useContext } from 'react';
import { useTheme } from './ThemeContext';
import { styles } from '../components/styles';
import { darkStyles } from '../components/darkStyles';

const StyleContext = createContext();

export function StyleProvider({ children }) {
  // ✅ useTheme 在这里被调用是安全的，因为 StyleProvider 一定在 ThemeProvider 内部
  const { isDark } = useTheme(); 
  const currentStyles = isDark ? { ...styles, ...darkStyles } : styles;
  
  return (
    <StyleContext.Provider value={currentStyles}>
      {children}
    </StyleContext.Provider>
  );
}

export function useStyles() {
  const context = useContext(StyleContext);
  if (!context) {
    throw new Error('useStyles must be used within a StyleProvider');
  }
  return context;
}