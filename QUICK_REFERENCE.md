# 🚀 QUICK REFERENCE - Calendar App

## ⚡ 30 Giây Khởi Động

```bash
# 1. Cài đặt (lần đầu)
pip install -r requirements.txt

# 2. Chạy
python app.py

# 3. Mở browser
http://localhost:5000
```

**Windows**: Double-click `start.bat`

---

## 📝 Ví Dụ Sử Dụng

### Phân tích Văn bản

```
Nhập: "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304"

Kết quả:
✓ Intent: meeting
✓ Time: 10h sáng
✓ Location: phòng 304
✓ Notes: Nhắc nhở
```

### Thêm Lịch

```
Tiêu đề: Họp nhóm
Ngày: 2024-01-15
Giờ: 10:00
Địa điểm: Phòng 304
Loại: meeting
Nhắc: 15 phút
```

---

## 🔌 API Cơ Bản

```bash
# Phân tích văn bản
curl -X POST http://localhost:5000/api/parse \
  -H "Content-Type: application/json" \
  -d '{"text":"Nhắc tôi họp mai"}'

# Lấy danh sách
curl http://localhost:5000/api/schedules

# Thêm lịch
curl -X POST http://localhost:5000/api/schedules \
  -H "Content-Type: application/json" \
  -d '{"title":"Họp","date":"2024-01-15","time":"10:00","location":"Phòng 304"}'

# Xóa lịch
curl -X DELETE http://localhost:5000/api/schedules/1
```

---

## 📁 File Quan Trọng

| File | Mục đích |
|------|---------|
| `app.py` | Server & Database |
| `vi_nlp.py` | ML & NLP |
| `templates/index.html` | Web UI |
| `Dataset/Schedule_Data.csv` | Training Data |
| `requirements.txt` | Dependencies |

---

## 🔧 Tuỳ Chỉnh

### Thay Port
```python
# app.py, dòng cuối
app.run(debug=True, port=5001)
```

### Thay Model
```python
# vi_nlp.py, hàm train()
self.pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(...)),
    ('clf', MultinomialNB(alpha=0.5))  # Điều chỉnh alpha
])
```

### Thêm Loại Lịch
```html
<!-- templates/index.html -->
<option value="new_type">Loại Mới</option>
```

---

## ⚠️ Lỗi Thường Gặp

| Lỗi | Giải Pháp |
|-----|----------|
| `ModuleNotFoundError: flask` | `pip install -r requirements.txt` |
| `Port 5000 in use` | `app.run(port=5001)` |
| `No model found` | `python vi_nlp.py` |
| `CSV not found` | Kiểm tra `Dataset/Schedule_Data.csv` |

---

## 📚 Tài Liệu Đầy Đủ

- **README.md**: Hướng dẫn chi tiết
- **GUIDE.md**: Kiến trúc & phát triển
- **COMPLETION_SUMMARY.md**: Tóm tắt hoàn thành

---

## 🎯 Các Loại Lịch Hỗ Trợ

```
meeting      - Họp
study        - Học tập
appointment  - Cuộc hẹn
shopping     - Mua sắm
entertainment - Giải trí
birthday     - Sinh nhật
gym          - Tập luyện
yoga         - Yoga
piano        - Piano
```

---

## 🤖 NLP Capabilities

```
✓ Tokenization (Vietnamese)
✓ Intent Classification (9 loại)
✓ Time Extraction (lúc X, từ...đến)
✓ Location Extraction (ở..., tại...)
✓ Person Recognition (NER)
✓ Reminder Extraction (nhắc trước)
```

---

## 💾 Database Schema

```sql
CREATE TABLE schedules (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    date TEXT,
    time TEXT,
    location TEXT,
    intent_category TEXT,
    participants TEXT,
    reminder_time TEXT,
    status TEXT DEFAULT 'active'
);
```

---

## 🧪 Testing

```bash
# Run tests
python test_app.py

# Expected output:
# [PASS] Classifier
# [PASS] Vietnamese NLP
# [PASS] Database
```

---

## 📞 Support

Xem chi tiết tại:
- `README.md` - Troubleshooting
- `GUIDE.md` - Advanced topics
- `vi_nlp.py` - Code comments
- `app.py` - API docs

---

## ✨ Pro Tips

1. **Xóa database để reset**: Delete `schedules.db`
2. **Retrain model**: Delete `model_classifier.pkl` rồi run `vi_nlp.py`
3. **Disable debug mode**: `app.run(debug=False)` cho production
4. **Backup dữ liệu**: Copy `schedules.db` sau khi thay đổi

---

**Bắt đầu ngay! 🚀**
```bash
python app.py
```
