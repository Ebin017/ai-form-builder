import streamlit as st
import json
from services.ocr_service import extract_text_from_file
from services.prompt_builder import build_prompt
from services.extractor import extract_data
from services.validation import validate_fields

st.set_page_config(page_title="AI Form Builder", layout="wide")

st.title("AI-Powered Form Builder")

role = st.sidebar.selectbox(
    "Select Role",
    ["Admin", "User"]
)

if "schema" not in st.session_state:
    st.session_state.schema = []

# -------------------------
# FORM BUILDER


if role == "Admin":
    st.header("1. Build Your Form")

    with st.form("field_form"):

        label = st.text_input("Field Label")

        field_type = st.selectbox(
            "Field Type",
            ["text", "textarea", "number", "date", "dropdown", "checkbox"]
        )

        required = st.checkbox("Required")

        add = st.form_submit_button("Add Field")

        if add and label:
            st.session_state.schema.append({
                "label": label,
                "type": field_type,
                "required": required
            })

            st.success(f"{label} added")

# -------------------------
# SHOW SCHEMA

    st.subheader("Current Form Schema")

    st.json(st.session_state.schema)

# -------------------------
# Export schema
    st.subheader("Export Form Schema")

    schema_json = json.dumps(
        st.session_state.schema,
        indent=2
    )

    st.download_button(
        label="Download Schema",
        data=schema_json,
        file_name="form_schema.json",
        mime="application/json"
    )

# ---------------------
# Managing Fields

    st.subheader("Manage Fields")

    for i, field in enumerate(st.session_state.schema):

        col1, col2 = st.columns([4,1])

        with col1:
            st.write(
                f"{field['label']} ({field['type']})"
            )

        with col2:

            if st.button(
                "Delete",
                key=f"delete_{i}"
            ):

                st.session_state.schema.pop(i)

                st.rerun()


    # -------------------------
    # LIVE PREVIEW

    st.header("2. Live Form Preview")

    for field in st.session_state.schema:

        if field["type"] == "text":
            st.text_input(field["label"])

        elif field["type"] == "textarea":
            st.text_area(field["label"])

        elif field["type"] == "number":
            st.number_input(field["label"])

        elif field["type"] == "date":
            st.date_input(field["label"])

        elif field["type"] == "dropdown":
            st.selectbox(field["label"], ["Option 1", "Option 2"])

        elif field["type"] == "checkbox":
            st.checkbox(field["label"])

# -------------------------
# FILE UPLOAD

if role == "User":
    st.header("3. Upload Document")

    if len(st.session_state.schema) == 0:
        st.warning("Create form fields before uploading.")
    else:

        uploaded_file = st.file_uploader(
            "Upload PDF or Image",
            type=["pdf", "png", "jpg", "jpeg"]
        )

        if uploaded_file:

            st.success("File uploaded successfully")

            with st.spinner("Extracting text..."):

                document_text = extract_text_from_file(uploaded_file)

            st.subheader("Extracted Document Text")

            st.text_area(
                "Document Content",
                document_text,
                height=200
            )

            if st.button("Run AI Extraction"):

                with st.spinner("AI extracting data..."):

                    prompt = build_prompt(
                        st.session_state.schema,
                        document_text
                    )

                    extracted = extract_data(prompt)

                    st.session_state.extracted = extracted

    # -------------------------
    # REVIEW SECTION
    

    if "extracted" in st.session_state:

        st.header("4. Review Extracted Data")

        extracted = st.session_state.extracted

        final_data = {}

        for field in st.session_state.schema:

            label = field["label"]

            field_type = field["type"]

            value = extracted.get(label, "")

            # TEXT
            if field_type == "text":

                edited = st.text_input(
                    label,
                    value=value
                )

            # TEXTAREA
            elif field_type == "textarea":

                edited = st.text_area(
                    label,
                    value=value
                )

            # NUMBER
            elif field_type == "number":

                try:
                    number_value = float(value) if value else 0.0
                except:
                    number_value = 0.0

                edited = st.number_input(
                    label,
                    value=number_value
                )

            # DATE
            elif field_type == "date":

                edited = st.text_input(
                    label,
                    value=value
                )

            # CHECKBOX
            elif field_type == "checkbox":

                edited = st.checkbox(
                    label,
                    value=bool(value)
                )

            # DROPDOWN
            elif field_type == "dropdown":

                options = ["Option 1", "Option 2"]

                edited = st.selectbox(
                    label,
                    options
                )

            else:

                edited = st.text_input(
                    label,
                    value=value
                )

            final_data[label] = edited

            if field["required"] and not edited:
                st.error(f"{label} is required")

        if st.button("Submit"):

            validation_errors = validate_fields(
                st.session_state.schema,
                final_data
            )

            if validation_errors:

                st.error(validation_errors)

            else:

                with open("submitted_forms.json", "a") as f:

                    f.write(json.dumps(final_data) + "\n")

                st.success("Form submitted successfully")

                st.json(final_data)