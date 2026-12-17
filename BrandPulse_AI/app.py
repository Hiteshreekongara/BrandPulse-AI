
import streamlit as st
import pandas as pd

from utils.ai_agent import generate_strategy
from utils.memory import save_memory, get_memory
from utils.database import (
    create_table,
    add_post,
    get_posts,
    add_feedback,
    get_feedback
)

st.set_page_config(
    page_title="BrandPulse AI",
    page_icon="📊",
    layout="wide"
)

create_table()

st.title("🚀 BrandPulse AI")
st.subheader("Self-Learning Content Strategy Agent")
st.write("Analyze content performance and generate smarter marketing strategies using AI.")

# Load saved posts
if "posts" not in st.session_state:
    st.session_state.posts = get_posts()

# Add sample posts if database is empty
if not st.session_state.posts:
    samples = [
        {
            "Platform": "Instagram",
            "Topic": "AI Technology",
            "Likes": 850,
            "Comments": 90,
            "Shares": 120,
            "Reach": 10000
        },
        {
            "Platform": "Instagram",
            "Topic": "Product Promotion",
            "Likes": 300,
            "Comments": 20,
            "Shares": 15,
            "Reach": 8000
        },
        {
            "Platform": "LinkedIn",
            "Topic": "Educational Tips",
            "Likes": 600,
            "Comments": 100,
            "Shares": 80,
            "Reach": 5000
        }
    ]

    for post in samples:
        add_post(post)

    st.session_state.posts = get_posts()

# Add new post
st.header("➕ Add New Content Post")

with st.form("post_form"):
    platform = st.selectbox(
        "Platform",
        ["Instagram", "LinkedIn", "Facebook", "YouTube"]
    )
    topic = st.text_input("Content Topic")
    likes = st.number_input("Likes", min_value=0, step=1)
    comments = st.number_input("Comments", min_value=0, step=1)
    shares = st.number_input("Shares", min_value=0, step=1)
    reach = st.number_input("Reach", min_value=1, step=1)

    submitted = st.form_submit_button("Save Post")

    if submitted:
        if topic.strip():
            post = {
                "Platform": platform,
                "Topic": topic.strip(),
                "Likes": int(likes),
                "Comments": int(comments),
                "Shares": int(shares),
                "Reach": int(reach)
            }

            add_post(post)

            try:
                save_memory(
                    f"On {platform}, {topic} received "
                    f"{likes} likes, {comments} comments, "
                    f"{shares} shares and {reach} reach."
                )
                st.success("Post saved and memory updated!")
            except Exception as e:
                st.warning(f"Post saved, but memory update failed: {e}")

            st.rerun()
        else:
            st.error("Please enter a content topic.")

# Load posts
posts = get_posts()
df = pd.DataFrame(posts)

st.divider()
st.header("📊 Content Performance Dashboard")

