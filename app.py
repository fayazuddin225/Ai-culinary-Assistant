import streamlit as st
from PIL import Image
import os
from chef import ChefAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Culinary Assistant",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Premium Look ---
st.markdown("""
<style>
    /* Global Text and Background */
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }

    /* Force all text to be white-ish by default to ensure visibility on dark bg */
    p, span, label, div[data-testid="stMarkdownContainer"] p {
        color: #e0e0e0 !important;
    }

    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #ffffff !important; /* Changed from red to white as requested */
        font-weight: 600;
    }

    /* Buttons */
    .stButton>button {
        background-color: #ffffff; /* White button */
        color: #000000 !important; /* Black text */
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #e0e0e0;
        transform: translateY(-2px);
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .stButton>button p {
         color: #000000 !important;
    }

    /* Input Fields (Text Area, Inputs) */
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
        color: #ffffff !important;
        background-color: #262730 !important;
        border: 1px solid #4b4b4b !important;
    }
    
    /* Fix weird Streamlit input label colors */
    .stTextInput label, .stTextArea label, .stFileUploader label {
        color: #fafafa !important;
    }

    /* Upload Section Styling */
    .stFileUploader {
        border-radius: 10px;
        border: 2px dashed #4b4b4b;
        padding: 20px;
        text-align: center;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span, section[data-testid="stSidebar"] label {
        color: #d0d7de !important;
    }

    /* Fix invisible black icon on dark background */
    section[data-testid="stSidebar"] img {
        filter: invert(1);
    }

    /* Success/Info boxes */
    .stSuccess, .stInfo {
        background-color: #1f2631 !important;
        border: 1px solid #30363d;
    }
    .stSuccess p, .stInfo p {
        color: #e6edf3 !important;
    }
    
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3448/3448609.png", width=100) # Placeholder or custom logo
    st.title("Settings")
    
    
    # Internal API Key Handling
    api_key = os.getenv("GEMINI_API_KEY")
    
    st.markdown("---")
    st.markdown("### 🧑‍🍳 About")
    st.info(
        "I am an expert AI Culinary Assistant. "
        "Upload a photo of your ingredients, and I'll suggest "
        "practical, halal-friendly recipes for you."
    )
    st.markdown("---")


# --- Main Application ---

st.title("🍳 AI Culinary Assistant")
st.markdown("#### Turn your ingredients into delicious meals in seconds.")

# Input Section
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("1. Upload Ingredients")
    
    # Tabs for Upload vs Camera
    tab1, tab2 = st.tabs(["📂 Upload Image", "📸 Camera"])
    
    image_input = None
    
    with tab1:
        uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "webp"])
        if uploaded_file:
            image_input = Image.open(uploaded_file)
            
    with tab2:
        camera_file = st.camera_input("Take a picture")
        if camera_file:
            image_input = Image.open(camera_file)

    if image_input:
        st.image(image_input, caption="Uploaded Image", use_column_width=True)

with col2:
    st.subheader("2. Get Suggestions")
    
    user_question = st.text_area(
        "Any specific preferences? (Optional)", 
        placeholder="e.g., 'I want something spicy' or 'Make it vegetarian'",
        height=100
    )
    
    analyze_btn = st.button("👨‍🍳 Generate Recipes", use_container_width=True)

    if analyze_btn and image_input:
        if not api_key:
            st.error("Please provide a Google Gemini API Key in the .env file.")
        else:
            with st.spinner("Analyzing ingredients and crafting recipes..."):
                try:
                    chef = ChefAI(api_key=api_key)
                    # Construct prompt based on user input
                    prompt = "What can I cook with this?"
                    if user_question:
                        prompt += f" User preference: {user_question}"
                        
                    response = chef.analyze_image(image_input, user_prompt=prompt)
                    
                    st.success("Analysis Complete!")
                    st.markdown("---")
                    st.markdown(response)
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")
    elif analyze_btn and not image_input:
        st.warning("Please upload an image or take a photo first.")
    else:
        # Placeholder content for initial state
        st.info("👋 Welcome! Show me what's in your fridge, and I'll be your chef.")

