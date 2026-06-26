import streamlit as st
import os
from PIL import Image


def show_profile():

    if "profile" not in st.session_state:

        st.session_state.profile = {

            "name": "",

            "college": "",

            "branch": "",

            "year": "1st Year",

            "goal": "",

            "theme": "Ocean Blue",

            "avatar": ""

        }

    profile = st.session_state.profile

    st.markdown("""
<div class="main-title">
👤 My Profile
</div>

<div class="sub-title">
Personalize your StudyPilot AI experience
</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    left, right = st.columns([1,2])

    # =====================
    # PROFILE PHOTO
    # =====================

    with left:

        st.markdown("### 👤 Profile Picture")

        avatar = st.file_uploader(

            "Upload Profile Photo",

            type=["png","jpg","jpeg"]

        )

        avatar_path = profile.get("avatar","")

        if avatar is not None:

            os.makedirs("uploads",exist_ok=True)

            avatar_path = os.path.join(
                "uploads",
                "profile.png"
            )

            with open(avatar_path,"wb") as f:

                f.write(avatar.getbuffer())

            profile["avatar"]=avatar_path

            st.success("Profile Photo Uploaded!")

        if os.path.exists(profile.get("avatar","")):

            st.image(
                profile["avatar"],
                width=180
            )

        else:

            st.image(
                "https://cdn-icons-png.flaticon.com/512/847/847969.png",
                width=180
            )

    # =====================
    # DETAILS
    # =====================

    with right:

        name = st.text_input(
            "Full Name",
            profile.get("name","")
        )

        college = st.text_input(
            "College",
            profile.get("college","")
        )

        branch = st.text_input(
            "Branch",
            profile.get("branch","")
        )
                # =====================
        # YEAR
        # =====================

        year_options = [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year"
        ]

        saved_year = profile.get("year", "1st Year")

        if saved_year not in year_options:
            saved_year = "1st Year"

        year = st.selectbox(
            "Year",
            year_options,
            index=year_options.index(saved_year)
        )

        # =====================
        # GOAL
        # =====================

        goal = st.text_area(
            "Your Goal",
            value=profile.get("goal", ""),
            height=120
        )

        # =====================
        # THEME
        # =====================

        theme_options = [
            "Ocean Blue",
            "Purple Night",
            "Forest Green",
            "Sunset Orange"
        ]

        saved_theme = profile.get(
            "theme",
            "Ocean Blue"
        )

        if saved_theme not in theme_options:
            saved_theme = "Ocean Blue"

        theme = st.selectbox(
            "Choose Theme",
            theme_options,
            index=theme_options.index(saved_theme)
        )

        st.markdown("---")

    

        # =====================
        # SAVE
        # =====================

        if st.button(
            "💾 Save Profile"
        ):

            profile["name"] = name
            profile["college"] = college
            profile["branch"] = branch
            profile["year"] = year
            profile["goal"] = goal
            profile["theme"] = theme
            profile["avatar"] = avatar_path

            st.session_state.profile = profile

            st.session_state.theme = theme

            st.success(
                "Profile Saved Successfully!"
            )

            st.rerun()

    st.markdown("---")

    # =====================
    # PROFILE SUMMARY
    # =====================

    st.markdown("## 📋 Profile Summary")

    st.markdown(
        f"""
<div class="glass-card">

<h2>👤 {profile.get('name') or 'Student'}</h2>

<p><b>🏫 College:</b> {profile.get('college') or '-'}</p>

<p><b>💻 Branch:</b> {profile.get('branch') or '-'}</p>

<p><b>🎓 Year:</b> {profile.get('year') or '-'}</p>

<p><b>🎯 Goal:</b> {profile.get('goal') or '-'}</p>

<p><b>🎨 Theme:</b> {profile.get('theme') or 'Ocean Blue'}</p>

</div>
        """,
        unsafe_allow_html=True
    )
