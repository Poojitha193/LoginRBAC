import streamlit as st
import requests

def render_upload(token: str, user: dict):
    """Render the upload page for finance team and admin"""
    if user['role'] not in ['finance_team', 'admin']:
        st.error("You don't have permission to access this page")
        return
    
    st.title("Upload Financial Data")
    
    # File upload section
    st.write("### Upload New File")
    file = st.file_uploader("Choose a file", type=['xlsx', 'csv'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        category = st.selectbox(
            "Document Category",
            ["Revenue", "Expenses", "Payroll", "Other"]
        )
    
    with col2:
        period = st.date_input("Reporting Period")
    
    notes = st.text_area("Notes (optional)")
    
    if file is not None:
        if st.button("Upload and Process"):
            with st.spinner("Processing file..."):
                try:
                    # Here you would integrate with your backend upload endpoint
                    # files = {"file": file.getvalue()}
                    # response = requests.post(
                    #     "http://localhost:8000/api/upload",
                    #     files=files,
                    #     data={"category": category, "period": str(period), "notes": notes},
                    #     headers={"Authorization": f"Bearer {token}"}
                    # )
                    # Add your upload logic here
                    st.success("File uploaded and processed successfully!")
                except Exception as e:
                    st.error(f"Error processing file: {str(e)}")
    
    # Show upload history
    st.write("---")
    st.write("### Recent Uploads")
    
    # Placeholder for upload history - replace with actual API call
    uploads = [
        {"date": "2025-11-04", "filename": "revenue_oct.xlsx", "status": "Processed"},
        {"date": "2025-11-03", "filename": "expenses_oct.xlsx", "status": "Processing"},
    ]
    
    for upload in uploads:
        with st.expander(f"{upload['filename']} - {upload['date']}"):
            st.write(f"Status: {upload['status']}")
            if upload['status'] == "Processed":
                st.button("View Report", key=upload['filename'])