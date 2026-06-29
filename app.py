import streamlit as st

st.title("IT Asset Hardware Detection")
st.write("Hello! Streamlit is working.")
import streamlit as st
from ultralytics import YOLO
from PIL import Image
import tempfile

# Load model
model = YOLO("D:/Internship-aiml/IT_Asset_Detection/best.pt")

st.title("IT Asset Hardware Detection")

st.write("Upload an image to detect hardware assets.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    # Save uploaded image temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        image.save(tmp.name)

        # Prediction
        results = model(tmp.name)

    # Plot prediction
    result_image = results[0].plot()

    st.image(
        result_image,
        caption="Detected Objects",
        use_container_width=True
    )

    st.success("Detection Completed!")