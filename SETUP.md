# 飞书机器人配置指南

## 第一步：创建飞书应用

### 1.1 访问飞书开放平台

1. 打开：https://open.feishu.cn/app
2. 点击「创建企业自建应用」

### 1.2 填写应用信息

1. 应用名称：AI助手机器人
2. 应用描述：智能AI助手
3. 点击「创建」

### 1.3 配置机器人权限

1. 进入「机器人」→「权限设置」
2. 开启以下权限：
   - ✅ 获取成员信息（im:message:send_as_bot）
   - ✅ 发送消息（im:message:send_as_bot）
   - ✅ 接收消息事件（im:message:receive）

### 1.4 配置机器人权限

1. 进入「机器人」→「权限设置」
2. 开启以下权限：
   - ✅ 获取成员信息（im:message:send_as_bot）
   - ✅ 发送消息（im:message:send_as_bot）
   - ✅ 接收消息事件（im:message:receive）

---

## 第二步：配置安全设置

### 2.1 设置验证令牌

1. 进入「机器人」→「安全设置」
2. 设置验证令牌（自定义，如：mytoken123）
3. 保存

### 2.2 配置服务器地址

1. 点击「配置服务器地址」
2. 填写服务器URL：
   ```
   https://your-domain.com/feishu
   ```
3. 点击「测试」

---

## 第三步：获取应用凭证

### 3.1 获取AppID和AppSecret

1. 进入「基本信息」
2. 复制：
   - **AppID**（应用ID）
   - **AppSecret**（应用密钥）

---

## 第四步：部署到云服务

### 方案A：Railway部署（推荐）

1. 创建GitHub仓库，上传代码
2. 在Railway创建新项目，连接GitHub
3. 添加环境变量：
   - APP_ID
   - APP_SECRET
   - VERIFICATION_TOKEN
4. 部署完成后获取服务器URL

### 方案B：Vercel部署

```bash
# 安装Vercel CLI
npm i -g vercel

# 登录
vercel login

# 部署
cd D:\自动化\feishu-bot
vercel
```

### 方案C：本地测试（仅演示）

```bash
cd D:\自动化\feishu-bot
pip install -r requirements.txt
python app.py
```

⚠️ 注意：本地服务需要公网访问，暂时无法直接测试。

---

## 第五步：测试机器人

1. 在飞书群聊中，找到您的机器人
2. 点击「添加到群聊」
3. 发送测试消息
4. 查看控制台日志，确认收到消息

---

## 下一步

配置完成后，我可以帮您：
- 集成AI助手功能
- 添加自定义功能
- 优化交互体验
