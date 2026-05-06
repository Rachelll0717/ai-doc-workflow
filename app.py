from fastapi import FastAPI, Form, HTTPException, File, UploadFile, Request, Header, Depends, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import base64, os, shutil, asyncio, traceback, json
from typing import Optional
from datetime import datetime  # 添加这一行
from processors.pdf_export import export_analysis_report
import json

# from progress_store import set_progress, set_complete, set_error, get_progress

# from websocket_manager import manager
import uuid

# 导入你的处理器
from processors import docx, txt, excel, pdf, md, pptx

# 添加认证模块导入
from auth import (
    init_auth_db, 
    verify_password, 
    hash_password,  # 改成 hash_password（不是 get_password_hash）
    create_access_token, 
    get_current_user, 
    get_user_id,
    save_history, 
    get_user_history, 
    get_current_user_from_token
)

import sqlite3

app = FastAPI()
UPLOAD_DIR, OUTPUT_DIR = "uploads", "output"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 定义 JSON 请求体格式（给 n8n 用）
class TranslateRequest(BaseModel):
    file_name: str
    file_data: str
    target_lang: Optional[str] = "zh-CN"


@app.get("/")
def health():
    return {"status": "ok"}



# @app.websocket("/ws/{task_id}")
# async def websocket_endpoint(websocket: WebSocket, task_id: str):
#     await websocket.accept()
#     print(f"✅ WebSocket 连接成功: {task_id}")
#     try:
#         while True:
#             data = await websocket.receive_text()
#             print(f"收到: {data}")
#             await websocket.send_text(f"echo: {data}")
#     except WebSocketDisconnect:
#         print(f"❌ 断开: {task_id}")


# 初始化数据库
init_auth_db()


# ========== 用户认证 API ==========

@app.post("/auth/register")
async def register(username: str, password: str):
    """用户注册"""
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    
    # 检查用户是否存在
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return {"error": "用户名已存在"}
    
    # 创建新用户
    hashed_password = hash_password(password)
    cursor.execute(
        "INSERT INTO users (username, password, created_at) VALUES (?, ?, ?)",
        (username, hashed_password, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
    
    return {"status": "success", "message": "注册成功"}


@app.post("/auth/login")
async def login(username: str, password: str):
    """用户登录"""
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, password FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    
    if not user or not verify_password(password, user[1]):
        return {"error": "用户名或密码错误"}
    
    # 创建 token
    access_token = create_access_token(data={"sub": username})
    return {"status": "success", "token": access_token, "username": username}


@app.get("/auth/me")
async def get_me(username: str = Depends(get_current_user)):
    """获取当前用户信息"""
    return {"username": username}


@app.get("/history")
async def get_history(username: str = Depends(get_current_user)):
    """获取当前用户的历史记录"""
    user_id = get_user_id(username)
    if not user_id:
        return {"error": "用户不存在"}
    history = get_user_history(user_id)
    return {"status": "success", "history": history}



# ========== 1. n8n 调用接口（JSON + Base64）==========
@app.post("/workflow/translate")
async def translate_json(request: TranslateRequest, req: Request):
    try:
        print(f"📥 [n8n] 收到文件: {request.file_name}")
        print(f"📥 [n8n] Base64 长度: {len(request.file_data)}")
        
        # 检查是否是有效的 base64
        if not request.file_data or len(request.file_data) < 100:
            return {"error": f"file_data 不是有效的base64，长度: {len(request.file_data)}"}
        
        # 解码 base64
        try:
            file_bytes = base64.b64decode(request.file_data)
        except Exception as e:
            return {"error": f"base64解码失败: {str(e)}"}
        
        print(f"📥 [n8n] 解码后文件大小: {len(file_bytes)} bytes")
        
        # 保存文件
        upload_path = os.path.join(UPLOAD_DIR, request.file_name)
        with open(upload_path, "wb") as f:
            f.write(file_bytes)
        
        # 根据原文件扩展名生成正确的输出文件名
        name, ext = os.path.splitext(request.file_name)
        output_filename = f"translated_{name}{ext}"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        print(f"📝 输出路径: {output_path}")
        
        ext = request.file_name.split(".")[-1].lower()
        print(f"📝 文件扩展名: {ext}")
        
        # 调用对应的处理器
        if ext == "docx":
            out = await asyncio.wait_for(
                asyncio.to_thread(docx.process, upload_path, output_path, request.target_lang),
                timeout=120
            )
        elif ext == "txt":
            out = await asyncio.wait_for(
                asyncio.to_thread(txt.process, upload_path, output_path, request.target_lang),
                timeout=600
            )
        elif ext in ["xlsx", "xls"]:
            out = await asyncio.wait_for(
                asyncio.to_thread(excel.process, upload_path, output_path, request.target_lang),
                timeout=600
            )
        elif ext == "pdf":
            out = await asyncio.wait_for(
                asyncio.to_thread(pdf.process, upload_path, output_path, request.target_lang),
                timeout=600
            )
        elif ext == "md":
            out = await asyncio.wait_for(
                asyncio.to_thread(md.process, upload_path, output_path, request.target_lang),
                timeout=600
            )
        elif ext in ["ppt", "pptx"]:
            out = await asyncio.wait_for(
                asyncio.to_thread(pptx.process, upload_path, output_path, request.target_lang),
                timeout=600
            )
        else:
            return {"error": f"不支持的格式: {ext}"}
        
        # 返回下载链接
        base_url = str(req.base_url).rstrip('/')
        download_url = f"{base_url}/download/{output_filename}"
        
        return {
            "status": "success",
            "filename": request.file_name,
            "output": out.replace("\\", "/"),
            "download_url": download_url
        }
        
    except asyncio.TimeoutError:
        return {"error": "处理超时"}
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}


# ========== 2. 文件下载接口 ==========
@app.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=filename)
    return {"error": "文件不存在"}


