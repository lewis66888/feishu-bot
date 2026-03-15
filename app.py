"""
飞书机器人 - 接入AI助手
"""

from flask import Flask, request, jsonify
import hmac
import hashlib
import base64
import json
import time
import os
import sys

# 添加父目录到路径，以便导入config模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import APP_ID, APP_SECRET, VERIFICATION_TOKEN

app = Flask(__name__)


@app.route('/feishu', methods=['GET', 'POST'])
def feishu():
    """飞书机器人接口"""

    # 验证签名（GET请求）
    if request.method == 'GET':
        timestamp = request.args.get('timestamp', '')
        nonce = request.args.get('nonce', '')
        signature = request.args.get('signature', '')
        msg_signature = request.args.get('msg_signature', '')

        # 验证消息签名
        if verify_signature(timestamp, nonce, msg_signature):
            # 返回echostr（飞书会验证）
            echostr = request.args.get('echostr', '')
            return echostr, 200
        else:
            return 'Invalid signature', 403

    # 处理消息（POST请求）
    if request.method == 'POST':
        try:
            # 解析请求体
            body = request.get_data(as_text=True)
            signature = request.headers.get('X-Lark-Request-Signature', '')
            timestamp = request.headers.get('X-Lark-Request-Timestamp', '')
            nonce = request.headers.get('X-Lark-Request-Nonce', '')

            # 验证签名
            if not verify_signature(timestamp, nonce, signature):
                return 'Invalid signature', 403

            # 解析JSON
            data = json.loads(body)

            # 处理事件消息
            if 'event' in data:
                handle_event(data['event'])

            return jsonify({'code': 0, 'msg': 'success'}), 200

        except Exception as e:
            print(f"[错误] {str(e)}")
            return jsonify({'code': 500, 'msg': str(e)}), 500

    return jsonify({'code': 400, 'msg': 'invalid method'}), 400


def verify_signature(timestamp, nonce, signature):
    """
    验证飞书签名
    """
    if not (APP_ID and APP_SECRET and VERIFICATION_TOKEN):
        return True  # 未配置时跳过验证

    # 构造签名字符串
    string_to_sign = f'{timestamp}\n{nonce}\n{VERIFICATION_TOKEN}'
    string_to_sign_enc = string_to_sign.encode('utf-8')

    # 计算签名
    hmac_code = hmac.new(
        APP_SECRET.encode('utf-8'),
        string_to_sign_enc,
        digestmod=hashlib.sha256
    ).digest()

    sign_check = base64.b64encode(hmac_code).decode('utf-8')

    return signature == sign_check


def handle_event(event):
    """
    处理飞书事件
    """
    event_type = event.get('event_type', '')
    print(f"[接收事件] 类型: {event_type}")

    # 处理消息事件
    if event_type == 'im.message':
        handle_message(event)

    # 处理其他事件（可扩展）
    else:
        print(f"[事件] {event_type}")


def handle_message(event):
    """
    处理消息
    """
    message_type = event.get('message_type', '')
    content = get_message_content(event)

    if not content:
        return

    # 获取发送者信息
    sender_id = event.get('sender', {})
    sender_name = sender_id.get('sender_id', {}).get('open_id', 'unknown')
    sender_type = sender_id.get('sender_type', 'unknown')

    print(f"[接收消息] 来自: {sender_name} ({sender_type}), 内容: {content}")

    # 调用AI助手处理
    ai_response = process_with_ai(content)

    # 回复消息
    reply_message(event, ai_response)


def get_message_content(event):
    """
    获取消息内容
    """
    message_type = event.get('message_type', '')

    if message_type == 'text':
        return event.get('content', '')
    elif message_type == 'image':
        # 图片消息，返回消息ID
        return f"[图片消息，ID: {event.get('message_id', '')}]"
    elif message_type == 'file':
        # 文件消息，返回文件ID
        return f"[文件消息，ID: {event.get('file_key', '')}]"
    elif message_type == 'post':
        # 帖子消息
        return "[帖子消息]"
    else:
        return f"[未知消息类型: {message_type}]"


def reply_message(event, text):
    """
    回复消息
    """
    try:
        import requests

        # 获取消息ID
        message_id = event.get('message_id', '')

        if not message_id:
            print("[警告] 无法回复，缺少消息ID")
            return

        # 构造回复URL
        url = f"https://open.feishu.cn/open-apis/im/v1/messages/{message_id}/reply"

        # 构造请求头
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {APP_SECRET}'  # 使用AppSecret作为Bearer Token
        }

        # 构造请求体
        payload = {
            'msg_type': 'text',
            'content': json.dumps({
                'text': {
                    'content': text
                }
            })
        }

        # 发送请求
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        result = response.json()

        if result.get('code') == 0:
            print(f"[回复成功]")
        else:
            print(f"[回复失败] {result.get('msg', 'unknown error')}")

    except Exception as e:
        print(f"[回复错误] {str(e)}")


def process_with_ai(user_message):
    """
    调用AI助手处理消息
    TODO: 配置您的AI服务
    """
    # 这里可以：
    # 1. 调用OpenAI API
    # 2. 调用本地AI模型
    # 3. 转发到其他AI服务

    # 示例：简单回复
    responses = [
        f"收到您的消息：{user_message}",
        "好的，我会帮您处理这个请求。",
        "收到，请告诉我具体需要做什么。",
    ]

    import random
    return random.choice(responses)


@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({'status': 'ok', 'service': 'feishu-bot'})


if __name__ == '__main__':
    print("=" * 50)
    print("飞书机器人启动中...")
    print("=" * 50)
    print(f"AppID: {APP_ID if APP_ID else '未配置'}")
    print(f"AppSecret: {'已配置' if APP_SECRET else '未配置'}")
    print(f"VerificationToken: {'已配置' if VERIFICATION_TOKEN else '未配置'}")
    print("=" * 50)
    print("请在飞书开放平台创建应用，获取凭证")
    print("=" * 50)

    app.run(host='0.0.0.0', port=5000, debug=True)
