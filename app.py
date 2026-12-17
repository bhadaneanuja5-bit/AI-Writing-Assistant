
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="centered"
)

st.title("✍️ AI Writing Assistant")
st.write(
    "Create blogs, professional emails, code explanations, "
    "and social media posts with Gemini AI."
)

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.warning(
        "Gemini API key not found. "
        "Please add it to the .env file and restart the app."
    )
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Select task
task = st.selectbox(
    "What would you like to create?",
    [
        "Blog Writing",
        "Email Drafting",
        "Code Explanation",
        "Social Media Post"
    ]
)

# Creativity control
temperature = st.slider(
    "Creativity (temperature)",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1,
    help="Controls the creativity of generated content."
)

# Output format
output_style = st.selectbox(
    "Output format",
    ["Clear paragraphs", "Bullet points", "Step-by-step"]
)

# Task-specific inputs
if task == "Blog Writing":
    user_input = st.text_area(
        "Enter your blog topic",
        placeholder="Example: Benefits of learning Python"
    )
    extra = st.text_input(
        "Target audience (optional)",
        placeholder="Example: Beginners / college students"
    )

elif task == "Email Drafting":
    user_input = st.text_area(
        "Describe the email you want to write",
        placeholder="Example: Request leave for two days"
    )
    extra = st.text_input(
        "Email tone (optional)",
        placeholder="Example: Professional, polite, friendly"
    )

elif task == "Code Explanation":
    user_input = st.text_area(
        "Paste your code here",
        height=220,
        placeholder="Paste Python or another programming language code..."
    )
    extra = st.text_input(
        "Preferred explanation level (optional)",
        placeholder="Example: Beginner-friendly"
    )

else:
    user_input = st.text_area(
        "Enter your post topic or message",
        placeholder="Example: Announcing our college tech event"
    )
    extra = st.text_input(
        "Platform / tone (optional)",
        placeholder="Example: LinkedIn, Instagram / engaging"
    )


# Prompt template function
def build_prompt(task_name, content, extra_detail, style):

    format_instruction = {
        "Clear paragraphs": "Use clear, well-organized paragraphs.",
        "Bullet points": "Present the answer using concise bullet points.",
        "Step-by-step": "Explain the answer in numbered steps."
    }[style]

    templates = {
        "Blog Writing": f"""
        Write a useful and original blog post about: {content}

        Target audience: {extra_detail or 'General readers'}.

        Include:
        - A suitable title
        - Introduction
        - Informative sections
        - Conclusion

        {format_instruction}
        """,

        "Email Drafting": f"""
        Draft a professional email based on this purpose: {content}

        Tone: {extra_detail or 'Professional and polite'}.

        Include:
        - Suitable subject line
        - Email greeting
        - Email body
        - Professional closing

        {format_instruction}
        """,

        "Code Explanation": f"""
        Explain the following code accurately:

        {content}

        Explanation level: {extra_detail or 'Beginner-friendly'}.

        Describe what the code does.
        Explain important lines and concepts.
        Mention possible issues separately.

        {format_instruction}
        """,

        "Social Media Post": f"""
        Create an engaging social media post about: {content}

        Platform and tone: {extra_detail or 'General, engaging tone'}.

        Include:
        - Engaging caption
        - Relevant hashtags

        {format_instruction}
        """
    }

    return templates[task_name]


# Generate content
if st.button("✨ Generate", type="primary", use_container_width=True):

    if not user_input.strip():
        st.error("Please enter the required information first.")

    else:
        prompt = build_prompt(
            task,
            user_input.strip(),
            extra.strip(),
            output_style
        )

        with st.spinner("Gemini is generating your content..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=temperature
                    )
                )

                result = response.text

                if result:
                    st.subheader("Generated Output")
                    st.markdown(result)

                    st.download_button(
                        "⬇️ Download output as TXT",
                        data=result,
                        file_name="ai_writing_output.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                else:
                    st.warning("No text was returned. Please try again.")

            except Exception as error:
                st.error("Content generation failed.")
                st.caption(f"Technical details: {error}")


# Footer
st.divider()

st.caption(
    "AI-generated content may need review. "
    "Check facts and edit the result before using it."
)
