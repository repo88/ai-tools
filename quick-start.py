#!/usr/bin/env python3
"""
快速启动脚本 - 订单创建AI应用原型
无需Coze平台，直接在本地运行完整功能
"""

import streamlit as st
import requests
import json
import os
from datetime import datetime

# 模拟AI对话服务（实际使用时替换为OpenAI API）
class AIConversationService:
    def __init__(self):
        self.conversation_history = []
    
    def process_message(self, user_message):
        """处理用户消息，返回AI回复"""
        # 简单的规则引擎模拟AI对话
        if "订单" in user_message or "下单" in user_message:
            if not hasattr(st.session_state, 'order_data'):
                st.session_state.order_data = {}
                return "好的，我来帮您创建订单。请先告诉我您想订购什么商品？"
            
            order_data = st.session_state.order_data
            
            if 'product_name' not in order_data:
                if "商品" in user_message or "产品" in user_message:
                    # 提取商品名称
                    product_name = user_message.replace("商品", "").replace("产品", "").strip()
                    order_data['product_name'] = product_name
                    return f"好的，商品名称是：{product_name}。请问需要订购多少数量？"
                else:
                    return "请告诉我您想订购什么商品？"
            
            elif 'quantity' not in order_data:
                if any(char.isdigit() for char in user_message):
                    # 提取数量
                    quantity = ''.join(filter(str.isdigit, user_message))
                    order_data['quantity'] = int(quantity) if quantity else 1
                    return f"数量：{order_data['quantity']}。请问单价是多少？"
                else:
                    return "请告诉我需要订购的数量？"
            
            elif 'price' not in order_data:
                if any(char.isdigit() for char in user_message):
                    # 提取价格
                    price_str = ''.join(filter(lambda x: x.isdigit() or x == '.', user_message))
                    order_data['price'] = float(price_str) if price_str else 0
                    order_data['total_amount'] = order_data['quantity'] * order_data['price']
                    return f"单价：¥{order_data['price']}，总金额：¥{order_data['total_amount']}。请提供收货地址？"
                else:
                    return "请告诉我商品单价？"
            
            elif 'shipping_address' not in order_data:
                order_data['shipping_address'] = user_message
                return f"收货地址：{user_message}。请提供客户姓名和联系电话？"
            
            elif 'customer_name' not in order_data:
                order_data['customer_name'] = user_message
                return f"客户姓名：{user_message}。请提供联系电话？"
            
            elif 'phone_number' not in order_data:
                order_data['phone_number'] = user_message
                st.session_state.show_confirmation = True
                return "信息收集完成！请查看下方的订单确认页面。"
        
        return "我主要帮助创建订单。请告诉我您想订购什么商品？"

# 模拟后台API服务
class OrderAPIService:
    def __init__(self):
        self.base_url = "http://localhost:8000/api"  # 假设后端API运行在8000端口
    
    def create_order(self, order_data):
        """创建订单API调用"""
        try:
            # 模拟API调用
            response = {
                'success': True,
                'order_id': f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}",
                'message': '订单创建成功',
                'created_at': datetime.now().isoformat()
            }
            return response
        except Exception as e:
            return {'success': False, 'error': str(e)}

def main():
    st.set_page_config(
        page_title="智能订单助手",
        page_icon="🛒",
        layout="wide"
    )
    
    st.title("🛒 智能订单助手")
    st.markdown("基于AI的订单创建系统 - 本地原型版本")
    
    # 初始化会话状态
    if 'conversation' not in st.session_state:
        st.session_state.conversation = []
        st.session_state.ai_service = AIConversationService()
        st.session_state.api_service = OrderAPIService()
        st.session_state.show_confirmation = False
    
    # 侧边栏 - 功能导航
    st.sidebar.title("功能菜单")
    menu_option = st.sidebar.radio("选择功能", ["创建订单", "订单查询", "数据统计"])
    
    if menu_option == "创建订单":
        show_order_creation()
    elif menu_option == "订单查询":
        show_order_query()
    elif menu_option == "数据统计":
        show_statistics()
    
    # 页脚信息
    st.sidebar.markdown("---")
    st.sidebar.info("本地原型版本 - 基于Streamlit构建")

