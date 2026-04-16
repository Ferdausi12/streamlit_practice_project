import streamlit as st
from PIL import Image
from api_calling import issue_generator


# tittle section
st.title("Code Debugger")
st.markdown("Upload the image of your code error")
st.divider()



with st.sidebar:
    st.header("Controls")
    
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )
    
    pil_images = []
    for image in images:
        pil_image = Image.open(image)
        pil_images.append(pil_image)
    
    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(images))
            
            for i, image in enumerate(images):
                with col[i]:
                    st.image(image)
                    
                    
    selected_option = st.selectbox(
        "Have you want to solve the problem",
        ("Hints","Solve the problem"),
        index=None
    )

        
    
    pressed = st.button("Click the button to initiate AI",type="primary")
    
if pressed:
    if not images:
        st.error("You must upload 1 image")
    elif not selected_option:
        st.error("You must select an option")
    else:
        with st.container(border=True):
            st.subheader("The Issue")

            with st.spinner("AI is generating your issue..."):
                generated_issue = issue_generator(pil_images, selected_option)
                st.markdown(generated_issue)

        #  Solution section only when full solve selected
        if selected_option == "Solve the problem":
            with st.container(border=True):
                st.subheader("The Solution")

                with st.spinner("AI is generating your solution..."):
                    st.markdown(generated_issue)