SUPPORTED_LANGUAGES = {
    "zh-CN": "简体中文",
    "zh-TW": "繁體中文", 
    "en": "English",
    "ja": "日本語",
    "ko": "한국어",
    "fr": "Français",
    "de": "Deutsch",
    "es": "Español",
    "ru": "Русский",
    "ar": "العربية"
}


# ========== 3. React 前端用的接口（直接文件上传，支持认证）==========
@app.post("/workflow/translate-file")
async def translate_file(
    file: UploadFile = File(...),
    target_lang: str = Form("zh-CN"),
    authorization: Optional[str] = Header(None),  # 添加认证头
):

    
    if target_lang not in SUPPORTED_LANGUAGES:
        target_lang = "zh-CN"

    print(f"📥 [React] 收到文件: {file.filename}")
    print(f"📥 [React] 目标语言: {SUPPORTED_LANGUAGES.get(target_lang, target_lang)}")

    # 获取用户 ID（如果有 token）
    user_id = None
    username = None
    if authorization and authorization.startswith("Bearer "):
        token = authorization[7:]
        username = get_current_user_from_token(token)
        if username:
            user_id = get_user_id(username)
            print(f"📥 [React] 用户: {username} (ID: {user_id})")

    try:
        
        # 保存上传的文件
        upload_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 根据原文件扩展名生成正确的输出文件名
        name, ext = os.path.splitext(file.filename)
        output_filename = f"translated_{name}{ext}"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        print(f"📝 输出路径: {output_path}")
        
        ext = file.filename.split(".")[-1].lower()
        print(f"📝 文件扩展名: {ext}")
        
        if ext == "docx":
            out = await asyncio.wait_for(
                asyncio.to_thread(docx.process, upload_path, output_path, target_lang),
                timeout=120
            )
        elif ext == "txt":
            out = await asyncio.wait_for(
                asyncio.to_thread(txt.process, upload_path, output_path, target_lang),
                timeout=120
            )
        elif ext in ["xlsx", "xls"]:
            out = await asyncio.wait_for(
                asyncio.to_thread(excel.process, upload_path, output_path, target_lang),
                timeout=120
            )
        elif ext == "pdf":
            out = await asyncio.wait_for(
                asyncio.to_thread(pdf.process, upload_path, output_path, target_lang),
                timeout=120
            )
        elif ext == "md":
            out = await asyncio.wait_for(
                asyncio.to_thread(md.process, upload_path, output_path, target_lang),
                timeout=120
            )
        elif ext in ["ppt", "pptx"]:
            out = await asyncio.wait_for(
                asyncio.to_thread(pptx.process, upload_path, output_path, target_lang),
                timeout=600
            )   
        else:
            return {"error": f"不支持的格式: {ext}"}
        
        download_url = f"http://127.0.0.1:8000/download/{output_filename}"
        
        # 保存历史记录（如果有用户）
        if user_id:
            save_history(
                user_id=user_id,
                filename=file.filename,
                original_file=upload_path,
                output_file=output_filename,
                target_lang=target_lang,
                file_size=file.size,
                status="success"
            )
            print(f"📝 已保存历史记录")
        
        return {
            "status": "success",
            "filename": file.filename,
            "output": out.replace("\\", "/"),
            "download_url": download_url
        }
        
    except asyncio.TimeoutError:
        return {"error": "处理超时"}
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}


