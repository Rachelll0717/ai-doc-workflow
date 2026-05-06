import React from 'react';
import { styles } from './styles';

export default function ChatBox({ question, setQuestion, loading }) {
  return (
    <div style={styles.questionInput}>
      <input
        type="text"
        placeholder="输入你想问的问题..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        disabled={loading}
        style={styles.questionField}
      />
    </div>
  );
}