
import streamlit as st
from src.pipeline.pipeline import run_research_pipeline



# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔍",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
    .main-title {
        font-size: 38px;
        font-weight: 700;
        color: #4F8BF9;
        text-align: center;
    }

    .sub-title {
        text-align: center;
        color: gray;
        font-size: 17px;
        margin-bottom: 30px;
    }

    .report-box {
        padding: 20px;
        border-radius: 10px;
        background-color: rgba(128,128,128,0.08);
    }
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">🔍 AI Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Multi-Agent Research Pipeline | Search • Read • Write • Critique'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# User input
st.subheader("📝 Research Topic")

topic = st.text_input(
    "Enter the topic you want to research",
    placeholder="e.g. Impact of Generative AI on Software Engineering"
)

run_button = st.button(
    "🚀 Start Research",
    type="primary",
    use_container_width=True
)


# Run pipeline
if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        try:
            with st.spinner("Initializing research agents..."):

                progress = st.progress(0)

                status = st.empty()

                # Step 1: Search Agent
                status.info("🔎 Step 1/4: Searching for relevant information...")
                progress.progress(10)

                result = run_research_pipeline(topic)

                progress.progress(100)
                status.success("Research pipeline completed successfully!")

                st.session_state["research_result"] = result
                st.session_state["research_topic"] = topic

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")


# Display results
if "research_result" in st.session_state:

    result = st.session_state["research_result"]

    st.divider()

    st.header("📊 Research Results")

    st.caption(
        f"Research Topic: {st.session_state['research_topic']}"
    )

    # Final report
    st.subheader("📄 Final Research Report")

    report = result["report"]

    if hasattr(report, "content"):
        report = report.content

    st.markdown(
        f'<div class="report-box">{report}</div>',
        unsafe_allow_html=True
    )

    st.download_button(
        label="⬇️ Download Report",
        data=str(report),
        file_name="research_report.md",
        mime="text/markdown"
    )

    # Detailed outputs
    st.divider()

    st.subheader("🔍 Pipeline Execution Details")

    with st.expander("1. Search Agent Results", expanded=False):
        st.markdown(result["search_results"])

    with st.expander("2. Reader Agent - Scraped Content", expanded=False):
        st.markdown(result["scraped_content"])

    with st.expander("3. Writer Agent - Draft Report", expanded=False):
        st.write(result["report"])

    with st.expander("4. Critic Agent - Review & Feedback", expanded=True):
        st.write(result["feedback"])


# Footer
st.divider()

st.caption(
    "Powered by LangChain / LangGraph and Streamlit"
)
