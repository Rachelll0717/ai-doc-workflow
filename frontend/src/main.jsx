import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import './i18n'; // 添加这行
import { ThemeProvider } from './contexts/ThemeContext';
import { StyleProvider } from './contexts/StyleContext'

createRoot(document.getElementById('root')).render(
  <StrictMode>
      <ThemeProvider>
         <StyleProvider>
             <App />
         </StyleProvider>
      </ThemeProvider>
  </StrictMode>,
)
