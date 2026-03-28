import os
from dotenv import load_dotenv
import streamlit as st
import streamlit.components.v1 as components

from create_visuals_from_text import CreateVisualsFromText
load_dotenv()

def read_more(text, key, char_limit=120):
    if key not in st.session_state:
        st.session_state[key] = False

    if len(text) <= char_limit:
        st.write(text)
        return

    if st.session_state[key]:
        st.write(text)
        if st.button("Read less", key=f"{key}_less"):
            st.session_state[key] = False
            st.rerun()
    else:
        short_text = text[:char_limit] + "..."
        st.write(short_text)
        if st.button("Read more", key=f"{key}_more"):
            st.session_state[key] = True
            st.rerun()




st.set_page_config(page_title="The Pitch Visualizer", layout="wide")


if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "view" not in st.session_state:
    st.session_state.view = "visuals"

if "response" not in st.session_state:
    st.session_state.response=None


if not st.session_state.submitted:

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown(
            "<h1 style='text-align: center;'>The Pitch Visualizer</h1>",
            unsafe_allow_html=True
        )
        st.markdown(
            "<p style='text-align: center; color: gray;'>Stop Designing. Start Storytelling.</p>",
            unsafe_allow_html=True
        )

else:

    st.markdown(
        "<h2 style='text-align: center;'>The Pitch Visualizer</h2>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align: center; color: gray;'>Stop Designing. Start Storytelling.</p>",
        unsafe_allow_html=True
    )


if not st.session_state.submitted:
    st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        user_input = st.text_input(
            "Enter text",
            placeholder="Enter text",
            label_visibility="collapsed"
        )


        style = st.selectbox(
            "Select style",
            [
                "Hyperrealism",
                "Cinematic",
                "Vintage",
                "Pixar",
                "Sketching",
                "Studio Ghibli",
                "Cyberpunk"
            ]
        )


        st.write('')
        st.write('')

        if st.button("Create Visuals", use_container_width=True):
            st.session_state.submitted = True
            st.session_state.user_input = user_input
            st.session_state.style = style
            st.rerun()


if st.session_state.submitted:

    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    if not st.session_state.response:
        response = CreateVisualsFromText(text=st.session_state.user_input, visual_style=st.session_state.style)
        st.session_state.response = response
        segments = st.session_state.response["segments"]
        prompts = st.session_state.response["generated_prompts"]
        img1_path = st.session_state.response["img_paths"][0]
        img2_path = st.session_state.response["img_paths"][1]
        img3_path = st.session_state.response["img_paths"][2]



    if st.session_state.view == "visuals":


        with col1:
            st.image(img1_path)
            read_more(segments[0], "desc1")

        with col2:
            st.image(img2_path)
            read_more(segments[1], "desc2")

        with col3:
            st.image(img3_path)
            read_more(segments[2], "desc3")

        col1, col2, col3 = st.columns([1, 2, 1])



        with col2:
            st.write('')
            st.write('')
            st.write('')
            st.write('')
            st.write('')
            if st.button("Check Prompts", use_container_width=True):
                st.session_state.view = "prompts"
                st.rerun()


    elif st.session_state.view == "prompts":




        def split_box(segment_text, prompt_text):

            html = f"""
            <html>
            <body style="margin:0;">
                <div style="
                    display:flex;
                    height:520px;
                    border:1px solid #333;
                    border-radius:12px;
                    overflow:hidden;
                    font-family:Arial;
                ">

                    <div style="
                        width:50%;
                        padding:16px;
                        border-right:2px solid #444;
                        overflow-y:auto;
                        background-color:#1e1e1e;
                        color:#e0e0e0;
                    ">
                        <div style="font-weight:bold; margin-bottom:10px; font-size:16px; color:#ffffff;">
                            Segment
                        </div>
                        <div style="font-size:14px; line-height:1.6;">
                            {segment_text}
                        </div>
                    </div>

                    <div style="
                        width:50%;
                        padding:16px;
                        overflow-y:auto;
                        background-color:#0b0f14;
                        color:#ffffff;
                    ">
                        <div style="font-weight:bold; margin-bottom:10px; font-size:16px;">
                            Prompt
                        </div>
                        <div style="font-size:14px; line-height:1.6;">
                            {prompt_text}
                        </div>
                    </div>

                </div>
            </body>
            </html>
            """

            components.html(html, height=540)


        for i, col in enumerate([col1, col2, col3]):
            with col:
                split_box(segments[i], prompts[i])
                st.markdown("<div style='height:80px'></div>", unsafe_allow_html=True)