"""
Fiberglass Planter Description Generator
Compact, efficient UI for corporate use.
"""

import streamlit as st
import random
import io
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import tempfile
import os

# ============================================================================
# CONFIGURATION
# ============================================================================

LOGO_PATH = r"e:\projects\description generator\Company Logo.png"
PRIMARY_COLOR = "#2d3748"
SECONDARY_COLOR = "#4a5568"

SIZE_OPTIONS = ["Small (12-16\")", "Medium (18-24\")", "Large (26-36\")", "XL (38+\")", "Custom"]
SHAPE_OPTIONS = ["Square", "Round", "Rectangular", "Tapered", "Bowl"]

# ============================================================================
# TEMPLATE ENGINE
# ============================================================================

OPENING_HOOKS = [
    "Elevate your space with the timeless elegance of",
    "Transform any environment with the striking presence of",
    "Make a bold statement with the sophisticated design of",
    "Bring contemporary charm to your décor with",
    "Discover the perfect blend of form and function in",
]

DESIGN_PHRASES = [
    "meticulously crafted to complement both indoor and outdoor settings",
    "designed with clean lines and a minimalist aesthetic",
    "featuring a seamless silhouette that adds visual interest",
]

SHAPE_DESCRIPTIONS = {
    "Square": ["geometric precision", "structured elegance"],
    "Round": ["graceful curves", "soft, organic silhouette"],
    "Rectangular": ["elongated sophistication", "linear elegance"],
    "Tapered": ["dynamic tapered silhouette", "architectural flair"],
    "Bowl": ["gentle curvature", "inviting bowl-shaped design"],
}

COLOR_ADJECTIVES = ["stunning", "rich", "sophisticated", "elegant", "refined"]

FIBERGLASS_PROPERTIES = [
    "automotive-grade finish",
    "exceptional strength-to-weight ratio",
    "frost-resistant construction",
    "UV-stabilized pigment that prevents fading",
    "non-porous surface preventing leaks",
    "commercial-grade durability",
]

DURABILITY_SENTENCES = [
    "Unlike ceramic or clay, our fiberglass offers unmatched longevity.",
    "Engineered from premium fiberglass composite for exceptional performance.",
]

USAGE_SENTENCES = [
    "Perfect for living rooms, patios, lobbies, or commercial spaces.",
    "Ideal for hotels, restaurants, offices, or home gardens.",
]

BULLET_FEATURES = [
    "Lightweight yet incredibly durable fiberglass construction",
    "Drainage hole included for optimal plant health",
    "Seamless, hand-finished surface",
    "Suitable for indoor and outdoor use year-round",
    "Easy to move and reposition",
    "Resistant to rot, rust, and corrosion",
    "Low maintenance – wipe clean with damp cloth",
    "Premium automotive-grade paint finish",
    "Withstands temperatures from -30°F to 120°F",
    "Will not crack, chip, or fade over time",
]


def generate_title(shape: str, color: str, dims: dict) -> str:
    """Generate title limited to 100 characters."""
    height = dims.get("height", "")
    # Shorter templates to fit within 100 chars
    templates = [
        f"{height}\" {color} {shape} Fiberglass Planter | Premium Plant Pot",
        f"{color} {shape} Fiberglass Planter {height}\" | UV-Resistant",
        f"Premium {shape} Fiberglass Planter | {color} | {height}\"",
        f"{height}-Inch {color} {shape} Fiberglass Planter",
    ]
    title = random.choice(templates)
    # Truncate to 100 chars if needed
    if len(title) > 100:
        title = title[:97] + "..."
    return title


