#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test script for Calendar App with Vietnamese NLP
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from vi_nlp import IntentClassifier, VietnameseNLP
import json


def test_classifier():
    """Test IntentClassifier"""
    print("\n" + "="*60)
    print("TEST 1: IntentClassifier")
    print("="*60)
    
    clf = IntentClassifier()
    
    # Try to load model, or train if not exists
    if clf.load():
        print("[OK] Model loaded from disk")
    else:
        print("[INFO] No saved model found, training new one...")
        if clf.train("./Dataset/Schedule_Data.csv"):
            print("[OK] Model trained successfully")
        else:
            print("[FAIL] Failed to train model")
            return False
    
    # Test predictions
    test_texts = [
        "Nhắc tôi họp nhóm lúc 10h sáng mai",
        "Hẹn tôi đi siêu thị chiều nay",
        "Học Python từ 14h đến 16h ở nhà",
    ]
    
    print("\nPredictions:")
    for text in test_texts:
        pred = clf.predict(text)
        proba = clf.predict_proba(text)
        print(f"  '{text[:40]}...'")
        print(f"    -> {pred} (confidence: {max(proba.values()):.2%})")
    
    return True


def test_vietnamese_nlp():
    """Test VietnameseNLP"""
    print("\n" + "="*60)
    print("TEST 2: VietnameseNLP")
    print("="*60)
    
    clf = IntentClassifier()
    clf.load()  # Load the trained model
    
    nlp = VietnameseNLP(clf)
    
    test_sentences = [
        "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304, nhắc trước 15 phút",
        "Hẹn tôi đi siêu thị vào chiều nay ở VinMart",
        "Học Python từ 14h đến 16h ở nhà, nhắc trước 20 phút",
        "Tập gym lúc 6h sáng mai ở phòng Gold's Gym",
    ]
    
    print("\nParsing results:")
    for text in test_sentences:
        result = nlp.parse(text)
        print(f"\nInput: '{text[:50]}...'")
        print(f"  Intent: {result['intent']}")
        if result['time']:
            print(f"  Time: {result['time']}")
        if result['location']:
            print(f"  Location: {result['location']}")
        if result['participants']:
            print(f"  Participants: {result['participants']}")
        if result['notes']:
            print(f"  Notes: {result['notes']}")
    
    return True


def test_database():
    """Test database operations"""
    print("\n" + "="*60)
    print("TEST 3: Database Operations")
    print("="*60)
    
    import sqlite3
    
    # Simulate app initialization
    from app import init_db, add_schedule, get_schedules
    
    try:
        init_db()
        print("[OK] Database initialized")
        
        # Add a test schedule
        sid = add_schedule(
            title="Họp nhóm",
            description="Thảo luận dự án",
            date="2024-01-15",
            time="10:00",
            location="Phòng 304",
            intent="meeting",
            participants=["Minh", "Hoa"],
            reminder="15 phút"
        )
        print(f"[OK] Schedule added with ID: {sid}")
        
        # Retrieve schedules
        schedules = get_schedules('active')
        print(f"[OK] Retrieved {len(schedules)} active schedules")
        
        if schedules:
            s = schedules[0]
            print(f"  Sample: {s['title']} at {s['date']} {s['time']}")
        
        return True
    except Exception as e:
        print(f"[FAIL] Database test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "█"*60)
    print("  CALENDAR APP - INTEGRATION TESTS")
    print("█"*60)
    
    results = {
        "Classifier": test_classifier(),
        "Vietnamese NLP": test_vietnamese_nlp(),
        "Database": test_database(),
    }
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    for test_name, passed in results.items():
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {test_name}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("ALL TESTS PASSED! Ready to run app.py")
    else:
        print("SOME TESTS FAILED! Please fix issues above.")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
