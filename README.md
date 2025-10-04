# 智能订单助手 - 本地AI应用

无需Coze平台，直接在本地运行的订单创建AI应用原型。

## 功能特性

- 🗣️ **智能对话创建订单** - 通过自然语言对话收集订单信息
- ✅ **订单确认页面** - 可视化确认订单信息后再提交
- 📊 **数据统计查询** - 支持订单统计和趋势分析
- 🔌 **MySQL数据库对接** - 使用现有MCP服务器配置
- 🚀 **快速部署** - 基于Streamlit和FastAPI构建

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置环境变量
创建 `.env` 文件：
```bash
# OpenAI API配置（可选）
OPENAI_API_KEY=your_openai_api_key

# MySQL数据库配置（使用您提供的MCP服务器）
MYSQL_HOST=rm-bp1263rt7wo9cunk9to.mysql.rds.aliyuncs.com
MYSQL_USER=dms_user_da08f7b
MYSQL_PASSWORD=hellO111
MYSQL_DATABASE=clothing_aifzc
```

### 3. 启动应用
```bash
# 启动前端界面（Streamlit）
streamlit run quick-start.py

# 访问 http://localhost:8501 查看应用
```

## 使用说明

### 创建订单流程
1. 在左侧菜单选择"创建订单"
2. 通过对话提供订单信息：
   - 商品名称
   - 数量
   - 价格
   - 收货地址
   - 客户信息
3. 查看确认页面并提交订单

### 订单查询
- 支持按客户姓名、订单号、日期范围查询
- 查看订单状态和详细信息

### 数据统计
- 总订单数和收入统计
- 订单趋势图表
- 完成率分析

## 项目结构
```
.
├── quick-start.py          # 主应用文件（Streamlit前端）
├── requirements.txt        # Python依赖
├── local-dev-plan.md      # 完整开发方案
├── coze-app-config.md     # Coze平台配置参考
├── backend-api-spec.yaml  # API接口规范
├── mcp-server-config.json # MCP服务器配置
└── README.md              # 说明文档
```

## 技术架构

### 前端
- **Streamlit** - Web应用框架
- 响应式界面设计
- 实时对话交互

### 后端（计划扩展）
- **FastAPI** - 高性能API框架
- **MySQL** - 数据库存储
- **OpenAI API** - AI对话服务

### 数据库
使用您提供的MySQL MCP服务器配置：
- 主机：rm-bp1263rt7wo9cunk9to.mysql.rds.aliyuncs.com
- 数据库：clothing_aifzc
- 表：orders, order_details, inventory_records等

## 部署选项

### 本地开发
```bash
streamlit run quick-start.py
```

### Docker部署
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "quick-start.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 云服务器部署
1. 上传代码到云服务器
2. 安装Python和依赖
3. 配置环境变量
4. 使用systemd或supervisor管理进程

## 与Coze平台的对比

| 功能 | 本地方案 | Coze平台 |
|------|----------|----------|
| 对话创建订单 | ✅ | ✅ |
| 订单确认页面 | ✅ | ✅ |
| MySQL数据库对接 | ✅ | ✅（需MCP）|
| 数据统计查询 | ✅ | ✅ |
| 部署复杂度 | 中等 | 简单 |
| 定制灵活性 | 高 | 中等 |
| 成本控制 | 完全可控 | 平台费用 |

## 下一步计划

### 短期优化
- [ ] 集成真实的OpenAI API
- [ ] 实现完整的后端API服务
- [ ] 添加用户认证功能
- [ ] 优化移动端体验

### 长期规划
- [ ] 支持多语言订单创建
- [ ] 添加库存管理功能
- [ ] 集成支付网关
- [ ] 实现邮件通知功能

## 问题反馈

如果在使用过程中遇到问题，请检查：
1. Python环境是否配置正确
2. 依赖包是否安装完整
3. 环境变量是否设置正确
4. 网络连接是否正常

这个本地方案可以让您立即开始使用，无需等待Coze平台的配置和审核。