# ========== 4. 调试接口 ==========
@app.post("/workflow/debug")
async def debug_endpoint(request: Request):
    try:
        body = await request.body()
        print("=== 调试信息 ===")
        print(f"Content-Type: {request.headers.get('content-type')}")
        print(f"原始请求体长度: {len(body)}")
        print(f"原始请求体前200字符: {body[:200]}")
        
        try:
            json_data = await request.json()
            print(f"解析后的 JSON: {json.dumps(json_data, indent=2)[:500]}")
        except:
            print("不是 JSON 格式")
        
        return {"message": "调试成功", "received": True}
    except Exception as e:
        print(f"调试错误: {e}")
        return {"error": str(e)}


# ========== 智能体 API ==========
from agent import agent

def extract_text_from_file(file_path: str) -> str:
    """从文件中提取纯文本"""
    ext = os.path.splitext(file_path)[1].lower()
    
    try:
        if ext == ".docx":
            from docx import Document
            doc = Document(file_path)
            return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        
        elif ext == ".txt":
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif ext in [".xlsx", ".xls"]:
            import pandas as pd
            df = pd.read_excel(file_path)
            return df.to_string()
        
        elif ext == ".pdf":
            import PyPDF2
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
        
        elif ext == ".md":
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        else:
            return ""
    except Exception as e:
        print(f"提取文本失败: {e}")
        return ""


@app.post("/agent/analyze")
async def agent_analyze(
    file: UploadFile = File(...),
    tasks: str = Form("summarize,keywords,classify"),
    target_lang: str = Form("zh-CN")
):
    """智能体分析文档"""
    try:
        print(f"🤖 [智能体] 收到文件: {file.filename}")
        print(f"🤖 [智能体] 任务: {tasks}")
        
        # 保存临时文件
        upload_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 提取文本
        text = extract_text_from_file(upload_path)
        
        if not text:
            return {"error": "无法提取文档内容，请检查文件格式"}
        
        print(f"📝 提取文本长度: {len(text)} 字符")
        
        # 解析任务列表
        task_list = [t.strip() for t in tasks.split(",")]
        
        # 执行智能体任务
        results = agent.process(text, task_list)
        
        # 如果需要翻译
        if "translate" in task_list:
            results["translated"] = agent.translate(text, target_lang)
        
        return {
            "status": "success",
            "filename": file.filename,
            "tasks": task_list,
            "results": results
        }
        
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}


@app.post("/agent/chat")
async def agent_chat(
    file: UploadFile = File(...),
    question: str = Form(...)
):
    """基于文档问答"""
    try:
        print(f"💬 [问答] 文件: {file.filename}")
        print(f"💬 [问答] 问题: {question}")
        
        # 保存临时文件
        upload_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 提取文本
        text = extract_text_from_file(upload_path)
        
        if not text:
            return {"error": "无法提取文档内容"}
        
        # 回答问题
        answer = agent.qa(text, question)
        
        return {
            "status": "success",
            "filename": file.filename,
            "question": question,
            "answer": answer
        }
        
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}


