import React from 'react';
import { Zap } from 'lucide-react';
import { ANALYSIS_TASKS } from '../constants/languages';
import { styles } from './styles';

export default function TaskSelector({ selectedTasks, setSelectedTasks }) {
  return (
    <div style={styles.tasksSection}>
      <label style={styles.tasksLabel}>
        <Zap size={16} /> 分析任务：
      </label>
      <div style={styles.tasksGrid}>
        {ANALYSIS_TASKS.map(task => (
          <button
            key={task.id}
            style={{ ...styles.taskBtn, ...(selectedTasks.includes(task.id) ? styles.taskBtnActive : {}) }}
            onClick={() => {
              if (selectedTasks.includes(task.id)) {
                setSelectedTasks(selectedTasks.filter(t => t !== task.id));
              } else {
                setSelectedTasks([...selectedTasks, task.id]);
              }
            }}
          >
            <span>{task.icon}</span>
            <span>{task.name}</span>
          </button>
        ))}
      </div>
    </div>
  );
}