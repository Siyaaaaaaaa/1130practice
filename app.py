import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- 1. 页面配置 ---
st.set_page_config(page_title="AI 图纸安检员", page_icon="🏗️")
st.title("🏗️ AI 图纸安检员")
st.write("上传一张结构照片或图纸，让 **Gemini 2.5 Pro** 帮你做初步“安检”！")

# --- 2. 安全配置 Keys ---
try:
    api_key = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
except Exception:
    st.error("请在 Secrets 中配置 GOOGLE_API_KEY")
    st.stop()

# --- 3. 文件上传区 (替代了 requests.get) ---
uploaded_file = st.file_uploader("请上传图片...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # --- 4. 图片处理 (知识点：PIL直接读取内存文件) ---
    try:
        image = Image.open(uploaded_file)
        # 在网页上展示图片，use_column_width=True 让图片自适应宽度
        st.image(image, caption='已上传的图片', use_container_width=True)
        
        # --- 5. 召唤 AI 进行分析 ---
        if st.button("🔍 开始结构分析"):
            with st.spinner("AI 正在戴上安全帽观察图片..."):
                try:
                    # 使用你验证过的最强模型
                    model = genai.GenerativeModel('gemini-2.5-pro')
                    
                    # 工程师视角的 Prompt
                    prompt = """
                    请作为一名资深结构工程师，对这张图片进行专业分析：
                    1. 【结构体系】：识别这是什么结构（如框架、剪力墙、悬索、拱桥等）。
                    2. 【受力路径】：简述荷载是如何传递的。
                    3. 【潜在风险】：如果这是一张施工现场图或老化结构图，请指出肉眼可见的隐患（如裂缝、锈蚀、连接不当）。
                    4. 【总结】：用一句话总结该结构的特点。
                    """
                    
                    # 发送请求 (图片 + 文字)
                    response = model.generate_content([prompt, image])
                    
                    # 展示结果
                    st.success("分析完成！")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"分析失败，可能是网络问题或模型限制: {e}")
                    
    except Exception as e:
        st.error("无法读取图片文件，请重试。")