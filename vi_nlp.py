from datetime import datetime, timedelta
import re
import json
import pickle
import os
from underthesea import word_tokenize, pos_tag, ner, classify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.metrics import accuracy_score
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
import pandas as pd
import numpy as np


class IntentClassifier:
    """Classify Vietnamese schedule text into intent categories"""
    
    def __init__(self, model_path="model_classifier.pkl"):
        self.model_path = model_path
        self.pipeline = None
        self.classes = None
    
    def load_data(self, csv_path="./Dataset/Schedule_Data.csv"):
        """Load training data from CSV"""
        try:
            data = pd.read_csv(csv_path, encoding='utf-8')
            if 'label' not in data.columns or 'text' not in data.columns:
                raise ValueError("CSV must have 'text' and 'label' columns")
            return data
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
    
    def vi_tokenize(self, text):
        """Tokenize Vietnamese text"""
        return word_tokenize(text, format="text").split()
    
    def train(self, csv_path="./Dataset/Schedule_Data.csv"):
        """Train classification model"""
        data = self.load_data(csv_path)
        if data is None:
            return False
        
        X = data['text'].values
        y = data['label'].values
        
        # Use stratify only if each class has at least 2 samples
        stratify_arg = y if (y == y[0]).sum() > 1 and len(y) > 1 else None
        for label in set(y):
            if (y == label).sum() < 2:
                stratify_arg = None
                break
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=stratify_arg
        )
        
        # Build pipeline
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(tokenizer=self.vi_tokenize, max_features=1000)),
            ('clf', MultinomialNB(alpha=1.0))
        ])
        
        self.pipeline.fit(X_train, y_train)
        self.classes = self.pipeline.named_steps['clf'].classes_
        
        # Evaluate
        y_pred = self.pipeline.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Model trained. Accuracy: {accuracy:.2%}")
        
        # Save model
        self.save()
        return True
    
    def predict(self, text):
        """Predict intent category"""
        if self.pipeline is None:
            self.load()
        if self.pipeline is None:
            return None
        return self.pipeline.predict([text])[0]
    
    def predict_proba(self, text):
        """Get probability for each category"""
        if self.pipeline is None:
            self.load()
        if self.pipeline is None:
            return {}
        proba = self.pipeline.predict_proba([text])[0]
        return {cat: float(prob) for cat, prob in zip(self.classes, proba)}
    
    def save(self):
        """Save trained model"""
        if self.pipeline:
            with open(self.model_path, 'wb') as f:
                pickle.dump(self.pipeline, f)
            print(f"Model saved to {self.model_path}")
    
    def load(self):
        """Load pre-trained model"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                self.pipeline = pickle.load(f)
            # Extract classes from the loaded classifier
            if self.pipeline and hasattr(self.pipeline.named_steps['clf'], 'classes_'):
                self.classes = self.pipeline.named_steps['clf'].classes_
            return True
        return False


class VietnameseNLP:
    """Vietnamese NLP for schedule parsing"""
    
    def __init__(self, classifier=None):
        self.classifier = classifier
        self.time_patterns = {
            'lúc': r'lúc\s+(\d{1,2})\s*h(?:\s*(\d{1,2}))?',
            'vào': r'vào\s+(\w+)',
            'từ_đến': r'từ\s+(\d{1,2})\s*h\s+đến\s+(\d{1,2})\s*h',
        }
    
    def extract_time(self, text):
        """Extract time from Vietnamese text"""
        times = []
        
        # Pattern: "lúc 10h sáng" or "lúc 14h"
        match = re.search(r'lúc\s+(\d{1,2})\s*h(?:\s*(sáng|chiều|tối|đêm))?', text, re.IGNORECASE)
        if match:
            hour = int(match.group(1))
            period = match.group(2) if match.group(2) else None
            times.append({'hour': hour, 'period': period, 'raw': match.group(0)})
        
        # Pattern: "từ 14h đến 16h"
        match = re.search(r'từ\s+(\d{1,2})\s*h\s+đến\s+(\d{1,2})\s*h', text)
        if match:
            times.append({
                'start_hour': int(match.group(1)),
                'end_hour': int(match.group(2)),
                'raw': match.group(0)
            })
        
        return times
    
    def extract_location(self, text):
        """Extract location from Vietnamese text"""
        locations = []
        
        # Pattern: "ở [location]"
        matches = re.findall(r'ở\s+([^,\.]+?)(?:\s*,|$)', text)
        locations.extend(matches)
        
        # Pattern: "tại [location]"
        matches = re.findall(r'tại\s+([^,\.]+?)(?:\s*,|$)', text)
        locations.extend(matches)
        
        return locations
    
    def extract_date_context(self, text):
        """Extract date context (mai, hôm nay, etc.)"""
        date_keywords = {
            'hôm nay': 'today',
            'mai': 'tomorrow',
            'ngày mai': 'tomorrow',
            'hôm qua': 'yesterday',
            'sáng': 'morning',
            'chiều': 'afternoon',
            'tối': 'evening',
            'đêm': 'night',
        }
        
        found = {}
        for vi_text, en_text in date_keywords.items():
            if vi_text.lower() in text.lower():
                found[en_text] = True
        
        return found
    
    def extract_participants(self, text):
        """Extract people names from text"""
        # Use NER to find PERSON entities
        try:
            ner_results = ner(text)
            people = [token for token, label in ner_results if label == 'B-PER' or label == 'I-PER']
            return people
        except:
            # Fallback: simple pattern matching
            pattern = r'(?:anh|chị|bác|ông|bà)\s+(\w+)'
            return re.findall(pattern, text)
    
    def extract_notes(self, text):
        """Extract reminder notes"""
        # Pattern: "nhắc trước [time]"
        match = re.search(r'nhắc\s+trước\s+(\d+)\s+(phút|giờ)', text)
        if match:
            return f"Remind {match.group(1)} {match.group(2)} before"
        return None
    
    def parse(self, text):
        """Parse Vietnamese schedule text into structured format"""
        result = {
            'original_text': text,
            'intent': None,
            'time': self.extract_time(text),
            'location': self.extract_location(text),
            'date_context': self.extract_date_context(text),
            'participants': self.extract_participants(text),
            'notes': self.extract_notes(text),
            'tokens': word_tokenize(text, format="text").split(),
        }
        
        # Classify intent
        if self.classifier:
            result['intent'] = self.classifier.predict(text)
            result['intent_proba'] = self.classifier.predict_proba(text)
        
        return result


# Training on startup
if __name__ == "__main__":
    clf = IntentClassifier()
    if clf.load():
        print("Loaded pre-trained model")
    else:
        print("Training new model...")
        clf.train("./Dataset/Schedule_Data.csv")
    
    # Test parsing
    nlp = VietnameseNLP(clf)
    test_texts = [
        "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304",
        "Hẹn tôi đi siêu thị vào chiều nay ở VinMart",
        "Nhắc tôi học Python từ 14h đến 16h ở nhà",
    ]
    
    for text in test_texts:
        result = nlp.parse(text)
        print(f"\n{text}")
        print(f"Intent: {result['intent']}")
        print(f"Time: {result['time']}")
        print(f"Location: {result['location']}")

