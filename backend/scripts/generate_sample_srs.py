import docx
import os

def create_srs_doc(filename, requirements):
    doc = docx.Document()
    doc.add_heading('Software Requirement Specification', 0)
    
    for req in requirements:
        doc.add_paragraph(req, style='List Bullet')
        
    doc.save(filename)
    print(f"Created {filename}")

if __name__ == "__main__":
    os.makedirs('sample_docs', exist_ok=True)
    
    # Version 1 (Old)
    v1_reqs = [
        "The system must allow users to register using an email and password.",
        "The dashboard should display the total number of active users.",
        "Users can export their reports to CSV format.",
        "The maximum file upload size is 5MB.",
        "The system must be compatible with Google Chrome and Mozilla Firefox.",
        "Passwords must be at least 8 characters long."
    ]
    create_srs_doc('sample_docs/SRS_Version_1_Old.docx', v1_reqs)
    
    # Version 2 (New)
    v2_reqs = [
        "The system must allow users to register using an email and password.", # Unchanged
        "The dashboard should display the total number of active users and their location.", # Modified
        # "Users can export their reports to CSV format." (Deleted)
        "The maximum file upload size is 15MB.", # Modified
        "The system must be compatible with Chrome, Firefox, and Safari.", # Modified
        "Passwords must be at least 12 characters long and include special symbols.", # Modified
        "Users can export their reports to PDF format.", # Added (Replacing CSV)
        "The system must support Two-Factor Authentication (2FA) for login." # Added
    ]
    create_srs_doc('sample_docs/SRS_Version_2_New.docx', v2_reqs)
    
    print("Sample SRS documents generated in the 'sample_docs' folder.")