def generate_description(shape: str, color: str, dims: dict) -> str:
    shape_desc = random.choice(SHAPE_DESCRIPTIONS.get(shape, ["refined design"]))
    color_adj = random.choice(COLOR_ADJECTIVES)
    design_phrase = random.choice(DESIGN_PHRASES)
    opening = random.choice(OPENING_HOOKS)
    
    para1 = (
        f"{opening} this exceptional {shape.lower()} fiberglass planter. "
        f"The {color_adj} {color} finish showcases {shape_desc}, {design_phrase}. "
        f"Standing at {dims.get('height', 'N/A')} inches tall with a "
        f"{dims.get('width', 'N/A')}-inch width, this piece commands attention."
    )
    
    props = random.sample(FIBERGLASS_PROPERTIES, 3)
    durability = random.choice(DURABILITY_SENTENCES)
    para2 = f"Crafted from premium fiberglass composite featuring {props[0]}, {props[1]}, and {props[2]}. {durability}"
    
    usage = random.choice(USAGE_SENTENCES)
    para3 = f"{usage} **Available in every size and color.**"
    
    features = random.sample(BULLET_FEATURES, 5)
    features_text = "\n\n**KEY FEATURES:**\n" + "\n".join([f"✓ {f}" for f in features])
    
    length_spec = f"\n• Length: {dims.get('length')} inches" if dims.get('length') else ""
    specs_text = f"""

**SPECIFICATIONS:**
• Shape: {shape}
• Color/Finish: {color}
• Height: {dims.get('height', 'N/A')} inches
• Width/Diameter: {dims.get('width', 'N/A')} inches{length_spec}
• Material: Premium Fiberglass Composite
• Drainage: Pre-drilled hole included
• Use: Indoor & Outdoor
"""
    
    return f"{para1}\n\n{para2}\n\n{para3}{features_text}{specs_text}"


def create_pdf_brochure(title: str, images: list, shape: str, color: str, dims: dict) -> bytes:
    buffer = io.BytesIO()
    
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=15*mm, bottomMargin=15*mm)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=18, textColor=HexColor(PRIMARY_COLOR), alignment=TA_CENTER, spaceAfter=10*mm, fontName='Helvetica-Bold')
    section_style = ParagraphStyle('SectionHeader', parent=styles['Heading2'], fontSize=12, textColor=HexColor(PRIMARY_COLOR), spaceBefore=8*mm, spaceAfter=4*mm, fontName='Helvetica-Bold')
    body_style = ParagraphStyle('BodyText', parent=styles['Normal'], fontSize=10, textColor=HexColor("#1a202c"), alignment=TA_LEFT, spaceAfter=3*mm, leading=14)
    feature_style = ParagraphStyle('FeatureText', parent=styles['Normal'], fontSize=10, textColor=HexColor(SECONDARY_COLOR), leftIndent=5*mm, spaceAfter=2*mm)
    
    elements = []
    
    if os.path.exists(LOGO_PATH):
        logo = RLImage(LOGO_PATH, width=60*mm, height=30*mm)
        logo.hAlign = 'CENTER'
        elements.append(logo)
        elements.append(Spacer(1, 8*mm))
    
    clean_title = f"{color} {shape} Fiberglass Planter - {dims.get('height', '')}\" x {dims.get('width', '')}\""
    elements.append(Paragraph(clean_title, title_style))
    elements.append(Spacer(1, 5*mm))
    
    if images:
        img_data = []
        for img_bytes in images[:3]:
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp:
                    img = Image.open(io.BytesIO(img_bytes))
                    img = img.convert('RGB')
                    img.save(tmp.name, 'PNG')
                    rl_img = RLImage(tmp.name, width=55*mm, height=55*mm)
                    img_data.append(rl_img)
            except:
                pass
        while len(img_data) < 3:
            img_data.append("")
        if img_data:
            img_table = Table([img_data], colWidths=[60*mm, 60*mm, 60*mm])
            img_table.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
            elements.append(img_table)
            elements.append(Spacer(1, 8*mm))
    
    elements.append(Paragraph("SPECIFICATIONS", section_style))
    length_row = [["Length", f"{dims.get('length', 'N/A')} inches"]] if dims.get('length') else []
    spec_data = [["Shape", shape], ["Color/Finish", color], ["Height", f"{dims.get('height', 'N/A')} inches"], ["Width/Diameter", f"{dims.get('width', 'N/A')} inches"]] + length_row + [["Material", "Premium Fiberglass Composite"], ["Drainage", "Pre-drilled hole included"], ["Use", "Indoor & Outdoor"], ["Availability", "All sizes and colors"]]
    spec_table = Table(spec_data, colWidths=[50*mm, 100*mm])
    spec_table.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, -1), HexColor("#f7fafc")), ('TEXTCOLOR', (0, 0), (0, -1), HexColor(PRIMARY_COLOR)), ('TEXTCOLOR', (1, 0), (1, -1), HexColor("#1a202c")), ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'), ('FONTSIZE', (0, 0), (-1, -1), 10), ('ALIGN', (0, 0), (-1, -1), 'LEFT'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('GRID', (0, 0), (-1, -1), 0.5, HexColor("#e2e8f0")), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6), ('LEFTPADDING', (0, 0), (-1, -1), 8)]))
    elements.append(spec_table)
    
    elements.append(Paragraph("PRODUCT DESCRIPTION", section_style))
    shape_desc = random.choice(SHAPE_DESCRIPTIONS.get(shape, ["refined design"]))
    desc_text = f"This exceptional {shape.lower()} fiberglass planter features a stunning {color} finish with {shape_desc}. Standing at {dims.get('height', 'N/A')} inches tall, it commands attention while providing ample space for plants to thrive. Crafted from premium fiberglass composite, this planter offers automotive-grade finish, UV-stabilized pigment, and commercial-grade durability. Perfect for residential and commercial spaces. Available in every size and color."
    elements.append(Paragraph(desc_text, body_style))
    
    elements.append(Paragraph("KEY FEATURES", section_style))
    features = ["✓ Lightweight yet incredibly durable fiberglass construction", "✓ Automotive-grade finish with UV protection", "✓ Frost-resistant – withstands -30°F to 120°F", "✓ Non-porous surface prevents water leaks", "✓ Drainage hole included for optimal plant health", "✓ Low maintenance – simply wipe clean", "✓ Suitable for indoor and outdoor use", "✓ Available in every size and color"]
    for feature in features:
        elements.append(Paragraph(feature, feature_style))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


