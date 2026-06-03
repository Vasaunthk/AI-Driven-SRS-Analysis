import docx

def create_document(filename, requirements):
    doc = docx.Document()
    doc.add_heading(filename.replace(".docx", "").replace("_", " "), 0)
    
    doc.add_heading("1. Introduction", level=1)
    doc.add_paragraph("This document outlines the detailed software requirements for the Enterprise Resource Planning (ERP) Cloud System. It covers functional modules such as authentication, data ingestion, reporting, and disaster recovery.")
    
    doc.add_heading("2. Functional Requirements", level=1)
    
    for idx, req in enumerate(requirements, start=1):
        doc.add_paragraph(f"REQ-{idx:03d}: {req}")
        
    doc.add_heading("3. Non-Functional Requirements", level=1)
    doc.add_paragraph("NFR-001: The system shall maintain 99.9% uptime.")
    doc.add_paragraph("NFR-002: Service latency must be beneath 200 milliseconds for 95% of requests.")

    doc.save(filename)

old_reqs = [
    "The system shall allow users to upload data files in CSV and XML formats for batch processing.",
    "The user authentication module must employ OAuth2.0 and expire session tokens after 60 minutes of inactivity.",
    "The reporting engine shall generate daily summary statistics and automatically email them to the system administrator.",
    "The database must execute an automated backup at 02:00 AM every night to the secondary AWS S3 bucket.",
    "The frontend dashboard shall render a static line chart comparing the current month's sales against the previous month.",
    "Internal communication between microservices will be handled exclusively using REST APIs over HTTP.",
    "An audit log module must securely record all user login events including geographic IP address and timestamp."
]

new_reqs = [
    "The system shall allow users to upload data files in CSV, XML, and JSON formats for batch processing.", # Modified (JSON added)
    "The user authentication module must employ OAuth2.0 with biometric fallback and expire session tokens after 30 minutes of inactivity.", # Modified (biometric, 30 mins)
    "The database must execute an automated backup at 02:00 AM every night to the secondary AWS S3 bucket.", # Unchanged
    "The frontend dashboard shall render interactive D3.js line and bar charts comparing the current month's sales against the previous month and year.", # Modified (interactive, bar charts, year)
    "Internal communication between microservices will be handled using high-throughput gRPC over HTTP/2.", # Modified (gRPC, HTTP/2)
    "An audit log module must securely record all user login events including geographic IP address and timestamp.", # Unchanged
    "The system must enforce a global API rate limit of 100 requests per minute per tenant namespace.", # Added
    "The system shall provide an automated disaster recovery sequence that switches to the read-only replica within 5 seconds of primary database failure." # Added
    # The reporting engine requirement was deleted.
]

create_document("Old_Complex_SRS_v1.docx", old_reqs)
create_document("New_Complex_SRS_v2.docx", new_reqs)
print("Successfully generated Old_Complex_SRS_v1.docx and New_Complex_SRS_v2.docx")
