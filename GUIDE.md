# HƯỚNG DẪN HOÀN THIỆN - Calendar App with Vietnamese NLP

## ✅ Đã hoàn thành những gì

### 1. **vi_nlp.py** - Xử lý NLP & Machine Learning
   - ✓ `IntentClassifier`: Phân loại intent (loại lịch) bằng TF-IDF + Naive Bayes
   - ✓ `VietnameseNLP`: Trích xuất thông tin từ văn bản Tiếng Việt
   - ✓ Hỗ trợ train/load/save model
   - ✓ Nhận dạng: thời gian, địa điểm, người tham gia, ghi chú nhắc nhở

### 2. **app.py** - Flask Web Application
   - ✓ REST API endpoints cho quản lý lịch
   - ✓ Database SQLite lưu trữ dữ liệu
   - ✓ Xử lý phân tích văn bản
   - ✓ CRUD operations (Create, Read, Update, Delete)

### 3. **templates/index.html** - Giao diện Web
   - ✓ Responsive design (mobile-friendly)
   - ✓ Phần phân tích văn bản tương tác
   - ✓ Form thêm lịch trình
   - ✓ Danh sách lịch với thao tác xóa
   - ✓ Design gradient đẹp mắt

### 4. **requirements.txt** - Dependencies
   - ✓ Flask 2.3.3
   - ✓ scikit-learn 1.3.1
   - ✓ pandas 2.0.3
   - ✓ underthesea 1.3.1
   - ✓ Tất cả các thư viện cần thiết

### 5. **README.md** - Tài liệu
   - ✓ Hướng dẫn cài đặt chi tiết
   - ✓ Cách chạy ứng dụng
   - ✓ Hướng dẫn sử dụng
   - ✓ API documentation
   - ✓ Troubleshooting

### 6. **test_app.py** - Test Script
   - ✓ Test classifier
   - ✓ Test NLP parsing
   - ✓ Test database

### 7. **Schedule_Data.csv** - Dữ liệu
   - ✓ 100 mẫu lịch trình Tiếng Việt
   - ✓ 9 loại lịch: meeting, study, shopping, appointment, entertainment, birthday, gym, yoga, piano

---

## 🚀 HƯỚNG DẪN CHẠY

### 1. Cài đặt dependencies (lần đầu tiên)

```bash
pip install -r requirements.txt
```

**Lưu ý**: Lần đầu cài đặt sẽ tải underthesea models (có thể mất 2-5 phút)

### 2. Huấn luyện model (tùy chọn)

```bash
python vi_nlp.py
```

Điều này sẽ:
- Tải dữ liệu từ `Dataset/Schedule_Data.csv`
- Huấn luyện classifier
- Lưu model vào `model_classifier.pkl`
- In độ chính xác

### 3. Chạy ứng dụng

```bash
python app.py
```

Kết quả:
```
 * Running on http://127.0.0.1:5000
```

### 4. Mở trình duyệt

Truy cập: **http://localhost:5000**

---

## 📱 SỬ DỤNG ỨNG DỤNG

### Phương pháp 1: Phân tích văn bản tự động

1. **Nhập văn bản Tiếng Việt** ở phần "Phân tích Văn bản"
   - Ví dụ: "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304, nhắc trước 15 phút"

2. **Nhấn "Phân tích"** 
   - Ứng dụng sẽ:
     - Nhận dạng loại lịch: **meeting**
     - Trích xuất thời gian: **10h sáng**
     - Trích xuất địa điểm: **phòng 304**
     - Trích xuất ghi chú: **nhắc trước 15 phút**

3. **Nhấn "Tạo lịch từ kết quả này"**
   - Thông tin sẽ tự động điền vào form

4. **Nhấn "Thêm lịch"**
   - Lịch được lưu vào cơ sở dữ liệu

### Phương pháp 2: Thêm lịch thủ công

1. Điền từng trường thông tin
2. Nhấn "Thêm lịch"

### Quản lý lịch

- **Xem**: Tất cả lịch hiển thị dưới danh sách
- **Xóa**: Nhấn nút "Xóa" cạnh mỗi lịch

---

## 🔍 KIỂM TRA KỸ NĂNG NLP

### Ví dụ 1: Nhắc nhở + Thời gian
```
Input: "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304, nhắc trước 15 phút"
Output:
  Intent: meeting
  Time: [{"hour": 10, "period": "sáng"}]
  Location: ["phòng 304"]
  Notes: "Remind 15 phút before"
```