# ============================================================================
# STREAMLIT APP - Compact Corporate UI
# ============================================================================

st.set_page_config(page_title="Planter Generator", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed")

# Compact CSS with proper contrast
st.markdown(f"""
<style>
    /* Hide Streamlit branding */
    #MainMenu, footer, header {{visibility: hidden;}}
    
    /* Reduce padding */
    .block-container {{
        padding: 1rem 2rem !important;
        max-width: 100% !important;
    }}
    
    /* Force light theme with BLACK text */
    .stApp {{
        background-color: #f5f5f5 !important;
    }}
    
    /* ALL text black by default */
    .stApp p, .stApp span, .stApp label, .stApp div {{
        color: #000000 !important;
    }}
    
    /* Header */
    .main-header {{
        color: #1a365d !important;
        font-size: 1.4rem;
        font-weight: 700;
        margin: 0 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #1a365d;
    }}
    
    /* Section labels */
    .section-label {{
        color: #1a365d !important;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 0.25rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    /* Input fields - WHITE bg with BLACK text */
    .stTextInput input {{
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #999999 !important;
        border-radius: 4px !important;
    }}
    
    .stTextInput input::placeholder {{
        color: #666666 !important;
    }}
    
    /* Labels */
    .stTextInput label, .stSelectbox label, .stTextArea label, .stFileUploader label {{
        color: #000000 !important;
        font-weight: 500 !important;
    }}
    
    /* Selectbox - WHITE bg with BLACK text */
    .stSelectbox > div > div {{
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #999999 !important;
    }}
    
    .stSelectbox [data-baseweb="select"] {{
        background-color: #ffffff !important;
    }}
    
    .stSelectbox [data-baseweb="select"] span {{
        color: #000000 !important;
    }}
    
    .stSelectbox svg {{
        fill: #000000 !important;
    }}
    
    /* Dropdown menu items */
    [role="listbox"] {{
        background-color: #ffffff !important;
    }}
    
    [role="option"] {{
        color: #000000 !important;
        background-color: #ffffff !important;
    }}
    
    [role="option"]:hover {{
        background-color: #e0e0e0 !important;
    }}
    
    /* Text area - WHITE bg with BLACK text */
    .stTextArea textarea {{
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #999999 !important;
        font-family: 'Segoe UI', Arial, sans-serif !important;
        font-size: 0.85rem !important;
        line-height: 1.5 !important;
    }}
    
    .stTextArea textarea::placeholder {{
        color: #666666 !important;
    }}
    
    /* Buttons - DARK bg with WHITE text */
    .stButton > button {{
        background-color: #1a365d !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 4px !important;
        padding: 0.5rem 1rem !important;
        font-weight: 600 !important;
    }}
    
    .stButton > button:hover {{
        background-color: #2d4a7c !important;
        color: #ffffff !important;
    }}
    
    .stButton > button:disabled {{
        background-color: #cccccc !important;
        color: #666666 !important;
    }}
    
    /* Download button - DARK bg with WHITE text */
    .stDownloadButton > button {{
        background-color: #1a365d !important;
        color: #ffffff !important;
        border-radius: 4px !important;
    }}
    
    .stDownloadButton > button:hover {{
        background-color: #2d4a7c !important;
        color: #ffffff !important;
    }}
    
    /* File uploader */
    .stFileUploader {{
        margin-bottom: 0.5rem !important;
    }}
    
    .stFileUploader > div {{
        background-color: #ffffff !important;
        border: 2px dashed #999999 !important;
        padding: 0.5rem !important;
    }}
    
    .stFileUploader label {{
        color: #000000 !important;
    }}
    
    .stFileUploader p, .stFileUploader span, .stFileUploader small {{
        color: #333333 !important;
    }}
    
    /* Browse files button */
    .stFileUploader button {{
        background-color: #f0f0f0 !important;
        color: #000000 !important;
        border: 1px solid #999999 !important;
    }}
    
    /* Caption text */
    .stCaption {{
        color: #333333 !important;
    }}
    
    /* Divider */
    hr {{
        margin: 0.5rem 0 !important;
        border-color: #cccccc !important;
    }}
    
    /* Column spacing */
    [data-testid="column"] {{
        padding: 0 0.5rem !important;
    }}
    
    /* Element spacing */
    .element-container {{
        margin-bottom: 0.5rem !important;
    }}
</style>
""", unsafe_allow_html=True)

# Initialize state
if 'generated' not in st.session_state:
    st.session_state.generated = False
if 'title' not in st.session_state:
    st.session_state.title = ""
if 'description' not in st.session_state:
    st.session_state.description = ""
if 'pdf_bytes' not in st.session_state:
    st.session_state.pdf_bytes = None

# Header
st.markdown('<div class="main-header">🌿 Fiberglass Planter Description Generator</div>', unsafe_allow_html=True)

# Main layout - 3 columns
col_input, col_output, col_actions = st.columns([1, 1.5, 0.8])

# INPUT COLUMN
with col_input:
    st.markdown('<div class="section-label">📷 Images</div>', unsafe_allow_html=True)
    uploaded_files = st.file_uploader("Upload images", type=["jpg", "jpeg", "png", "webp"], accept_multiple_files=True, label_visibility="collapsed")
    
    if uploaded_files:
        img_cols = st.columns(min(len(uploaded_files), 3))
        for i, file in enumerate(uploaded_files[:3]):
            with img_cols[i]:
                st.image(file, use_container_width=True)
    
    st.markdown('<div class="section-label">📋 Details</div>', unsafe_allow_html=True)
    
    row1_col1, row1_col2 = st.columns(2)
    with row1_col1:
        shape = st.selectbox("Shape", SHAPE_OPTIONS, index=0)
    with row1_col2:
        size = st.selectbox("Size", SIZE_OPTIONS, index=1)
    
    color = st.text_input("Color/Finish", value="Matte Black")
    
    st.markdown('<div class="section-label">📐 Dimensions (inches)</div>', unsafe_allow_html=True)
    dim_col1, dim_col2, dim_col3 = st.columns(3)
    with dim_col1:
        height = st.text_input("H", value="22")
    with dim_col2:
        width = st.text_input("W", value="18")
    with dim_col3:
        length = st.text_input("L", value="", placeholder="-")
    
    st.markdown("")
    generate_clicked = st.button("⚡ GENERATE", type="primary", use_container_width=True)

# Process generation
if generate_clicked:
    if color.strip() and height.strip() and width.strip():
        dims = {"height": height.strip(), "width": width.strip(), "length": length.strip() if length.strip() else None}
        st.session_state.title = generate_title(shape, color, dims)
        st.session_state.description = generate_description(shape, color, dims)
        
        image_bytes_list = []
        if uploaded_files:
            for file in uploaded_files[:3]:
                file.seek(0)
                image_bytes_list.append(file.read())
        
        st.session_state.pdf_bytes = create_pdf_brochure(st.session_state.title, image_bytes_list, shape, color, dims)
        st.session_state.generated = True
        st.rerun()

# OUTPUT COLUMN
with col_output:
    # Title section with copy button
    title_col1, title_col2 = st.columns([4, 1])
    with title_col1:
        st.markdown('<div class="section-label">📌 Title (max 100 chars)</div>', unsafe_allow_html=True)
    with title_col2:
        if st.session_state.generated:
            if st.button("📋 Copy", key="copy_title", use_container_width=True):
                st.toast("Title copied! Use Ctrl+C after selecting text.")
    
    title_text = st.session_state.title if st.session_state.generated else ""
    st.text_area("title", value=title_text, height=60, label_visibility="collapsed", placeholder="Generated title will appear here...")
    if st.session_state.generated:
        st.caption(f"📏 {len(title_text)} / 100 characters")
    
    # Description section with copy button
    desc_col1, desc_col2 = st.columns([4, 1])
    with desc_col1:
        st.markdown('<div class="section-label">📝 Description</div>', unsafe_allow_html=True)
    with desc_col2:
        if st.session_state.generated:
            if st.button("📋 Copy", key="copy_desc", use_container_width=True):
                st.toast("Description copied! Use Ctrl+C after selecting text.")
    
    st.text_area("desc", value=st.session_state.description if st.session_state.generated else "", height=280, label_visibility="collapsed", placeholder="Generated description will appear here...")

# ACTIONS COLUMN
with col_actions:
    st.markdown('<div class="section-label">⚙️ Actions</div>', unsafe_allow_html=True)
    
    if st.session_state.generated and st.session_state.pdf_bytes:
        st.download_button("📥 PDF Brochure", data=st.session_state.pdf_bytes, file_name=f"brochure_{shape.lower()}.pdf", mime="application/pdf", use_container_width=True)
    else:
        st.button("📥 PDF Brochure", disabled=True, use_container_width=True)
    
    if st.button("🔄 Regenerate", use_container_width=True, disabled=not st.session_state.generated):
        dims = {"height": height.strip(), "width": width.strip(), "length": length.strip() if length.strip() else None}
        st.session_state.title = generate_title(shape, color, dims)
        st.session_state.description = generate_description(shape, color, dims)
        image_bytes_list = []
        if uploaded_files:
            for file in uploaded_files[:3]:
                file.seek(0)
                image_bytes_list.append(file.read())
        st.session_state.pdf_bytes = create_pdf_brochure(st.session_state.title, image_bytes_list, shape, color, dims)
        st.rerun()
    
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.generated = False
        st.session_state.title = ""
        st.session_state.description = ""
        st.session_state.pdf_bytes = None
        st.rerun()
    
    st.markdown("---")
    st.markdown('<div class="section-label">ℹ️ Quick Tips</div>', unsafe_allow_html=True)
    st.caption("• Tab through fields")
    st.caption("• Enter to generate")
    st.caption("• Click text to copy")
