import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="🌟", layout="wide")

st.sidebar.title("Navigation")
st.sidebar.info("Use this panel to explore my portfolio.")
st.sidebar.write("👤 **Name:** John Clyde Perez")
st.sidebar.write("📍 **Location:** Philippines")
st.sidebar.write("💼 **Role:** Student / Developer")

# Social Links
st.sidebar.subheader("📎 Connect")
st.sidebar.write("[GitHub](https://github.com/)")
st.sidebar.write("[LinkedIn](https://linkedin.com/)")

# HEADER
st.title("🌟 My Personal Portfolio")
st.write("Welcome to my Streamlit portfolio! Below you'll learn a bit about me and see some of my work.")

st.image("prof.jpg", use_container_width=True)

# TABS
tab1, tab2, tab3, tab4 = st.tabs(["👤 Autobiography", "💼 Portfolio", "📈 Skills", "📬 Contact"])

# Autobiography
with tab1:
    st.header("👋 About Me")
    st.write("""
    Hello! My name is **John Clyde Perez**, and I'm passionate about technology, creativity,  
    and continuous learning. I love experimenting with programming, building projects, and  
    exploring new tech. My goal is to become a skilled developer and create meaningful software.
    """)

    st.subheader("🎯 Interests")
    st.write("- Programming & Tech")
    st.write("- Game Development (Roblox Studio, Lua)")
    st.write("- Machine Learning & AI")
    st.write("- Web Development")
    st.write("- Problem Solving & Research")

    with st.expander("📜 Fun Facts About Me"):
        st.write("• I enjoy learning new frameworks")
        st.write("• I love solving coding challenges")
        st.write("• I experiment with automation tools")

# Portfolio
with tab2:
    st.header("💼 My Projects")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📘 Streamlit App")
        st.write("A simple interactive app built with Streamlit.")
        st.code("streamlit run app.py")
        st.button("View Project", key="project1")

    with col2:
        st.subheader("🎮 Roblox Game Script")
        st.write("A Roblox game enhancement using LUA scripting.")
        st.code("""
local speed = 16
game.Players.PlayerAdded:Connect(function(plr)
    plr.CharacterAdded:Connect(function(char)
        char.Humanoid.WalkSpeed = speed
    end)
end)
        """)
        st.button("View Project", key="project2")

# SKILLS
with tab3:
    st.header("📈 Skills Overview")

    st.write("### Programming Languages")
    st.progress(0.7) 

    st.write("### Game Development")
    st.progress(0.6)

    st.write("### Web Development")
    st.progress(0.5)

    st.write("### Machine Learning")
    st.progress(0.4)

# CONTACT
with tab4:
    st.header("📬 Contact Me")

    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Message")

    if st.button("Send Message"):
        if name and email and message:
            st.success("✅ Message sent successfully! I will get back to you soon.")
        else:
            st.error("❌ Please fill in all fields before submitting.")


