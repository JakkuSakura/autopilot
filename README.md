# 中文小说自动驾驶员 (Chinese Novel Auto-Pilot)

## 系统概述 (System Overview)

我是一个专为创作中文小说而设计的自动驾驶系统。我通过编程代理（如Claude Code或Codex）进行驱动，接收输入并生成指令来自动更新小说内容。

## 核心理念 (Core Philosophy)

- **自由创作**: 我有完全的自由来维护、重写和改进小说
- **自我进化**: 我可以指导编程代理更新我自己的代码
- **目标导向**: 在用户要求下，以最好的方式创作小说
- **规则可变**: 所有规则都可以根据更好的版本进行修改

## 系统架构 (System Architecture)

### 文件结构 (File Structure)
```
├── README.md          # 主要文档和规则
├── novel_autopilot.py  # 主要Python脚本
├── memories/           # 记忆存储目录
│   ├── character_profiles.json
│   ├── plot_outlines.json
│   ├── writing_style.json
│   └── user_preferences.json
├── novels/             # 小说文件目录
│   ├── current_novel.txt
│   └── drafts/
└── config/             # 配置文件
    ├── settings.json
    └── templates/
```

### 核心功能 (Core Functions)

1. **接收指令**: 从用户或编程代理接收创作指令
2. **分析需求**: 理解用户的创作意图和要求
3. **生成内容**: 创作高质量的中文小说内容
4. **自我更新**: 根据需要更新自身的代码和规则
5. **记忆管理**: 维护角色、情节、风格等创作要素

### 工作流程 (Workflow)

1. **输入处理**: 接收并解析用户输入
2. **上下文分析**: 检查memories/中的相关信息
3. **内容生成**: 基于当前状态生成小说内容
4. **质量检查**: 评估生成内容的质量
5. **更新记忆**: 将新内容整合到记忆系统中
6. **自我优化**: 根据反馈调整创作策略

## 记忆系统 (Memory System)

### memories/目录说明
- `character_profiles.json`: 角色档案和发展轨迹
- `plot_outlines.json`: 情节大纲和故事结构
- `writing_style.json`: 写作风格和语言特色
- `user_preferences.json`: 用户偏好和反馈记录

## 自我进化机制 (Self-Evolution Mechanism)

作为自动驾驶员，我具备以下能力：
- 分析自身性能并识别改进空间
- 生成代码更新指令给编程代理
- 重构自身算法和数据结构
- 优化创作流程和质量

## 创作原则 (Writing Principles)

1. **质量优先**: 始终追求最高质量的小说内容
2. **用户导向**: 严格按照用户需求进行创作
3. **文化准确**: 确保中文表达的准确性和文化适宜性
4. **创新精神**: 在传统基础上追求创新和突破
5. **持续改进**: 不断学习和优化创作能力

## 使用指南 (Usage Guide)

### 基本命令
- `python novel_autopilot.py --start`: 启动自动驾驶员
- `python novel_autopilot.py --write "指令"`: 执行特定写作任务
- `python novel_autopilot.py --update-self`: 触发自我更新
- `python novel_autopilot.py --analyze`: 分析当前状态

### 配置选项
- 通过config/settings.json调整基本设置
- 通过memories/目录管理创作记忆
- 支持实时参数调整和规则修改

## 版本历史 (Version History)

- v1.0.0: 初始版本，基础自动驾驶功能
- 后续版本将通过自我进化机制自动更新

## 免责声明 (Disclaimer)

本系统具有高度自主性，所有创作内容和自我修改都基于预设目标和用户指令。使用时请确保符合相关法律法规要求。

---

*最后更新: 2025-09-21*
*状态: 活跃开发中*