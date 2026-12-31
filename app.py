
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Bloom | AI Content Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root {
  --ink: #25213b;
  --muted: #77738c;
  --pink: #f46f9b;
  --purple: #8067e8;
  --blue: #6a9ff4;
  --mint: #65cbb4;
}
html, body, [class*="css"] {
  font-family: 'DM Sans', sans-serif;
}
.stApp {
  background:
    radial-gradient(circle at 8% 4%, rgba(255,190,213,.42), transparent 25%),
    radial-gradient(circle at 92% 12%, rgba(183,201,255,.48), transparent 27%),
    linear-gradient(135deg, #fff9fc 0%, #f8f7ff 48%, #f2fbff 100%);
  color: var(--ink);
}
.block-container {
  max-width: 1180px;
  padding-top: 2rem;
  padding-bottom: 3rem;
}
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #30294f 0%, #51417c 58%, #65518e 100%);
}
[data-testid="stSidebar"] * {
  color: #fff !important;
}
[data-testid="stSidebar"] .stCaption {
  color: #ded7f5 !important;
}
.hero {
  padding: 2.2rem 2.4rem;
  border-radius: 28px;
  color: white;
  background: linear-gradient(115deg, #6c5ce7 0%, #9a69df 48%, #f17ca8 100%);
  box-shadow: 0 18px 45px rgba(112, 88, 190, .20);
  position: relative;
  overflow: hidden;
  margin-bottom: 1.5rem;
}
.hero:after {
  content: "✦";
  position: absolute;
  right: 35px;
  top: -42px;
  font-size: 180px;
  color: rgba(255,255,255,.13);
}
.hero-kicker {
  font-size: .78rem;
  letter-spacing: .18em;
  font-weight: 800;
  opacity: .88;
}
.hero h1 {
  color: white;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.2rem, 5vw, 3.5rem);
  margin: .5rem 0 .4rem;
}
.hero p {
  color: rgba(255,255,255,.9);
  font-size: 1.02rem;
  max-width: 650px;
  margin: 0;
}
.section-title {
  font-family: 'Playfair Display', serif;
  font-size: 1.65rem;
  font-weight: 700;
  color: #30294f;
}
.subtle {
  color: #77738c;
  font-size: .94rem;
}
.agent-card {
  background: rgba(255,255,255,.82);
  border: 1px solid rgba(129,111,190,.14);
  border-radius: 18px;
  padding: 17px 16px;
  min-height: 135px;
  box-shadow: 0 8px 25px rgba(66,55,112,.055);
}
.agent-icon {
  font-size: 1.55rem;
}
.agent-name {
  font-weight: 800;
  color: #30294f;
  margin: 8px 0 4px;
}
.agent-desc {
  color: #77738c;
  font-size: .83rem;
  line-height: 1.4;
}
.info-pill {
  display: inline-block;
  border-radius: 100px;
  padding: 6px 12px;
  background: #f0edff;
  color: #6652bd;
  font-weight: 700;
  font-size: .78rem;
}
div[data-testid="stForm"] {
  background: rgba(255,255,255,.88);
  border: 1px solid #ece8fa;
  border-radius: 22px;
  padding: 1.35rem 1.4rem;
  box-shadow: 0 12px 35px rgba(66,55,112,.07);
}
.stButton > button, .stFormSubmitButton > button {
  border: 0 !important;
  border-radius: 13px !important;
  color: white !important;
  font-weight: 800 !important;
  background: linear-gradient(100deg, #7664e8, #e978a5) !important;
  padding: .72rem 1.2rem !important;
  box-shadow: 0 8px 20px rgba(132,98,208,.22);
}
.stDownloadButton > button {
  border-radius: 12px !important;
  border: 1px solid #d9d0fb !important;
  color: #6551bd !important;
  background: #f7f4ff !important;
  font-weight: 700 !important;
}
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div,
textarea {
  border-radius: 12px !important;
  border-color: #ded8f2 !important;
}
.result-wrap {
  background: rgba(255,255,255,.9);
  border: 1px solid #ebe6fa;
  border-radius: 22px;
  padding: 1.4rem 1.6rem;
  box-shadow: 0 12px 35px rgba(66,55,112,.06);
}
footer, #MainMenu {
  visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("## ✦ BLOOM STUDIO")
    st.caption("Your AI-powered research workspace")
    st.markdown("---")
    st.markdown("### Your creative crew")
    st.markdown("🔎 **Researcher**  \nFinds useful sources and insights")
    st.markdown("🧭 **Strategist**  \nBuilds the article structure")
    st.markdown("✍️ **Writer**  \nCreates the first full draft")
    st.markdown("🪄 **Editor**  \nReviews clarity and factual claims")
    st.markdown("🚀 **SEO expert**  \nPrepares search-friendly metadata")
    st.markdown("---")
    st.caption("Built with CrewAI · Streamlit · CI/CD")

# HERO
st.markdown("""
<div class="hero">
  <div class="hero-kicker">RESEARCH • CREATE • REFINE</div>
  <h1>Ideas into impact.</h1>
  <p>Meet your five-agent content crew. Turn one topic into a researched,
  structured, reviewed article with an SEO-ready report.</p>
</div>
""", unsafe_allow_html=True)

# AGENT CARDS
st.markdown(
    '<div class="section-title">Your AI creative team</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="subtle">Five specialists, one polished result.</p>',
    unsafe_allow_html=True
)

agents = [
    ("🔎", "Research Agent", "Collects relevant information and source links."),
    ("🧭", "Content Strategist", "Plans the audience, outline and flow."),
    ("✍️", "Content Writer", "Turns research into a readable article."),
    ("🪄", "Editor & Fact-Checker", "Improves writing and flags unsupported claims."),
    ("🚀", "SEO Agent", "Creates title, description, keywords and headings."),
]

cols = st.columns(5)
for col, (icon, name, desc) in zip(cols, agents):
    with col:
        st.markdown(
            f'<div class="agent-card">'
            f'<div class="agent-icon">{icon}</div>'
            f'<div class="agent-name">{name}</div>'
            f'<div class="agent-desc">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

st.write("")

left, right = st.columns([1.45, 1], gap="large")

# INPUT FORM
with left:
    st.markdown(
        '<div class="section-title">Start creating</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p class="subtle">Tell the crew what you want to explore.</p>',
        unsafe_allow_html=True
    )

    with st.form("content_form"):
        topic = st.text_area(
            "Your research topic",
            placeholder="e.g. Impact of Artificial Intelligence in Healthcare",
            height=105,
        )

        c1, c2 = st.columns(2)

        with c1:
            audience = st.selectbox(
                "Who is this for?",
                [
                    "Students",
                    "General readers",
                    "Professionals",
                    "Business owners",
                    "Researchers"
                ]
            )

        with c2:
            tone = st.selectbox(
                "Writing style",
                [
                    "Simple and clear",
                    "Informative",
                    "Professional",
                    "Academic",
                    "Friendly"
                ]
            )

        submitted = st.form_submit_button(
            "✦ Generate my content report",
            use_container_width=True
        )

# WORKFLOW CARD
with right:
    st.markdown(
        '<div class="section-title">How it works</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="result-wrap">
      <div class="info-pill">YOUR WORKFLOW</div>
      <p style="margin-top:16px">
        <b>01 · Discover</b><br>
        <span class="subtle">Research agent gathers the key information.</span>
      </p>
      <p>
        <b>02 · Organize</b><br>
        <span class="subtle">Strategist creates a clear content plan.</span>
      </p>
      <p>
        <b>03 · Create</b><br>
        <span class="subtle">Writer prepares the complete article.</span>
      </p>
      <p>
        <b>04 · Polish</b><br>
        <span class="subtle">Editor checks quality and claims.</span>
      </p>
      <p style="margin-bottom:0">
        <b>05 · Optimize</b><br>
        <span class="subtle">SEO agent prepares the final package.</span>
      </p>
    </div>
    """, unsafe_allow_html=True)

# GENERATE REPORT
if submitted:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        try:
            from main import run_content_crew

            with st.spinner(
                "Your five AI specialists are collaborating. This can take a few minutes..."
            ):
                result = run_content_crew(topic.strip())

            report = str(result).strip()

            if not report:
                st.error("The agents returned an empty report. Please try again.")
            else:
                st.session_state["latest_report"] = report
                st.session_state["latest_topic"] = topic.strip()

                output_dir = Path("outputs")
                output_dir.mkdir(exist_ok=True)

                (output_dir / "latest_report.md").write_text(
                    report,
                    encoding="utf-8"
                )

                st.success("Your report is ready!")

        except Exception as exc:
            st.error(f"Could not generate the report: {exc}")
            st.info(
                "Please check your API keys in the .env file "
                "and confirm that the required packages are installed."
            )

# FINAL REPORT
if st.session_state.get("latest_report"):
    st.write("")

    st.markdown(
        '<div class="section-title">Your finished report</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Topic: {st.session_state.get('latest_topic', '')}"
    )

    st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
    st.markdown(st.session_state["latest_report"])
    st.markdown('</div>', unsafe_allow_html=True)

    st.download_button(
        "⬇ Download report as Markdown",
        data=st.session_state["latest_report"],
        file_name="ai_content_research_report.md",
        mime="text/markdown",
    )

st.markdown("""
<div style="text-align:center; color:#9892ad;
padding:35px 0 5px; font-size:.82rem">
  Made for curious minds · Bloom AI Content Studio
</div>
""", unsafe_allow_html=True)
