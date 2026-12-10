
import streamlit as st

from prompts import build_prompt
from ai_engine import generate_content


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="wide"
)


# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #6C63FF;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 17px;
    margin-bottom: 30px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    background-color: #6C63FF;
    color: white;
    font-weight: bold;
    height: 45px;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# HEADER
# -------------------------------

st.markdown(
    '<div class="main-title">✍️ AI Writing Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent assistant for blogs, emails, code and social media'
    '</div>',
    unsafe_allow_html=True
)


# -------------------------------
# SIDEBAR SETTINGS
# -------------------------------

st.sidebar.title("⚙️ Settings")

provider = st.sidebar.selectbox(
    "Choose AI Provider",
    ["Gemini", "OpenAI"]
)

mode = st.sidebar.selectbox(
    "Choose Writing Mode",
    [
        "Blog Writer",
        "Email Drafter",
        "Code Explainer",
        "Social Media Writer"
    ]
)

tone = st.sidebar.selectbox(
    "Select Writing Tone",
    [
        "Professional",
        "Formal",
        "Informal",
        "Friendly",
        "Creative",
        "Educational",
        "Persuasive"
    ]
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1,
    help="Lower values produce more focused responses. "
         "Higher values allow more variation."
)

length = st.sidebar.selectbox(
    "Output Length",
    [
        "Short",
        "Medium",
        "Long"
    ],
    index=1
)

output_format = st.sidebar.selectbox(
    "Output Format",
    [
        "Markdown",
        "Plain Text",
        "Bullet Points",
        "Structured Sections"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Tip: Use a lower temperature for code explanations "
    "and a higher temperature for creative writing."
)


# -------------------------------
# MAIN INPUT AREA
# -------------------------------

st.subheader(f"📝 {mode}")

if mode == "Code Explainer":

    user_input = st.text_area(
        "Paste your programming code here",
        height=250,
        placeholder="Paste Python, C, C++ or Java code..."
    )

else:

    user_input = st.text_area(
        "What would you like the AI to write?",
        height=180,
        placeholder="Enter your topic or instructions here..."
    )


custom_prompt = st.text_input(
    "Additional Instructions (Optional)",
    placeholder="Example: Include real-world examples..."
)


# -------------------------------
# GENERATE BUTTON
# -------------------------------

if st.button("✨ Generate Content"):

    if not user_input.strip():

        st.warning("Please enter some content or instructions.")

    else:

        prompt = build_prompt(
            mode=mode,
            user_input=user_input,
            tone=tone,
            length=length,
            output_format=output_format,
            custom_prompt=custom_prompt
        )

        with st.spinner("AI is generating your content..."):

            try:

                result = generate_content(
                    prompt=prompt,
                    provider=provider,
                    temperature=temperature
                )

                st.session_state["generated_content"] = result
                st.session_state["generated_mode"] = mode

            except Exception as error:

                st.error(str(error))


# -------------------------------
# DISPLAY GENERATED CONTENT
# -------------------------------

if st.session_state.get("generated_content"):

    st.markdown("---")

    st.subheader("🎯 Generated Result")

    st.markdown(
        st.session_state["generated_content"]
    )

    st.download_button(
        label="⬇️ Download as Markdown",
        data=st.session_state["generated_content"],
        file_name="ai_generated_content.md",
        mime="text/markdown"
    )

    st.download_button(
        label="⬇️ Download as Text",
        data=st.session_state["generated_content"],
        file_name="ai_generated_content.txt",
        mime="text/plain"
    )


# -------------------------------
# FOOTER
# -------------------------------

st.markdown("---")

st.markdown(
    "<center>Built with Python, Streamlit and Generative AI</center>",
    unsafe_allow_html=True
)