if not df.empty:

    df["Interactions"] = (
        df["Likes"] + df["Comments"] + df["Shares"]
    )

    df["Engagement"] = (
        df["Interactions"] / df["Reach"] * 100
    ).round(2)

    total_reach = int(df["Reach"].sum())
    total_interactions = int(df["Interactions"].sum())

    overall_engagement = (
        total_interactions / total_reach * 100
        if total_reach else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Posts", len(df))
    col2.metric("Total Reach", f"{total_reach:,}")
    col3.metric("Engagement Rate", f"{overall_engagement:.2f}%")

    st.subheader("All Content Posts")
    st.dataframe(df, use_container_width=True)

    st.subheader("Engagement by Topic")

    chart_df = df.set_index("Topic")[["Likes", "Comments", "Shares"]]
    st.bar_chart(chart_df)

    reliable_posts = df[df["Reach"] >= 100]

    if not reliable_posts.empty:
        best_post = reliable_posts.loc[
            reliable_posts["Engagement"].idxmax()
        ]

        st.success(
            f"Best performing topic: {best_post['Topic']} "
            f"({best_post['Engagement']:.2f}% engagement)"
        )

# AI Strategy
st.divider()
st.header("🤖 AI Content Strategy")

if st.button("Generate AI Strategy", use_container_width=True):

    with st.spinner("AI is analyzing your content and memories..."):
        try:
            memory = get_memory(
                "Previous content performance and marketing lessons"
            )

            strategy = generate_strategy(
                df.to_string(index=False),
                memory
            )

            st.markdown(strategy)

        except Exception as e:
            st.error(f"Could not generate strategy: {e}")

# Hindsight memory
st.divider()
st.header("🧠 Hindsight Learning Memory")

if st.button("View Stored AI Memories"):

    try:
        memory = get_memory(
            "Previous marketing performance and feedback experiments"
        )

        if memory:
            st.write(memory)
        else:
            st.info("No memories found yet. Add posts or feedback.")

    except Exception as e:
        st.error(f"Memory error: {e}")

# Feedback loop
st.divider()
st.header("🔄 Self-Learning Feedback Loop")

st.write(
    "Record the actual result of an AI recommendation. "
    "BrandPulse AI stores the result for future analysis."
)

with st.form("feedback_form"):

    recommendation = st.text_input(
        "AI Recommendation Tried"
    )

    feedback_platform = st.selectbox(
        "Platform",
        ["Instagram", "LinkedIn", "Facebook", "YouTube"],
        key="feedback_platform"
    )

    feedback_topic = st.text_input(
        "Content Topic",
        key="feedback_topic"
    )

    expected = st.number_input(
        "Expected Engagement Rate (%)",
        min_value=0.0,
        step=0.5
    )

    f_likes = st.number_input(
        "Actual Likes",
        min_value=0,
        step=1
    )

    f_comments = st.number_input(
        "Actual Comments",
        min_value=0,
        step=1
    )

    f_shares = st.number_input(
        "Actual Shares",
        min_value=0,
        step=1
    )

    f_reach = st.number_input(
        "Actual Reach",
        min_value=1,
        step=1
    )

    feedback_submit = st.form_submit_button(
        "Save Learning Result"
    )

    if feedback_submit:

        if recommendation.strip() and feedback_topic.strip():

            actual = (
                (f_likes + f_comments + f_shares)
                / f_reach * 100
            )

            result = (
                "Target Achieved"
                if actual >= expected
                else "Target Not Achieved"
            )

            feedback = {
                "recommendation": recommendation.strip(),
                "platform": feedback_platform,
                "topic": feedback_topic.strip(),
                "expected": float(expected),
                "actual": round(actual, 2),
                "likes": int(f_likes),
                "comments": int(f_comments),
                "shares": int(f_shares),
                "reach": int(f_reach),
                "result": result
            }

            try:
                add_feedback(feedback)

                memory_text = (
                    f"Recommendation: {recommendation}. "
                    f"Platform: {feedback_platform}. "
                    f"Topic: {feedback_topic}. "
                    f"Expected engagement: {expected}%. "
                    f"Actual engagement: {actual:.2f}%. "
                    f"Result: {result}."
                )

                try:
                    save_memory(memory_text)
                    st.success("Feedback saved to database and Hindsight!")
                except Exception:
                    st.warning(
                        "Feedback saved to database, "
                        "but Hindsight memory could not be updated."
                    )

                st.rerun()

            except Exception as e:
                st.error(f"Could not save feedback: {e}")

        else:
            st.error("Enter both recommendation and topic.")

# Learning history
st.divider()
st.header("📚 Learning History")

feedback_df = pd.DataFrame(get_feedback())

if not feedback_df.empty:

    achieved = (
        feedback_df["Result"] == "Target Achieved"
    ).sum()

    not_achieved = (
        feedback_df["Result"] == "Target Not Achieved"
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric("Successful Experiments", int(achieved))
    col2.metric("Unsuccessful Experiments", int(not_achieved))

    st.dataframe(
        feedback_df,
        use_container_width=True
    )

    st.info(
        "These historical results can be retrieved from Hindsight "
        "to help AI generate more informed future recommendations."
    )

else:
    st.info("No experiments recorded yet. Try the feedback form above.")

st.divider()

st.caption(
    "BrandPulse AI | Built with Streamlit, Python, SQLite, "
    "Groq AI and Hindsight Memory"
)