# ========== 图片OCR翻译接口 ==========
from processors.image import process_image

@app.post("/image/translate")
async def translate_image(
    file: UploadFile = File(...),
    target_lang: str = Form("zh-CN")
):
    """图片OCR翻译接口"""
    try:
        # 检查文件格式
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif']
        ext = os.path.splitext(file.filename)[1].lower()
        
        if ext not in allowed_extensions:
            return {"error": f"不支持的图片格式: {ext}"}
        
        print(f"📷 [图片] 收到文件: {file.filename}")
        print(f"📷 [图片] 目标语言: {target_lang}")
        
        # 用时间戳作为文件名，避免中文乱码
        import time
        timestamp = int(time.time())
        safe_filename = f"image_{timestamp}{ext}"
        
        # 保存图片（用英文名）
        upload_path = os.path.join(UPLOAD_DIR, safe_filename)
        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # OCR 识别并翻译
        result = process_image(upload_path, target_lang)
        
        if not result["success"]:
            return {"error": result.get("error", "识别失败")}
        
        return {
            "status": "success",
            "filename": file.filename,
            "original_text": result["original_text"],
            "translated_text": result["translated_text"],
            "detected_language": result["language"],
            "text_count": result["text_count"]
        }
        
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}
    

# ========== 导出 PDF 报告接口 ==========
@app.post("/export/pdf")
async def export_pdf(
    file: UploadFile = File(...),
    tasks: str = Form("summarize,keywords,classify"),
    target_lang: str = Form("zh-CN"),
    skip_analysis: str = Form("false"),  # 新增：是否跳过分析
    cached_summarize: str = Form(""),    # 新增：缓存的摘要
    cached_keywords: str = Form(""),     # 新增：缓存的关键词
    cached_classify: str = Form(""),     # 新增：缓存的分类
    authorization: Optional[str] = Header(None)
):
    """导出分析报告为 PDF"""
    try:
        print(f"📄 [导出] 收到文件: {file.filename}")
        print(f"📄 [导出] skip_analysis: {skip_analysis}")
        
        # 保存临时文件
        file_bytes = await file.read()
        upload_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(upload_path, "wb") as f:
            f.write(file_bytes)
        
        # 如果需要翻译，还是要提取文本
        task_list = [t.strip() for t in tasks.split(",")]
        
        # 判断是否需要翻译
        need_translate = "translate" in task_list
        
        # 提取文本（如果需要翻译或者没有缓存）
        text = ""
        if need_translate or skip_analysis != "true":
            text = extract_text_from_file(upload_path)
            if not text:
                return {"error": "无法提取文档内容"}
        
        # 处理分析结果
        if skip_analysis == "true" and cached_summarize:
            # 使用前端传递的缓存结果
            print(f"📄 [导出] 使用缓存的分析结果")
            results = {
                "summarize": cached_summarize,
                "keywords": json.loads(cached_keywords) if cached_keywords else [],
                "classify": json.loads(cached_classify) if cached_classify else {}
            }
        else:
            # 重新分析
            print(f"📄 [导出] 重新分析文档")
            from agent import agent
            results = agent.process(text, task_list)
        
        # 如果需要翻译
        if need_translate:
            if not text:
                text = extract_text_from_file(upload_path)
            from agent import agent
            results["translated"] = agent.translate(text, target_lang)
        
        print(f"📄 [导出] 分析结果: {list(results.keys())}")
        
        # 生成 PDF
        name, ext = os.path.splitext(file.filename)
        pdf_filename = f"analysis_report_{name}.pdf"
        pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)
        
        export_analysis_report(results, file.filename, target_lang, pdf_path)
        
        print(f"📄 [导出] PDF 生成成功: {pdf_path}")
        
        return {
            "status": "success",
            "filename": pdf_filename,
            "download_url": f"http://127.0.0.1:8000/download/{pdf_filename}"
        }
        
    except json.JSONDecodeError as e:
        print(f"📄 [导出] JSON 解析错误: {e}")
        return {"error": f"缓存数据解析失败: {str(e)}"}
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}
    

