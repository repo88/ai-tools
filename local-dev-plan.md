# 本地AI应用开发方案

## 项目概述
在本地环境中构建完整的订单创建AI应用，包含对话界面、订单确认页面和MySQL数据库对接。

## 技术栈选择
- **前端界面**: Streamlit（快速构建Web应用）
- **AI对话**: OpenAI GPT API
- **后端API**: FastAPI
- **数据库**: MySQL（通过现有MCP服务器配置）
- **部署**: Docker + 云服务器

## 项目结构
```
order-ai-app/
├── frontend/                 # Streamlit前端
│   ├── app.py               # 主应用文件
│   ├── components/          # 页面组件
│   └── utils/               # 工具函数
├── backend/                 # FastAPI后端
│   ├── main.py             # API服务器
│   ├── models.py           # 数据模型
│   ├── database.py         # 数据库连接
│   └── ai_service.py       # AI服务集成
├── config/                 # 配置文件
│   ├── database.yaml       # 数据库配置
│   └── openai.yaml         # OpenAI配置
└── docker-compose.yml      # 容器化部署
```

## 核心功能实现

### 1. 对话创建订单功能
```python
# 使用OpenAI API实现智能对话
def create_order_conversation(user_message, conversation_history):
    # 构建对话提示词
    prompt = f"""
    你是一个订单创建助手。请帮助用户创建订单。
    需要收集的信息包括：
    - 商品名称
    - 数量
    - 价格
    - 收货地址
    - 客户姓名
    - 联系电话
    
    对话历史：{conversation_history}
    用户消息：{user_message}
    
    请逐步引导用户提供完整信息。
    """
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "system", "content": prompt}]
    )
    
    return response.choices[0].message.content
```

### 2. 订单确认页面
使用Streamlit构建确认界面：
```python
def show_order_confirmation(order_data):
    st.subheader("订单确认")
    
    # 订单信息展示
    col1, col2 = st.columns(2)
    with col1:
        st.write("**商品信息**")
        st.write(f"商品名称：{order_data['product_name']}")
        st.write(f"数量：{order_data['quantity']}")
        st.write(f"单价：¥{order_data['price']}")
        st.write(f"总金额：¥{order_data['total_amount']}")
    
    with col2:
        st.write("**客户信息**")
        st.write(f"客户姓名：{order_data['customer_name']}")
        st.write(f"联系电话：{order_data['phone_number']}")
        st.write(f"收货地址：{order_data['shipping_address']}")
    
    # 确认按钮
    if st.button("确认下单", type="primary"):
        # 调用后台API创建订单
        result = create_order_api(order_data)
        if result['success']:
            st.success(f"订单创建成功！订单号：{result['order_id']}")
        else:
            st.error("订单创建失败，请重试")
    
    if st.button("修改信息"):
        st.session_state.step = "edit"  # 返回编辑状态
```

### 3. MySQL数据库对接
```python
import mysql.connector
from config.database import db_config

def connect_database():
    """连接MySQL数据库"""
    return mysql.connector.connect(
        host=db_config['host'],
        user=db_config['user'],
        password=db_config['password'],
        database=db_config['database']
    )

def create_order_in_db(order_data):
    """在数据库中创建订单"""
    connection = connect_database()
    cursor = connection.cursor()
    
    try:
        query = """
        INSERT INTO orders (product_name, quantity, price, total_amount, 
                          customer_name, shipping_address, phone_number, 
                          status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, 'pending', NOW())
        """
        
        cursor.execute(query, (
            order_data['product_name'],
            order_data['quantity'],
            order_data['price'],
            order_data['quantity'] * order_data['price'],
            order_data['customer_name'],
            order_data['shipping_address'],
            order_data['phone_number']
        ))
        
        connection.commit()
        order_id = cursor.lastrowid
        return {'success': True, 'order_id': order_id}
        
    except Exception as e:
        return {'success': False, 'error': str(e)}
    finally:
        cursor.close()
        connection.close()
```

### 4. 订单查询统计功能
```python
def get_order_statistics(start_date, end_date):
    """获取订单统计信息"""
    connection = connect_database()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # 总订单数和收入
        cursor.execute("""
            SELECT COUNT(*) as total_orders, 
                   SUM(total_amount) as total_revenue,
                   AVG(total_amount) as avg_order_value
            FROM orders 
            WHERE created_at BETWEEN %s AND %s
        """, (start_date, end_date))
        
        stats = cursor.fetchone()
        
        # 订单状态统计
        cursor.execute("""
            SELECT status, COUNT(*) as count
            FROM orders 
            WHERE created_at BETWEEN %s AND %s
            GROUP BY status
        """, (start_date, end_date))
        
        status_stats = cursor.fetchall()
        
        return {
            'success': True,
            'statistics': stats,
            'status_distribution': status_stats
        }
        
    except Exception as e:
        return {'success': False, 'error': str(e)}
    finally:
        cursor.close()
        connection.close()
```

## 部署方案

### 本地开发环境
1. **安装依赖**：
```bash
pip install streamlit fastapi uvicorn mysql-connector-python openai
```

2. **配置环境变量**：
```bash
export OPENAI_API_KEY=your_openai_key
export MYSQL_HOST=rm-bp1263rt7wo9cunk9to.mysql.rds.aliyuncs.com
export MYSQL_USER=dms_user_da08f7b
export MYSQL_PASSWORD=hellO111
export MYSQL_DATABASE=clothing_aifzc
```

3. **启动应用**：
```bash
# 启动后端API
uvicorn backend.main:app --reload

# 启动前端界面
streamlit run frontend/app.py
```

### 生产环境部署
使用Docker容器化部署：
```dockerfile
FROM python:3.9

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501 8000

CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port 8000 & streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0"]
```

## 优势分析

### 本地开发的优势：
1. **完全可控**：无需依赖第三方平台
2. **快速迭代**：本地调试和测试更便捷
3. **成本可控**：按需使用资源，避免平台费用
4. **数据安全**：数据完全掌握在自己手中
5. **灵活扩展**：可根据需求自由定制功能

### 与Coze平台的对比：
| 特性 | 本地方案 | Coze平台 |
|------|----------|----------|
| 控制权 | 完全控制 | 平台限制 |
| 成本 | 按需付费 | 平台费用 |
| 开发速度 | 中等 | 快速 |
| 定制性 | 高 | 有限 |
| 数据安全 | 高 | 平台依赖 |

## 实施步骤

### 第一阶段：核心功能开发（1-2周）
1. 搭建基础项目结构
2. 实现数据库连接和订单CRUD
3. 集成OpenAI对话功能
4. 开发Streamlit前端界面

### 第二阶段：功能完善（1周）
1. 添加订单确认页面
2. 实现统计查询功能
3. 优化用户体验
4. 添加错误处理和日志

### 第三阶段：测试部署（1周）
1. 全面功能测试
2. 性能优化
3. 生产环境部署
4. 监控和运维设置

## 成本估算
- **开发成本**：2-3人周
- **基础设施**：云服务器 + 数据库（约¥200-500/月）
- **API调用**：OpenAI API费用（按使用量计费）

这个方案可以让您快速验证业务需求，后续如果需要迁移到Coze平台，也可以基于这个原型进行适配。