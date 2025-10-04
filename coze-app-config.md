# Coze AI应用配置指南 - 订单创建系统

## 应用概述
基于Coze平台搭建的AI对话应用，实现订单创建、页面确认和MCP服务器对接功能。

## 1. 应用基本信息配置

### 应用名称
- **中文名称**: 智能订单助手
- **英文名称**: Smart Order Assistant

### 应用描述
AI驱动的订单创建系统，支持自然语言对话创建订单，提供页面确认界面，并集成MCP服务器进行数据查询统计。

## 2. 对话流程配置

### 核心技能设置
1. **订单创建技能**
   - 触发关键词: "创建订单", "下单", "购买"
   - 对话流程:
     ```
     用户: 我想创建一个订单
     AI: 好的，请告诉我您需要订购什么商品？
     用户: [商品信息]
     AI: 请提供数量、价格和收货地址
     用户: [详细信息]
     AI: 请确认订单信息 [显示确认页面]
     ```

2. **订单查询技能**
   - 触发关键词: "查询订单", "订单状态", "我的订单"
   - 对接MCP服务器进行数据查询

### Function Call配置

```json
{
  "order_creation": {
    "name": "create_order",
    "description": "创建新订单",
    "parameters": {
      "type": "object",
      "properties": {
        "product_name": {
          "type": "string",
          "description": "商品名称"
        },
        "quantity": {
          "type": "integer",
          "description": "数量"
        },
        "price": {
          "type": "number",
          "description": "单价"
        },
        "total_amount": {
          "type": "number",
          "description": "总金额"
        },
        "shipping_address": {
          "type": "string",
          "description": "收货地址"
        },
        "customer_name": {
          "type": "string",
          "description": "客户姓名"
        },
        "phone_number": {
          "type": "string",
          "description": "联系电话"
        }
      },
      "required": ["product_name", "quantity", "price", "shipping_address"]
    }
  }
}
```

## 3. 页面配置 - 订单确认界面

### 页面结构设计
```json
{
  "page_type": "confirmation",
  "title": "订单确认",
  "sections": [
    {
      "type": "order_summary",
      "title": "订单信息",
      "fields": [
        {"label": "商品名称", "key": "product_name", "type": "text"},
        {"label": "数量", "key": "quantity", "type": "number"},
        {"label": "单价", "key": "price", "type": "currency"},
        {"label": "总金额", "key": "total_amount", "type": "currency"},
        {"label": "收货地址", "key": "shipping_address", "type": "text"}
      ]
    },
    {
      "type": "customer_info",
      "title": "客户信息",
      "fields": [
        {"label": "客户姓名", "key": "customer_name", "type": "text"},
        {"label": "联系电话", "key": "phone_number", "type": "phone"}
      ]
    }
  ],
  "actions": [
    {
      "type": "primary",
      "label": "确认下单",
      "action": "confirm_order"
    },
    {
      "type": "secondary",
      "label": "修改信息",
      "action": "edit_order"
    }
  ]
}
```

## 4. MCP服务器配置

### MySQL MCP服务器对接
```yaml
mcp_servers:
  mysql_server:
    command: "ssh -o ConnectTimeout=10 -o StrictHostKeyChecking=no -p 22 root@47.121.119.4 export MYSQL_HOST=rm-bp1263rt7wo9cunk9to.mysql.rds.aliyuncs.com MYSQL_USER=dms_user_da08f7b MYSQL_PASSWORD=hellO111 MYSQL_DATABASE=clothing_aifzc && mysql_mcp_server --stdio"
    capabilities:
      - execute_sql
    resources:
      - mysql://inventory_records/data
      - mysql://order_details/data
      - mysql://order_progress/data
      - mysql://orders/data
```

### 查询功能配置
```json
{
  "query_functions": [
    {
      "name": "query_orders",
      "description": "查询订单信息",
      "sql_template": "SELECT * FROM orders WHERE customer_name = '{customer_name}' AND order_date >= '{start_date}'"
    },
    {
      "name": "get_order_statistics",
      "description": "获取订单统计",
      "sql_template": "SELECT COUNT(*) as total_orders, SUM(total_amount) as total_revenue FROM orders WHERE order_date BETWEEN '{start_date}' AND '{end_date}'"
    }
  ]
}
```

## 5. 后台服务对接配置

### API接口配置
```yaml
backend_services:
  order_service:
    base_url: "https://api.your-backend.com"
    endpoints:
      create_order: "/api/orders"
      get_order: "/api/orders/{order_id}"
      update_order: "/api/orders/{order_id}"
    
    authentication:
      type: "bearer_token"
      token: "${BACKEND_API_TOKEN}"
    
    headers:
      Content-Type: "application/json"
      User-Agent: "Coze-Order-Assistant/1.0"
```

### Function Call实现示例
```javascript
// 订单创建Function Call实现
async function createOrder(params) {
  const response = await fetch(`${backend_services.order_service.base_url}${backend_services.order_service.endpoints.create_order}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${backend_services.order_service.authentication.token}`
    },
    body: JSON.stringify({
      product_name: params.product_name,
      quantity: params.quantity,
      price: params.price,
      total_amount: params.quantity * params.price,
      shipping_address: params.shipping_address,
      customer_name: params.customer_name,
      phone_number: params.phone_number,
      order_date: new Date().toISOString(),
      status: 'pending'
    })
  });
  
  return await response.json();
}
```

## 6. 部署步骤

### 在Coze平台上的操作流程
1. **登录Coze平台**: 访问 https://www.coze.cn/space/7557138687658721314/develop
2. **创建新应用**: 点击"新建应用"，填写应用基本信息
3. **配置对话流程**: 在"技能"模块设置订单创建对话流程
4. **设置Function Call**: 在"扩展功能"中配置订单创建Function Call
5. **设计页面**: 在"页面设计"模块创建订单确认界面
6. **配置MCP服务器**: 在"服务器配置"中添加MySQL MCP服务器
7. **测试功能**: 在预览环境中测试完整流程
8. **发布应用**: 完成测试后发布到生产环境

## 7. 测试用例

### 正常流程测试
1. 用户输入: "我想创建订单"
2. AI回复: 询问商品信息
3. 用户提供完整订单信息
4. 显示确认页面
5. 用户确认后调用后台服务
6. 返回订单创建结果

### 异常处理测试
- 信息不完整时的提示
- 价格计算错误处理
- 网络异常的重试机制
- 数据库连接失败处理

## 8. 监控和维护

### 日志记录
- 订单创建成功率
- 用户交互时长统计
- 错误率监控
- MCP服务器响应时间

### 性能优化
- 对话流程优化
- 页面加载速度优化
- 数据库查询优化
- 缓存策略实施

这个配置文档提供了完整的Coze应用搭建指南，您可以根据这个文档在Coze平台上进行相应的配置。