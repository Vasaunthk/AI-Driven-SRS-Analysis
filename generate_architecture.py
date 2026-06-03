import os
import urllib.request
import urllib.error
import base64
import zlib
import webbrowser

def generate_svg_diagram():
    # Define the Mermaid JS architecture diagram
    mermaid_code = """
graph TD
    classDef client fill:#f0f9ff,stroke:#0369a1,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;
    classDef frontend fill:#ecfeff,stroke:#0891b2,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;
    classDef backend fill:#fefce8,stroke:#ca8a04,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;
    classDef database fill:#fcf5ff,stroke:#9333ea,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;
    classDef external fill:#fdf4ff,stroke:#c026d3,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;
    classDef security fill:#fff1f2,stroke:#e11d48,stroke-width:2px,color:#0f172a,rx:8px,ry:8px,font-family:Inter;

    %% Client & Frontend
    subgraph Client_Tier ["Client Tier"]
        Browser["User Browser"]
    end
    class Browser client;

    subgraph Frontend_App ["Single Page Application (UI)"]
        direction TB
        SPA["V6 Frontend Core"]
        AuthUI["Profile & Auth"]
        Dashboard["Analytics Dashboard"]
        UploadUI["SRS Upload Module"]
        StateMan["State Management"]
        
        SPA --- AuthUI
        SPA --- Dashboard
        SPA --- UploadUI
        AuthUI -.-> StateMan
    end
    class SPA,AuthUI,Dashboard,UploadUI,StateMan frontend;

    Browser -->|Accesses Platform| SPA

    %% Backend APIs (FastAPI)
    subgraph Backend_Tier ["Backend Microservices (FastAPI + Python)"]
        API_Router["FastAPI Router"]
        
        subgraph Security ["Security Layer"]
            JWT_Auth["JWT Middleware"]
            Isolator["Tenant Isolator"]
        end

        subgraph Controllers ["Core Business Logic"]
            Analysis_Controller["SRS Comparison Controller"]
            Profile_Manager["User & Auth Manager"]
        end

        API_Router --> JWT_Auth
        JWT_Auth --> Isolator
        Isolator --> Analysis_Controller
        Isolator --> Profile_Manager
    end
    class API_Router,Analysis_Controller,Profile_Manager backend;
    class JWT_Auth,Isolator security;

    UploadUI -->|POST /analyze| API_Router
    AuthUI -->|POST /login| API_Router
    Dashboard -->|GET /history| API_Router

    %% Intelligence Layer
    subgraph AI_Engine ["Intelligence Layer"]
        NLP_Module["NLP Extraction Engine"]
        ML_Model["ML Predictor Services"]
        
        Analysis_Controller --> NLP_Module
        Analysis_Controller --> ML_Model
    end
    class NLP_Module,ML_Model backend;

    %% Third-Party Services
    subgraph External_Services ["External Cloud Services"]
        Gemini["Google Gemini API"]
        SMTP["SMTP Server"]
    end
    class Gemini,SMTP external;

    NLP_Module -->|Sends mapped SRS data| Gemini
    Profile_Manager -->|Dispatches OTP emails| SMTP

    %% Data Persistence
    subgraph DB_Tier ["Database Tier (SQLite)"]
        Users_DB[("Users Table")]
        History_DB[("Analysis History")]
        
        Users_DB -.->|Cascade Delete\n1:N| History_DB
    end
    class Users_DB,History_DB database;

    Profile_Manager -->|Write/Wipe| Users_DB
    Analysis_Controller -->|Log Result| History_DB
"""

    print("Encoding diagram...")
    # Compress and base64 encode for Kroki
    compressed = zlib.compress(mermaid_code.encode('utf-8'), 9)
    encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
    
    # Kroki URL for generating SVG from mermaid
    url = f"https://kroki.io/mermaid/svg/{encoded}"
    output_filename = "architecture_diagram.svg"
    filepath = os.path.abspath(output_filename)

    print(f"Fetching diagram image from Kroki API...")
    try:
        # Avoid 403 Forbidden by passing a generic User-Agent
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        
        with urllib.request.urlopen(req) as response, open(filepath, 'wb') as out_file:
            out_file.write(response.read())

        print(f"✅ Image downloaded successfully: {filepath}")
        
        # Open the image in default viewer/browser
        webbrowser.open(f"file://{filepath}")
    except Exception as e:
        print(f"❌ Failed to fetch diagram: {e}")

if __name__ == "__main__":
    generate_svg_diagram()
