import streamlit as st
import pandas as pd
import os
import time
from datetime import datetime

# ==========================================
# 1. 页面配置
# ==========================================
st.set_page_config(
    page_title="RoboPrompt 助手",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. 注入“可爱机器人” CSS (卡通科技感)
# ==========================================
def use_robot_css():
    st.markdown("""
        <style>
        /* 引入圆润的字体 (Nunito - 像果冻一样的字体) */
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap');
        
        /* 1. 全局背景：淡蓝色的科技网格 */
        .stApp {
            background-color: #F0F8FF; /* 爱丽丝蓝 */
            background-image: radial-gradient(#B0C4DE 1px, transparent 1px);
            background-size: 20px 20px; /* 点阵背景 */
            font-family: 'Nunito', sans-serif;
            color: #2c3e50;
        }

        /* 2. 标题样式：像机器人的对话框 */
        .robot-title {
            background-color: #fff;
            border: 3px solid #3498db;
            border-radius: 20px;
            padding: 15px 30px;
            font-size: 2.5rem;
            font-weight: 800;
            color: #3498db;
            text-align: center;
            box-shadow: 5px 5px 0px #2980b9; /* 漫画风格的硬投影 */
            margin-bottom: 10px;
            display: inline-block;
        }
        
        .robot-container {
            text-align: center;
        }

        /* 3. 侧边栏：白色面板 */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 3px solid #E0E0E0;
        }

        /* 4. 卡片 (Expander)：像机器人的显示屏 */
        div[data-testid="stExpander"] {
            background-color: #FFFFFF;
            border: 2px solid #BDC3C7;
            border-radius: 15px;
            box-shadow: 0 4px 0px #BDC3C7; /* 底部加厚，像按键 */
            margin-bottom: 20px;
        }
        
        .streamlit-expanderHeader {
            font-weight: 800 !important;
            color: #2c3e50 !important;
            font-size: 1.1rem !important;
        }

        /* 5. 按钮：圆嘟嘟的果冻按钮 */
        div.stButton > button {
            background-color: #3498db; /* 机器人蓝 */
            color: white;
            border: 2px solid #2980b9;
            border-radius: 50px;
            padding: 10px 25px;
            font-weight: 800;
            box-shadow: 0 4px 0px #2980b9; /* 按键立体感 */
            transition: all 0.1s;
        }
        div.stButton > button:hover {
            transform: translateY(2px); /* 按下去的效果 */
            box-shadow: 0 2px 0px #2980b9;
            background-color: #5dade2;
        }
        div.stButton > button:active {
            transform: translateY(4px);
            box-shadow: none;
        }

        /* 6. 输入框：大圆角 */
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {
            background-color: #F7F9F9;
            border: 2px solid #BDC3C7;
            border-radius: 15px;
            color: #34495e;
            font-weight: 600;
        }
        .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
            border-color: #3498db;
        }
        
        /* 顶部装饰条 */
        header[data-testid="stHeader"] {
            background-color: transparent;
        }
        </style>
    """, unsafe_allow_html=True)

use_robot_css()

# ==========================================
# 3. 数据逻辑
# ==========================================
DATA_FILE = "my_prompts.csv"

def load_data():
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=["标题", "分类", "系统指令", "用户指令", "添加时间"])
    return pd.read_csv(DATA_FILE)

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# ==========================================
# 4. 界面主逻辑
# ==========================================
def main():
    df = load_data()

    # --- 标题区 (可爱风) ---
    st.markdown("""
        <div class="robot-container">
            <div class="robot-title">🤖 Robo.Prompt</div>
            <p style="margin-top:10px; font-weight:700; color:#7f8c8d;">哔哔！我是你的灵感管家，随时待命！</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # --- 侧边栏 ---
    with st.sidebar:
        # 放一个可爱的机器人图片
        st.image("https://cdn-icons-png.flaticon.com/512/4712/4712035.png", width=120)
        
        st.markdown("### ⚙️ 写入记忆芯片")
        with st.form("add_form", clear_on_submit=True):
            new_title = st.text_input("给指令起个名", placeholder="例如：翻译机 2000")
            new_tag = st.selectbox("选择功能模块", ["⚡ 通用", "📝 写作芯片", "💻 代码芯片", "🎨 绘图芯片", "🔧 工具"])
            
            st.markdown("---")
            new_system = st.text_area("🧠 机器人大脑 (System)", placeholder="设定我的行为模式...", height=100)
            new_user = st.text_area("🗣️ 输入指令 (User)", placeholder="告诉我做什么...", height=150)
            
            # 使用 container 居中按钮
            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("💾 哔哔！存入数据库")
            
            if submitted and new_title and new_user:
                new_data = {
                    "标题": new_title,
                    "分类": new_tag,
                    "系统指令": new_system,
                    "用户指令": new_user,
                    "添加时间": datetime.now().strftime("%Y-%m-%d")
                }
                df = pd.concat([pd.DataFrame([new_data]), df], ignore_index=True)
                save_data(df)
                st.success("✅ 记忆存储完毕！哔！")
                time.sleep(1)
                st.rerun()

        st.markdown("---")
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📤 导出记忆备份 (.CSV)", csv, "robot_memory.csv", "text/csv")

    # --- 主区域 ---
    
    # 搜索框
    col1, col2 = st.columns([3, 1])
    with col1:
        search_term = st.text_input("🔍 扫描数据库...", placeholder="输入关键词...")
    with col2:
        filter_tag = st.selectbox("📂 筛选模块", ["全部"] + list(df["分类"].unique()) if not df.empty else ["全部"])

    st.markdown("<br>", unsafe_allow_html=True)

    # 数据展示
    if not df.empty:
        filtered_df = df.copy()
        if filter_tag != "全部":
            filtered_df = filtered_df[filtered_df["分类"] == filter_tag]
        if search_term:
            filtered_df = filtered_df[
                filtered_df["标题"].str.contains(search_term, case=False) | 
                filtered_df["用户指令"].str.contains(search_term, case=False)
            ]
        
        for index, row in filtered_df.iterrows():
            # 机器人风格的图标映射
            icon_map = {"⚡ 通用": "🔋", "📝 写作芯片": "✒️", "💻 代码芯片": "💾", "🎨 绘图芯片": "🖍️", "🔧 工具": "🔧"}
            icon = icon_map.get(row['分类'], "🤖")
            
            with st.expander(f"{icon} {row['标题']}"):
                st.markdown(f"**🏷️ 模块:** `{row['分类']}`")
                
                c1, c2 = st.columns(2)
                with c1:
                    st.info(f"**🧠 预设逻辑:**\n\n{row['系统指令'] or '（默认待机）'}")
                with c2:
                    st.warning(f"**🗣️ 触发指令:**\n\n```\n{row['用户指令']}\n```")
                
                if st.button("🗑️ 清除此条记忆", key=f"del_{index}"):
                    df = df.drop(index)
                    save_data(df)
                    st.rerun()
    else:
        st.markdown("""
        <div style="text-align: center; color: #7f8c8d; padding: 50px; border: 2px dashed #BDC3C7; border-radius: 20px;">
            <h3>🤖 内存空空如也...</h3>
            <p>哔哔... 请喂我一些指令！</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()