AI 智能文档助手 - 完整部署与使用文档
📋 目录
项目简介、系统要求、环境搭建、后端部署、前端部署、n8n 工作流配置、Ollama 本地模型配置、启动服务、使用指南、常见问题、局域网访问配置、项目简介

AI 智能文档助手是一个基于 AI 的多功能文档处理平台，支持：

📄 文档翻译：支持 .docx, .txt, .xlsx, .pdf, .pptx 格式

🖼️ 图片翻译：OCR 识别图片中的文字并翻译

🔍 智能分析：自动生成摘要、提取关键词、文档分类

💬 文档问答：基于文档内容的智能问答

📦 批量处理：一次处理多个文件

👤 用户系统：注册登录、翻译历史记录

🌙 暗色模式：护眼主题

🌐 多语言界面：中英文切换

系统要求
组件	最低配置	推荐配置
操作系统	Windows 10 / macOS / Linux	Windows 11 / Ubuntu 22.04
内存	8 GB	16 GB
硬盘空间	10 GB	20 GB
Python	3.10 - 3.12	3.11
Node.js	18.x	20.x
环境搭建
1. 安装 Python
Windows：

访问 https://www.python.org/downloads/

下载 Python 3.11

安装时勾选 "Add Python to PATH"

验证安装：

bash
python --version
2. 安装 Node.js
Windows：

访问 https://nodejs.org/

下载 LTS 版本

安装（保持默认选项）

验证安装：

bash
node --version
npm --version
3. 安装 n8n
bash
npm install n8n -g
验证安装：

bash
n8n --version
后端部署
1. 下载项目代码
bash
git clone https://github.com/your-repo/ai-doc-workflow.git
cd ai-doc-workflow
2. 创建虚拟环境
Windows:

bash
python -m venv .venv
.venv\Scripts\activate
macOS/Linux:

bash
python3 -m venv .venv
source .venv/bin/activate
3. 安装依赖
bash
pip install -r requirements.txt
手动安装（如果 requirements.txt 不存在）：

bash
pip install fastapi uvicorn python-multipart pydantic
pip install deep-translator openpyxl pandas python-docx PyPDF2
pip install pdfplumber reportlab python-jose passlib bcrypt
pip install python-dotenv pytesseract pillow
4. 配置环境变量
创建 .env 文件：

bash
# DeepSeek API 配置（可选，用于智能分析）
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
5. 项目目录结构
text
ai-doc-workflow/
├── app.py                 # FastAPI 主程序
├── auth.py                # 用户认证模块
├── agent.py               # AI 智能体
├── translator.py          # 翻译模块
├── cache_manager.py       # 缓存管理
├── websocket_manager.py   # WebSocket 管理
├── requirements.txt       # Python 依赖
├── processors/            # 文档处理器
│   ├── docx.py
│   ├── txt.py
│   ├── excel.py
│   ├── pdf.py
│   ├── pptx.py
│   ├── md.py
│   └── image.py
├── uploads/               # 上传文件目录（自动创建）
├── output/                # 输出文件目录（自动创建）
└── frontend/              # React 前端
前端部署
1. 安装前端依赖
bash
cd frontend
npm install
2. 安装额外依赖
bash
npm install axios lucide-react i18next react-i18next i18next-browser-languagedetector
3. 配置 Vite
创建 vite.config.js：

js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: '0.0.0.0',
    port: 3000,
  },
})
n8n 工作流配置
1. 启动 n8n
bash
n8n start --host 0.0.0.0
2. 创建工作流
访问 http://localhost:5678

创建新工作流

添加以下节点：

节点配置：

节点	类型	配置
Webhook	Trigger	POST, path: /translate-doc
Code	JavaScript	文件转 Base64
HTTP Request	Request	POST to http://localhost:8000/workflow/translate
Respond to Webhook	Response	返回结果
Code 节点代码：

javascript
const input = $input.first();

let fileName = "unknown.bin";
if (input.binary && input.binary.file0 && input.binary.file0.fileName) {
  fileName = input.binary.file0.fileName;
}

let fileData = "";
if (input.binary && input.binary.file0) {
  const binaryBuffer = await this.helpers.getBinaryDataBuffer(0, 'file0');
  fileData = binaryBuffer.toString('base64');
}

return {
  file_name: fileName,
  file_data: fileData,
  target_lang: "zh-CN"
};
HTTP Request 配置：

json
{
  "file_name": "{{$json.file_name}}",
  "file_data": "{{$json.file_data}}",
  "target_lang": "{{$json.target_lang}}"
}
Ollama 本地模型配置（可选，用于智能分析）
1. 下载 Ollama
访问 https://ollama.com/download 下载 Windows 版本

2. 安装 Ollama
双击安装程序，按提示完成安装

3. 下载模型
bash
ollama pull qwen2.5:3b
4. 验证安装
bash
ollama list
启动服务
方式一：分别启动（推荐）
终端 1 - FastAPI：

