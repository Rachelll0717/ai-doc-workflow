import React, { useState } from 'react';
import { Brain, LogIn, UserPlus } from 'lucide-react';
import { styles } from './styles';

export default function Login({ onLogin }) {
  const [showLogin, setShowLogin] = useState(true);
  const [loginUsername, setLoginUsername] = useState('');
  const [loginPassword, setLoginPassword] = useState('');
  const [registerUsername, setRegisterUsername] = useState('');
  const [registerPassword, setRegisterPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  // ✅ 动态获取 API 地址
  const getApiUrl = () => {
    const hostname = window.location.hostname;
    if (hostname === 'localhost' || hostname === '127.0.0.1') {
      return 'http://localhost:8000';
    }
    return `http://${hostname}:8000`;
  };

  const handleLogin = async () => {
    if (!loginUsername || !loginPassword) {
      setError('请输入用户名和密码');
      return;
    }
    setLoading(true);
    try {
      const apiUrl = getApiUrl();
      const url = `${apiUrl}/auth/login?username=${loginUsername}&password=${loginPassword}`;
      console.log('登录请求:', url);
      
      const res = await fetch(url, {
        method: 'POST',
      });
      const data = await res.json();
      console.log('登录响应:', data);
      
      if (data.token) {
        onLogin(data.token, data.username);
      } else {
        setError(data.error || '登录失败');
      }
    } catch (err) {
      console.error('登录错误:', err);
      setError('登录失败，请检查网络');
    } finally {
      setLoading(false);
    }
  };

  const handleRegister = async () => {
    if (!registerUsername || !registerPassword) {
      setError('请输入用户名和密码');
      return;
    }
    if (registerPassword.length < 4) {
      setError('密码至少4位');
      return;
    }
    setLoading(true);
    try {
      const apiUrl = getApiUrl();
      const url = `${apiUrl}/auth/register?username=${registerUsername}&password=${registerPassword}`;
      console.log('注册请求:', url);
      
      const res = await fetch(url, {
        method: 'POST',
      });
      const data = await res.json();
      console.log('注册响应:', data);
      
      if (data.status === 'success') {
        setError('');
        setShowLogin(true);
        alert('注册成功，请登录');
      } else {
        setError(data.error || '注册失败');
      }
    } catch (err) {
      console.error('注册错误:', err);
      setError('注册失败，请检查网络');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.loginContainer}>
      <div style={styles.loginCard}>
        <div style={styles.loginLogo}>
          <Brain size={48} color="#3b82f6" />
          <h1 style={styles.loginTitle}>AI 智能文档助手</h1>
          <p style={styles.loginSubtitle}>智能翻译 · 文档分析 · 图片OCR</p>
        </div>
        
        <div style={styles.loginTabs}>
          <button style={{ ...styles.loginTab, ...(showLogin ? styles.loginTabActive : {}) }} onClick={() => { setShowLogin(true); setError(''); }}>
            <LogIn size={16} /> 登录
          </button>
          <button style={{ ...styles.loginTab, ...(!showLogin ? styles.loginTabActive : {}) }} onClick={() => { setShowLogin(false); setError(''); }}>
            <UserPlus size={16} /> 注册
          </button>
        </div>
        
        {showLogin ? (
          <div style={styles.loginForm}>
            <input type="text" placeholder="用户名" value={loginUsername} onChange={(e) => setLoginUsername(e.target.value)} style={styles.loginInput} onKeyPress={(e) => e.key === 'Enter' && handleLogin()} />
            <input type="password" placeholder="密码" value={loginPassword} onChange={(e) => setLoginPassword(e.target.value)} style={styles.loginInput} onKeyPress={(e) => e.key === 'Enter' && handleLogin()} />
            {error && <div style={styles.loginError}>{error}</div>}
            <button onClick={handleLogin} style={styles.loginBtn} disabled={loading}>{loading ? '登录中...' : '登录'}</button>
          </div>
        ) : (
          <div style={styles.loginForm}>
            <input type="text" placeholder="用户名" value={registerUsername} onChange={(e) => setRegisterUsername(e.target.value)} style={styles.loginInput} />
            <input type="password" placeholder="密码（至少4位）" value={registerPassword} onChange={(e) => setRegisterPassword(e.target.value)} style={styles.loginInput} />
            {error && <div style={styles.loginError}>{error}</div>}
            <button onClick={handleRegister} style={styles.loginBtn} disabled={loading}>{loading ? '注册中...' : '注册'}</button>
          </div>
        )}
      </div>
    </div>
  );
}