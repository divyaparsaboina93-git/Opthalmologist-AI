# ==============================
# INSTALL DEPENDENCIES
# ==============================

# ==============================
# IMPORTS
# ==============================
import gradio as gr
from google import genai
from PIL import Image
import tempfile
import os

# ==============================
# GEMINI CLIENT
# ==============================
client = genai.Client(
    api_key="AIzaSyAaKZj3HDiFx-C8Th94IPipPk0U8Goi4nU"
)

# ==============================
# AI FUNCTION
# ==============================
def eye_ai(image, symptoms, severity, prompt):

    if image is None:
        return "⚠️ Please upload or capture an eye image."

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    image.save(temp_file.name)

    uploaded_file = client.files.upload(file=temp_file.name)

    system_prompt = f"""
You are an expert Ophthalmologist AI assistant.

Symptoms: {symptoms}
Severity: {severity}/10
User description: {prompt}

Respond in this format:

1. Observations
2. Possible Conditions
3. Risk Level
4. Eye Care Advice
5. When To See Doctor Urgently

Do NOT provide final diagnosis.
Educational use only.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[uploaded_file, system_prompt]
    )

    os.remove(temp_file.name)

    return response.text


# ==============================
# UPDATED CSS
# ==============================
custom_css = """
html, body {
    height: 100%;
    margin: 0;
    padding: 0;
    overflow-y: auto !important;
    background: linear-gradient(135deg, #21f3f3, #dffefe);
    font-family: Arial, sans-serif;
}

/* Main Container */
.gradio-container {
    max-width: 100% !important;
    min-height: 100vh !important;
    padding: 25px;
    background: rgba(255,255,255,0.35);
    backdrop-filter: blur(8px);
}

/* Headings */
h1, h2, h3 {
    color: #045d75 !important;
    text-align: center;
}

/* Inputs */
textarea, input {
    background: white !important;
    border-radius: 12px !important;
    border: 2px solid #21f3f3 !important;
    color: #033b4a !important;
}

/* Buttons */
button {
    background: #21f3f3 !important;
    color: #033b4a !important;
    border-radius: 12px !important;
    border: none !important;
    padding: 12px 18px !important;
    font-size: 16px !important;
    font-weight: bold !important;
    transition: 0.3s ease;
}

button:hover {
    background: #12dede !important;
    transform: scale(1.03);
}

/* Upload Area */
#eye_upload {
    border: 3px dashed #21f3f3 !important;
    border-radius: 18px !important;
    background: rgba(255,255,255,0.75) !important;
    padding: 12px !important;
}

/* Webcam + Upload Icons */
#eye_upload button svg {
    display: block !important;
    color: white !important;
    fill: white !important;
    width: 20px !important;
    height: 20px !important;
}

/* Labels */
label {
    color: #045d75 !important;
    font-weight: bold !important;
}

/* ==============================
   FIX SELECTABLE CIRCLE OPTIONS
============================== */

/* Radio/Checkbox Circle */
input[type="checkbox"] {
    appearance: none;
    -webkit-appearance: none;
    width: 18px;
    height: 18px;
    border: 2px solid #21f3f3;
    border-radius: 50%;
    background-color: white;
    cursor: pointer;
    position: relative;
    margin-right: 10px;
}

/* Selected Circle Dot */
input[type="checkbox"]:checked::before {
    content: "";
    width: 10px;
    height: 10px;
    background: #21f3f3;
    border-radius: 50%;
    position: absolute;
    top: 2px;
    left: 2px;
}

/* Checkbox Area */
.gr-checkbox {
    background: rgba(255,255,255,0.45) !important;
    padding: 10px !important;
    border-radius: 12px !important;
}

/* Output Box */
textarea {
    max-height: 500px !important;
    overflow-y: auto !important;
}

/* Smooth Scroll */
* {
    scroll-behavior: smooth;
}
"""

# ==============================
# UI
# ==============================
with gr.Blocks(
    title="Ophthalmologist AI",
    css=custom_css
) as demo:

    gr.Markdown("""
    # 👁️ Ophthalmologist AI Vision Assistant
    ### 🏥 AI Eye Analysis System (Educational Use Only)
    """)

    # IMAGE INPUT
    image = gr.Image(
        label="📤 Upload Eye Image  |  📷 Open Webcam",
        type="pil",
        sources=["upload", "webcam"],
        elem_id="eye_upload"
    )

    # SYMPTOMS
    symptoms = gr.CheckboxGroup(
        choices=[
            "Redness",
            "Pain",
            "Blurred Vision",
            "Dryness",
            "Itching",
            "Swelling",
            "Watering",
            "Light Sensitivity"
        ],
        label="Select Symptoms"
    )

    # SEVERITY
    severity = gr.Slider(
        minimum=1,
        maximum=10,
        value=5,
        step=1,
        label="Severity Level"
    )

    # DESCRIPTION
    prompt = gr.Textbox(
        label="Describe Your Eye Problem",
        placeholder="Example: burning sensation, blurry vision..."
    )

    # BUTTON
    analyze_btn = gr.Button("🔍 Analyze Eye Condition")

    # OUTPUT
    output = gr.Textbox(
        label="AI Ophthalmologist Report",
        lines=25
    )

    # BUTTON ACTION
    analyze_btn.click(
        fn=eye_ai,
        inputs=[image, symptoms, severity, prompt],
        outputs=output
    )

# ==============================
# LAUNCH
# ==============================
demo.launch(
    share=True,
    inbrowser=True
)