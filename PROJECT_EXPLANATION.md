# SRS Change Analysis System: Technical Explanation

This document provides a comprehensive overview of the technologies, algorithms, and datasets powering the AI-driven Software Requirement Specification (SRS) Change Analysis System.

---

## 1. Core Technologies & Stack

The application is built using a modern Python-based Machine Learning and API stack:
- **Backend**: FastAPI
- **Machine Learning & NLP**: Scikit-Learn, spaCy, Pandas, NumPy
- **Frontend**: Vanilla JavaScript, HTML, CSS
- **Database**: SQLite (via SQLAlchemy)

---

## 2. NLP Engine: Document Comparison

The system uses Natural Language Processing (NLP) to detect precisely what changed between an old SRS document and a new one.

### **Text Segmentation**
We utilize **spaCy (`en_core_web_sm`)** to clean the text (removing noise and special characters) and segment the large document into individual requirement sentences.

### **TF-IDF & Cosine Similarity**
To compare requirements without relying on rigid, exact word-matching, the system leverages:
1. **TF-IDF (Term Frequency-Inverse Document Frequency):** Converts the segmented text into numerical vectors. It filters out common English stop words and assigns higher weight to unique, domain-specific terminology.
2. **Cosine Similarity:** Measures the mathematical distance between the vectorized requirements of the old and new documents.
   - **Similarity $\ge$ 99%**: Classified as *Identical* (Unchanged).
   - **Similarity $\ge$ 50% & $<$ 99%**: Classified as *Modified*.
   - **Similarity $<$ 50%**: Classified as *Deleted* (if in old doc) or *Added* (if in new doc).

---

## 3. Machine Learning Predictive Models

Once the NLP engine determines the volume of changes (Added, Deleted, Modified), these metrics are passed to our ML pipeline to predict the project impact. 

We utilize **Scikit-Learn Pipelines** (with `StandardScaler` and `OneHotEncoder`) feeding into **Random Forest** algorithms. Four distinct models are trained:

1. **Risk Level Model** (`RandomForestClassifier`): Predicts if the project risk is *Low*, *Medium*, or *High*.
2. **Cost Impact Model** (`RandomForestRegressor`): Predicts the estimated budget increase percentage.
3. **Time Delay Model** (`RandomForestRegressor`): Predicts the expected delay in days.
4. **Affected Module Model** (`RandomForestClassifier`): Predicts which system component (e.g., Core Logic, UI/UX, Database) is most likely to break due to the changes.

---

## 4. Dataset Overview & Accuracy

### **Is the Dataset Accurate?**
The current models are trained on a **5,000-sample Synthetic Dataset**. 

While the data is *synthetic* (generated via `generate_dataset.py`), it is **highly realistic**. It mathematically models actual software engineering dynamics:
- **Time Delay** scales with the absolute volume of changes and the complexity score of the module, divided by team size and sprint velocity.
- **Cost Increase** is calculated based on the delay relative to the estimated total project duration.
- **Risk Level** triggers automatically if cost increases exceed certain thresholds (e.g., >25%) or if the project volatility is exceptionally high (e.g., >40% of requirements changed).

### **Model Accuracy**
Because the synthetic dataset follows strong underlying mathematical rules (with added gaussian noise to simulate real-world unpredictability), the Random Forest models easily identify these patterns.
- **Current Accuracy / R² Scores**: The models achieve extremely high accuracy (typically **>95%**) on the test split. 
- **Real-world Application**: To achieve this level of accuracy in a production corporate environment, the models should be fine-tuned by replacing the synthetic CSV with historical JIRA/Confluence data containing actual sprint delays and cost overruns.

---

## 5. Summary

The system successfully combines **unsupervised text similarity (NLP + TF-IDF)** to parse human-readable documents, with **supervised machine learning (Random Forests)** to calculate concrete business impacts like cost and risk.
