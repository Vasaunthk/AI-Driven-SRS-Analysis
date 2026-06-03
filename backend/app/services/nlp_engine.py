import spacy
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# Load English NLP model from spacy. 
# Automatically download it if it's not present.
import subprocess
import sys

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading en_core_web_sm model for spacy...")
    try:
        subprocess.run([sys.executable, "-m", "spacy", "download", "en_core_web_sm"], check=True)
        nlp = spacy.load("en_core_web_sm")
        print("Model downloaded and loaded successfully.")
    except Exception as e:
        print(f"WARNING: Failed to download en_core_web_sm: {e}. Falling back to blank model.")
        nlp = spacy.blank("en")
        nlp.add_pipe("sentencizer")

class NLPEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def clean_text(self, text: str) -> str:
        """Removes noise, special characters, and normalizes text."""
        # Remove special characters but keep punctuation needed for sentences
        text = re.sub(r'[^\w\s\.\,\;\:\-\(\)]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def segment_requirements(self, text: str) -> List[str]:
        """
        Splits a full document text into individual requirement sentences.
        Assumes requirements are sentence-based or separated by explicit markers.
        """
        doc = nlp(self.clean_text(text))
        # Extract sentences as individual requirements (placeholder logic)
        requirements = [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 10]
        
        # If no sentences found (e.g. blank spacy model), fallback to simplistic splitting
        if not requirements and text:
            requirements = [r.strip() for r in text.split('.') if len(r.strip()) > 10]
            
        return requirements

    def compare_documents(self, old_text: str, new_text: str) -> Dict[str, List[str]]:
        """
        Compares two SRS document texts and categorizes changes using TF-IDF and Cosine Similarity.
        """
        old_reqs = self.segment_requirements(old_text)
        new_reqs = self.segment_requirements(new_text)

        if not old_reqs and not new_reqs:
            return {"added": [], "deleted": [], "modified": []}

        # If one is empty, handle edge cases
        if not old_reqs:
            return {"added": new_reqs, "deleted": [], "modified": []}
        if not new_reqs:
            return {"added": [], "deleted": old_reqs, "modified": []}

        # Vectorize all requirements together to share the same feature space
        all_reqs = old_reqs + new_reqs
        tfidf_matrix = self.vectorizer.fit_transform(all_reqs)

        old_vectors = tfidf_matrix[:len(old_reqs)]
        new_vectors = tfidf_matrix[len(old_reqs):]

        # Calculate cosine similarity between all old and new requirements
        similarity_matrix = cosine_similarity(old_vectors, new_vectors)

        added = []
        deleted = []
        modified = []
        
        # Track which new requirements have been matched to an old one
        matched_new_indices = set()

        SIMILARITY_THRESHOLD_MODIFIED = 0.5   # Above 0.5 but below 0.99 means modified
        SIMILARITY_THRESHOLD_IDENTICAL = 0.99 # Virtually identical

        for i, old_req in enumerate(old_reqs):
            # Find the best matching new requirement
            best_match_idx = similarity_matrix[i].argmax()
            best_score = similarity_matrix[i][best_match_idx]

            if best_score >= SIMILARITY_THRESHOLD_IDENTICAL:
                # Unchanged, ignore it
                matched_new_indices.add(best_match_idx)
            elif best_score >= SIMILARITY_THRESHOLD_MODIFIED:
                # Modified
                modified.append({
                    "old": old_req,
                    "new": new_reqs[best_match_idx],
                    "similarity": round(float(best_score), 3)
                })
                matched_new_indices.add(best_match_idx)
            else:
                # Deleted (no good match found in new doc)
                deleted.append(old_req)

        # Any new requirement that wasn't matched to an old one is considered Added
        for j, new_req in enumerate(new_reqs):
            if j not in matched_new_indices:
                added.append(new_req)

        return {
            "added": added,
            "deleted": deleted,
            "modified": modified
        }

if __name__ == "__main__":
    # Quick Test
    engine = NLPEngine()
    doc1 = "The system must allow users to login. The system must export data to CSV. The UI should be blue."
    doc2 = "The system must allow users to securely login using 2FA. The UI should be blue. The system must support Dark Mode."
    
    results = engine.compare_documents(doc1, doc2)
    print("Added:", results["added"])
    print("Deleted:", len(results["deleted"]), "items")
    print("Modified:", len(results["modified"]), "items")