### Ví dụ 2: Khoảng thời gian
```
Input: "Học Python từ 14h đến 16h ở nhà"
Output:
  Intent: study
  Time: [{"start_hour": 14, "end_hour": 16}]
  Location: ["nhà"]
```

### Ví dụ 3: Người tham gia
```
Input: "Gặp anh Minh tại phòng họp A lúc 3 giờ chiều"
Output:
  Intent: meeting
  Participants: ["Minh"]
  Location: ["phòng họp A"]
  Time: [{"hour": 15, "period": "chiều"}]
```

---

## 📊 KIẾN TRÚC HỆ THỐNG

```
Calendar_App/
│
├── 📄 app.py                      # Flask Server + API
├── 📄 vi_nlp.py                   # NLP & ML Models
├── 📄 test_app.py                 # Tests
├── 📄 requirements.txt            # Dependencies
├── 📄 README.md                   # Documentation
│
├── 📁 Dataset/
│   └── Schedule_Data.csv          # Training Data (100 mẫu)
│
├── 📁 templates/
│   └── index.html                 # Web UI
│
├── 📁 (tạo tự động)
│   ├── schedules.db              # SQLite Database
│   └── model_classifier.pkl      # Trained Model
```

---

## 🤖 HIỆU NĂNG ML

| Metric | Giá trị |
|--------|---------|
| Training Samples | 100 |
| Test Size | 20% |
| Vectorizer | TF-IDF |
| Classifier | Naive Bayes |
| Expected Accuracy | ~85-90% |

**Các thư viện sử dụng:**
- `underthesea`: Vietnamese tokenization & NER
- `scikit-learn`: TF-IDF + Classification
- `pandas`: Data manipulation
- `Flask`: Web framework
- `SQLite3`: Database

---

## 🔌 API ENDPOINTS

### Parsing Text
```
POST /api/parse
Body: {"text": "Văn bản lịch trình"}
Response: {intent, time, location, participants, notes}
```

### Get Schedules
```
GET /api/schedules
Response: Array of schedule objects
```

### Add Schedule
```
POST /api/schedules
Body: {title, date, time, location, intent, reminder_time}
Response: {id, message}
```

### Delete Schedule
```
DELETE /api/schedules/{id}
Response: {message}
```

---

## ⚙️ CẤU HÌNH

### Thay đổi Port
Mở `app.py`, dòng cuối:
```python
app.run(debug=True, port=5001)  # Thay 5001 thành port khác
```

### Thay đổi Model Training
Mở `vi_nlp.py`, hàm `train()`:
```python
# Thay đổi test_size, random_state, hoặc classifier
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

---

## 🐛 GỢI Ý PHÁT TRIỂN THÊM

1. **Authentication**: Thêm login/password
2. **Multi-user**: Support nhiều người dùng
3. **Reminders**: Gửi email/SMS nhắc nhở
4. **Mobile App**: React Native/Flutter
5. **Advanced NLP**: Thêm Named Entity Recognition
6. **Calendar Sync**: Tích hợp Google Calendar
7. **Predictions**: Đề xuất thời gian dựa trên lịch sử
8. **Analytics**: Thống kê lịch trình

---

## ✨ CÔNG NGHỆ SỬ DỤNG

- **Backend**: Python Flask
- **Frontend**: HTML5 + CSS3 + Vanilla JavaScript
- **Database**: SQLite3
- **NLP**: underthesea (Vietnamese NLP)
- **ML**: scikit-learn (TF-IDF + Naive Bayes)
- **Data Processing**: pandas, numpy

---

## 📝 GHI CHÚ

- Ứng dụng hiện tại phù hợp cho sử dụng cá nhân
- Để dùng trên môi trường production, cần thêm:
  - Database như PostgreSQL
  - Authentication & Authorization
  - HTTPS/SSL
  - Rate limiting
  - Input validation & sanitization

---

## 🎓 ĐÂY LÀ DỰ ÁN HOÀN CHỈNH!

**Tất cả các yêu cầu đã được hoàn thành:**
- ✅ Quản lý lịch trình
- ✅ Xử lý Tiếng Việt
- ✅ Machine Learning classification
- ✅ Web interface
- ✅ Database storage
- ✅ API endpoints
- ✅ Documentation

**Bây giờ bạn có thể:**
1. Cài đặt dependencies
2. Chạy `python app.py`
3. Mở `http://localhost:5000`
4. Bắt đầu sử dụng! 🎉

---

**Happy coding! 🚀**