bash
cd ai-doc-workflow
.venv\Scripts\activate
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
终端 2 - n8n：

bash
n8n start --host 0.0.0.0
终端 3 - React 前端：

bash
cd ai-doc-workflow/frontend
npm run dev
方式二：一键启动脚本
创建 start.bat（Windows）：

batch
@echo off
echo 启动 AI 智能文档助手...

start "FastAPI" cmd /k "cd /d %~dp0 && .venv\Scripts\activate && uvicorn app:app --host 0.0.0.0 --port 8000 --reload"
timeout /t 2 /nobreak >nul

start "n8n" cmd /k "cd /d %~dp0 && n8n start --host 0.0.0.0"
timeout /t 3 /nobreak >nul

start "React" cmd /k "cd /d %~dp0\frontend && npm run dev"

echo 启动完成！
echo 前端地址: http://localhost:3000
echo n8n 地址: http://localhost:5678
echo FastAPI: http://localhost:8000
pause
使用指南
1. 访问系统
浏览器打开：http://localhost:3000

2. 注册账号
点击「注册」标签

输入用户名和密码（至少4位）

点击「注册」

3. 登录
输入用户名和密码

点击「登录」

4. 翻译文档
选择「翻译模式」

选择目标语言

上传文件（可批量）

点击「开始翻译」

在「处理结果」区域下载翻译后的文件

5. 智能分析
选择「智能分析」模式

选择分析任务（摘要、关键词、分类）

上传文件

点击「开始分析」

查看分析结果，可导出 PDF 报告

6. 文档问答
选择「文档问答」模式

上传文档

输入问题

点击「提问」

7. 图片翻译
选择「图片翻译」模式

上传图片

选择目标语言

点击「开始识别翻译」

局域网访问配置
1. 查看电脑 IP
bash
ipconfig
找到 IPv4 地址（如 192.168.1.100）

2. 开放防火墙端口
以管理员身份运行 PowerShell：

bash
netsh advfirewall firewall add rule name="React App" dir=in action=allow protocol=TCP localport=3000
netsh advfirewall firewall add rule name="FastAPI" dir=in action=allow protocol=TCP localport=8000
netsh advfirewall firewall add rule name="n8n" dir=in action=allow protocol=TCP localport=5678
3. 其他设备访问
手机或同事电脑浏览器输入：http://你的IP:3000

常见问题
Q1: 启动 FastAPI 时报错 ModuleNotFoundError
解决： 激活虚拟环境后重新安装依赖

bash
.venv\Scripts\activate
pip install -r requirements.txt
Q2: 翻译失败，提示 No module named 'docx'
解决： 安装 python-docx

bash
pip install python-docx
Q3: 手机无法访问
解决：

检查防火墙是否开放 3000 和 8000 端口

确保手机和电脑在同一 WiFi

启动服务时使用 --host 0.0.0.0

Q4: PDF 翻译后格式丢失
说明： PDF 格式复杂，翻译后输出为 TXT 文件，这是正常现象。

Q5: 缓存命中但没显示
说明： 相同内容第二次翻译会从缓存读取，不会显示进度，但结果秒出。

Q6: n8n 启动报错 Failed to start Python task runner
说明： 这是正常警告，不影响使用，可以忽略。

项目结构
text
ai-doc-workflow/
├── app.py                 # FastAPI 主程序
├── auth.py                # 用户认证
├── agent.py               # AI 智能体
├── translator.py          # 翻译模块
├── cache_manager.py       # 缓存管理
├── websocket_manager.py   # WebSocket
├── progress_store.py      # 进度存储
├── requirements.txt       # Python 依赖
├── processors/
│   ├── docx.py           # Word 翻译
│   ├── txt.py            # 文本翻译
│   ├── excel.py          # Excel 翻译
│   ├── pdf.py            # PDF 翻译
│   ├── pptx.py           # PPT 翻译
│   ├── md.py             # Markdown 翻译
│   ├── image.py          # 图片 OCR 翻译
│   └── pdf_export.py     # PDF 导出
├── frontend/
│   ├── src/
│   │   ├── components/   # React 组件
│   │   ├── contexts/     # 主题上下文
│   │   ├── services/     # API 服务
│   │   ├── i18n/         # 多语言配置
│   │   └── App.jsx       # 主组件
│   └── package.json
├── uploads/               # 上传文件目录
└── output/                # 输出文件目录
技术栈
层级	技术
前端	React 19, Vite, Lucide Icons
后端	FastAPI, Uvicorn
工作流	n8n
AI 模型	Ollama (qwen2.5:3b) / DeepSeek API
翻译引擎	Google Translate (deep-translator)
OCR	EasyOCR / Tesseract
数据库	SQLite
样式	内联样式 + 暗色模式
文档版本： 1.0
最后更新： 2024年4月
作者： cwt