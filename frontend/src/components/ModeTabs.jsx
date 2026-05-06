import React from 'react';
import { Languages, Sparkles, MessageSquare, Image } from 'lucide-react';
import { styles } from './styles';

export default function ModeTabs({ mode, setMode, setFiles, setBatchResults }) {
  const handleModeChange = (newMode) => {
    setMode(newMode);
    setFiles([]);
    setBatchResults({});
  };

  return (
    <div style={styles.modeTabs}>
      <button
        style={{ ...styles.modeTab, ...(mode === "translate" ? styles.modeTabActive : {}) }}
        onClick={() => handleModeChange("translate")}
      >
        <Languages size={16} /> 翻译
      </button>
      <button
        style={{ ...styles.modeTab, ...(mode === "analyze" ? styles.modeTabActive : {}) }}
        onClick={() => handleModeChange("analyze")}
      >
        <Sparkles size={16} /> 智能分析
      </button>
      <button
        style={{ ...styles.modeTab, ...(mode === "chat" ? styles.modeTabActive : {}) }}
        onClick={() => handleModeChange("chat")}
      >
        <MessageSquare size={16} /> 文档问答
      </button>
      <button
        style={{ ...styles.modeTab, ...(mode === "image" ? styles.modeTabActive : {}) }}
        onClick={() => handleModeChange("image")}
      >
        <Image size={16} /> 图片翻译
      </button>
    </div>
  );
}