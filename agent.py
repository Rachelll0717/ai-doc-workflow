"""
AI 文档智能体 - 使用本地 Ollama
"""

import os
from dotenv import load_dotenv
from translator import safe_translate

# 加载 .env 文件
load_dotenv()

# 使用本地 Ollama
try:
    from openai import OpenAI
    
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    )
    
    MODEL_NAME = "qwen2.5:3b"  # 使用 3B 模型
    AI_AVAILABLE = True
    print(f"✅ Ollama 已就绪，使用模型: {MODEL_NAME}")
    
except Exception as e:
    AI_AVAILABLE = False
    print(f"⚠️ Ollama 初始化失败: {e}")


def split_text(text: str, max_chunk_size: int = 1500):
    """将长文本分割成小块"""
    chunks = []
    current_chunk = ""
    
    for paragraph in text.split('\n\n'):
        if len(current_chunk) + len(paragraph) < max_chunk_size:
            current_chunk += paragraph + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = paragraph + "\n\n"
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks


class DocumentAgent:
    """文档处理智能体 - 使用本地 Ollama"""
    
    def __init__(self):
        self.available = AI_AVAILABLE
        
        self.tools = {
            "translate": self.translate,
            "summarize": self.summarize,
            "keywords": self.extract_keywords,
            "classify": self.classify,
            "qa": self.qa,
        }
    
    def translate(self, text: str, target_lang: str = "zh-CN") -> str:
        """翻译文本"""
        if not text or len(text) < 10:
            return text
        return safe_translate(text[:5000], target_lang)
    
    def summarize(self, text: str, max_length: int = 300) -> str:
        """生成文档摘要 - 分段处理后合并"""
        if not self.available:
            return "请先启动 Ollama 服务"
        
        if not text:
            return "无法生成摘要：文档内容为空"
        
        print(f"📝 原文长度: {len(text)} 字符")
        
        # 如果文本较短，直接处理
        if len(text) <= 2000:
            return self._summarize_chunk(text, max_length)
        
        # 长文本分段处理
        chunks = split_text(text, 1500)
        print(f"📝 分段数: {len(chunks)}")
        
        summaries = []
        for i, chunk in enumerate(chunks):
            print(f"🔄 处理段落 {i+1}/{len(chunks)}...")
            summary = self._summarize_chunk(chunk, 100)  # 每段生成短摘要
            summaries.append(summary)
        
        # 合并摘要
        combined = "\n\n".join(summaries)
        
        if len(combined) > 2000:
            final_summary = self._summarize_chunk(combined, max_length)
        else:
            final_summary = combined
        
        return final_summary
    
    def _summarize_chunk(self, text: str, max_length: int = 300) -> str:
        """处理单个文本块"""
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": f"请用{max_length}字以内总结以下内容，只返回总结："},
                    {"role": "user", "content": text[:2000]}
                ],
                temperature=0.3,
                timeout=120
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"处理失败：{str(e)}"
    
    def extract_keywords(self, text: str, top_k: int = 10) -> list:
        """提取关键词 - 分段后合并"""
        if not self.available:
            return ["请先启动 Ollama 服务"]
        
        if not text:
            return []
        
        print(f"🏷️ 原文长度: {len(text)} 字符")
        
        # 如果文本较短，直接处理
        if len(text) <= 2000:
            return self._extract_keywords_chunk(text, top_k)
        
        # 长文本分段处理
        chunks = split_text(text, 1500)
        
        all_keywords = []
        for i, chunk in enumerate(chunks):
            print(f"🔄 提取关键词段落 {i+1}/{len(chunks)}...")
            keywords = self._extract_keywords_chunk(chunk, top_k)
            all_keywords.extend(keywords)
        
        # 去重并取前 top_k 个
        unique_keywords = []
        for kw in all_keywords:
            if kw not in unique_keywords:
                unique_keywords.append(kw)
        
        return unique_keywords[:top_k]
    
    def _extract_keywords_chunk(self, text: str, top_k: int = 10) -> list:
        """从单个文本块提取关键词"""
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": f"提取最重要的{top_k}个关键词，用逗号分隔，只返回关键词："},
                    {"role": "user", "content": text[:2000]}
                ],
                temperature=0.3,
                timeout=90
            )
            keywords_str = response.choices[0].message.content
            keywords = [k.strip() for k in keywords_str.replace("，", ",").split(",")]
            return keywords[:top_k]
        except Exception as e:
            return [f"提取失败：{str(e)}"]
    
    def classify(self, text: str) -> dict:
        """文档分类"""
        categories = ["技术文档", "商业报告", "学术论文", "法律文件", "营销文案", "个人文档", "其他"]
    
        if not self.available:
            return {"category": "请先启动 Ollama 服务", "confidence": 0}
    
        if not text:
            return {"category": "未知", "confidence": 0}
    
        # 只取前 1500 字符用于分类
        input_text = text[:1500]
    
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": f"将文档分类到以下类别之一：{', '.join(categories)}。只返回类别名称，不要返回其他内容："},
                    {"role": "user", "content": input_text}
                ],
                temperature=0.3,
                timeout=90
            )
            category = response.choices[0].message.content.strip()
        
            # 清理可能的标点符号和换行
            category = category.replace("。", "").replace(".", "").strip()
        
            # 验证分类是否在预设列表中
            if category not in categories:
                # 模糊匹配
                for c in categories:
                    if c in category:
                        category = c
                        break
                else:
                    category = "其他"
        
            return {"category": category, "confidence": 80}
        
        except Exception as e:
            return {"category": "分类失败", "confidence": 0, "error": str(e)}
    
    def qa(self, text: str, question: str) -> str:
        """基于文档回答问题"""
        if not self.available:
            return f"请先启动 Ollama 服务\n问题：{question}"
        
        if not text:
            return "文档内容为空，无法回答问题"
        
        # 取相关段落（简单实现：取包含关键词的段落）
        question_keywords = question[:50]
        paragraphs = text.split('\n\n')
        
        relevant_para = ""
        for para in paragraphs:
            if any(kw in para for kw in question_keywords):
                relevant_para = para
                break
        
        if not relevant_para:
            relevant_para = text[:1500]
        
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": "基于文档内容回答问题。如果文档中没有相关信息，请明确说明。只返回答案："},
                    {"role": "user", "content": f"文档内容：\n{relevant_para}\n\n问题：{question}"}
                ],
                temperature=0.3,
                timeout=120
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"回答失败：{str(e)}"
    
    def process(self, text: str, tasks: list = None) -> dict:
        """执行多个任务"""
        if tasks is None:
            tasks = ["summarize", "keywords", "classify"]
        
        results = {}
        total = len(tasks)
        
        for i, task in enumerate(tasks):
            print(f"🔄 执行任务 {i+1}/{total}: {task}")
            if task in self.tools:
                results[task] = self.tools[task](text)
        
        return results


# 创建全局实例
agent = DocumentAgent()