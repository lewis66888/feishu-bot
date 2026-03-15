# 飞书机器人 - 项目结构

```
feishu-bot/
├── app.py              # 主程序 - Flask服务器 + 飞书接口
├── config.example.py   # 配置模板
├── config.py           # 实际配置文件（需自行创建）
├── requirements.txt    # Python依赖
├── setup.bat          # Windows快速配置脚本
├── start.bat          # Windows快速启动脚本
├── SETUP.md           # 详细配置指南
├── PROJECT.md         # 项目说明（本文件）
└── README.md          # 项目说明
```

## 文件说明

### app.py
- Flask Web服务器
- 接收飞书机器人消息
- 处理消息并调用AI助手
- 自动回复用户

### config.example.py / config.py
- 配置文件
- 填写AppID、AppSecret、VerificationToken

### requirements.txt
- Python依赖列表
- flask - Web框架
- requests - HTTP请求
- feishu-sdk - 飞书SDK

### setup.bat
- Windows快速配置脚本
- 自动安装依赖
- 打开配置文件

### start.bat
- Windows快速启动脚本
- 自动检查依赖并启动服务器

### SETUP.md
- 详细配置指南
- 部署步骤说明
- 测试方法

## 快速开始

### Windows用户：

```bash
# 1. 双击运行 setup.bat
setup.bat

# 2. 填写飞书应用信息到 config.py

# 3. 按照SETUP.md部署到云服务

# 4. 在飞书群中配置机器人
```

### 手动配置：

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 复制配置模板
copy config.example.py config.py

# 3. 编辑 config.py，填入飞书应用信息

# 4. 部署到云服务（参考SETUP.md）
```

## 工作流程

```
您（手机飞书）
    ↓ 发送消息
飞书服务器
    ↓ 接收事件
app.py（Flask）
    ↓ 调用AI助手
AI助手处理
    ↓ 生成回复
app.py（自动回复）
    ↓ 返回消息
您（手机飞书）
```

## 下一步

配置完成后，我可以帮您：

1. **集成AI助手** - 连接到现有的AI服务
2. **添加自定义功能** - 如文件处理、快捷菜单等
3. **优化交互体验** - 添加自动回复规则
4. **数据记录** - 保存对话历史