def show_order_creation():
    """显示订单创建界面"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("💬 订单创建对话")
        
        # 对话历史显示
        chat_container = st.container()
        with chat_container:
            for msg in st.session_state.conversation:
                if msg['role'] == 'user':
                    st.markdown(f"**您**: {msg['content']}")
                else:
                    st.markdown(f"**助手**: {msg['content']}")
        
        # 用户输入
        user_input = st.text_input("请输入您的需求：", key="user_input")
        
        if st.button("发送") or user_input:
            if user_input.strip():
                # 添加用户消息到对话历史
                st.session_state.conversation.append({'role': 'user', 'content': user_input})
                
                # 获取AI回复
                ai_response = st.session_state.ai_service.process_message(user_input)
                st.session_state.conversation.append({'role': 'assistant', 'content': ai_response})
                
                # 清空输入框
                st.experimental_rerun()
    
    with col2:
        st.subheader("📋 当前订单信息")
        
        if hasattr(st.session_state, 'order_data') and st.session_state.order_data:
            order_data = st.session_state.order_data
            
            for key, value in order_data.items():
                st.write(f"**{key}**: {value}")
            
            if st.session_state.show_confirmation:
                st.success("✅ 信息收集完成！")
                if st.button("显示确认页面"):
                    show_confirmation_page(order_data)
        else:
            st.info("请通过对话提供订单信息")

def show_confirmation_page(order_data):
    """显示订单确认页面"""
    st.subheader("✅ 订单确认")
    
    # 订单信息卡片
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 商品信息")
        st.info(f"""
        **商品名称**: {order_data.get('product_name', '未填写')}
        **数量**: {order_data.get('quantity', 0)}
        **单价**: ¥{order_data.get('price', 0)}
        **总金额**: ¥{order_data.get('total_amount', 0)}
        """)
    
    with col2:
        st.markdown("### 客户信息")
        st.info(f"""
        **客户姓名**: {order_data.get('customer_name', '未填写')}
        **联系电话**: {order_data.get('phone_number', '未填写')}
        **收货地址**: {order_data.get('shipping_address', '未填写')}
        """)
    
    # 确认操作
    st.markdown("---")
    col_confirm, col_edit = st.columns(2)
    
    with col_confirm:
        if st.button("📦 确认下单", type="primary", use_container_width=True):
            result = st.session_state.api_service.create_order(order_data)
            if result['success']:
                st.success(f"🎉 订单创建成功！订单号：{result['order_id']}")
                # 清空会话状态
                if hasattr(st.session_state, 'order_data'):
                    del st.session_state.order_data
                st.session_state.show_confirmation = False
                st.session_state.conversation = []
            else:
                st.error(f"❌ 订单创建失败：{result.get('error', '未知错误')}")
    
    with col_edit:
        if st.button("✏️ 修改信息", use_container_width=True):
            st.session_state.show_confirmation = False
            st.experimental_rerun()

def show_order_query():
    """显示订单查询界面"""
    st.subheader("🔍 订单查询")
    
    st.info("这是订单查询功能的演示界面")
    
    # 模拟查询表单
    with st.form("query_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            customer_name = st.text_input("客户姓名")
            start_date = st.date_input("开始日期")
        
        with col2:
            order_id = st.text_input("订单号")
            end_date = st.date_input("结束日期")
        
        submitted = st.form_submit_button("查询订单")
        
        if submitted:
            # 模拟查询结果
            st.success("查询完成！")
            
            # 显示模拟数据
            sample_orders = [
                {"order_id": "ORD20241004213001", "product_name": "智能手机", "status": "已完成", "total_amount": 2999},
                {"order_id": "ORD20241004201522", "product_name": "笔记本电脑", "status": "配送中", "total_amount": 5999},
                {"order_id": "ORD20241004184533", "product_name": "无线耳机", "status": "待处理", "total_amount": 399}
            ]
            
            for order in sample_orders:
                with st.expander(f"订单 {order['order_id']} - {order['product_name']}"):
                    st.write(f"状态: {order['status']}")
                    st.write(f"金额: ¥{order['total_amount']}")

def show_statistics():
    """显示数据统计界面"""
    st.subheader("📊 数据统计")
    
    st.info("这是数据统计功能的演示界面")
    
    # 统计卡片
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("总订单数", "156", "12%")
    
    with col2:
        st.metric("总收入", "¥289,450", "8%")
    
    with col3:
        st.metric("平均订单价值", "¥1,855", "5%")
    
    with col4:
        st.metric("完成率", "89%", "3%")
    
    # 图表区域
    st.markdown("### 订单趋势")
    
    # 模拟图表数据
    import pandas as pd
    import numpy as np
    
    dates = pd.date_range(start='2024-09-01', end='2024-10-04', freq='D')
    orders = np.random.randint(5, 20, size=len(dates))
    revenue = orders * np.random.randint(100, 2000, size=len(dates))
    
    chart_data = pd.DataFrame({
        '日期': dates,
        '订单数': orders,
        '收入': revenue
    })
    
    st.line_chart(chart_data.set_index('日期')['订单数'])
    st.bar_chart(chart_data.set_index('日期')['收入'])

if __name__ == "__main__":
    main()