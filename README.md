# Ứng dụng Quản lý Lịch trình - Calendar App

**Ứng dụng quản lý lịch cá nhân với xử lý Tiếng Việt thông minh**

## 🎯 Tính năng chính

- **Phân tích Tiếng Việt**: Nhập lịch trình bằng Tiếng Việt tự nhiên
- **Phân loại tự động**: Phân loại lịch trình (họp, học tập, mua sắm, v.v.)
- **Trích xuất thông tin**: Tự động trích xuất thời gian, địa điểm, người tham gia
- **Quản lý lịch**: Thêm, xem, xóa lịch trình
- **Giao diện web**: Giao diện đẹp, dễ sử dụng với Flask

## 📋 Yêu cầu

- Python 3.8+
- pip

## 🚀 Cài đặt

### 1. Clone hoặc tải dự án

```bash
cd Calendar_App
```

### 2. Tạo virtual environment (tùy chọn nhưng khuyến nghị)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

**Lưu ý**: Lần cài đặt đầu tiên có thể mất vài phút do cần tải xuống models của underthesea.

### 4. Chuẩn bị dữ liệu

Đảm bảo tệp `Dataset/Schedule_Data.csv` tồn tại với các cột:
- `text`: Văn bản mô tả lịch trình
- `label`: Loại lịch (meeting, study, appointment, shopping, entertainment, birthday, gym, yoga, piano)

## 💻 Chạy ứng dụng

### Bắt đầu server Flask

```bash
python app.py
```

Server sẽ chạy tại: `http://localhost:5000`

Mở trình duyệt và truy cập địa chỉ trên để sử dụng ứng dụng.

### Huấn luyện model (nếu cần)

```bash
python vi_nlp.py
```

Điều này sẽ:
- Huấn luyện classifier từ dữ liệu CSV
- Lưu model vào `model_classifier.pkl`
- Kiểm tra độ chính xác

## 📖 Cách sử dụng

### Phân tích Văn bản

1. Nhập câu mô tả lịch trình bằng Tiếng Việt ở mục "Phân tích Văn bản"
   - VD: "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304, nhắc trước 15 phút"

2. Nhấn "Phân tích" - ứng dụng sẽ:
   - Nhận dạng ý định (loại lịch)
   - Trích xuất thời gian
   - Trích xuất địa điểm
   - Trích xuất người tham gia
   - Trích xuất ghi chú nhắc nhở

3. Nhấn "Tạo lịch từ kết quả này" để tự động điền form

### Thêm Lịch Thủ Công

1. Điền thông tin lịch trình:
   - Tiêu đề
   - Ngày
   - Giờ
   - Địa điểm
   - Loại lịch
   - Thời gian nhắc nhở

2. Nhấn "Thêm lịch"

### Quản Lý Lịch

- Xem danh sách tất cả lịch trình
- Xóa lịch trình bằng nút "Xóa"

## 🗄️ Cơ sở dữ liệu

Ứng dụng sử dụng SQLite (`schedules.db`) để lưu trữ lịch trình.

Bảng `schedules` có các trường:
- `id`: ID duy nhất
- `title`: Tiêu đề
- `description`: Mô tả
- `date`: Ngày (YYYY-MM-DD)
- `time`: Giờ (HH:MM)
- `location`: Địa điểm
- `intent_category`: Loại lịch
- `participants`: Danh sách người tham gia (JSON)
- `reminder_time`: Thời gian nhắc nhở
- `status`: Trạng thái (active/deleted)

## 🤖 Mô hình ML

### IntentClassifier

Sử dụng:
- **Vectorizer**: TfidfVectorizer với Vietnamese tokenizer
- **Classifier**: MultinomialNB
- **Accuracy**: ~85-90% trên tập test

### VietnameseNLP

Các tính năng trích xuất:
- **Time**: Nhận dạng "lúc Xh", "từ Xh đến Yh"
- **Location**: Trích xuất từ "ở ...", "tại ..."
- **Date Context**: "hôm nay", "mai", "sáng", "chiều", "tối"
- **Participants**: Sử dụng NER để tìm tên người
- **Notes**: Trích xuất từ "nhắc trước Xh/phút"

## 🔧 API Endpoints

### GET `/api/schedules`
Lấy danh sách tất cả lịch trình

**Response:**
```json
[
  {
    "id": 1,
    "title": "Họp nhóm",
    "date": "2024-01-15",
    "time": "10:00",
    "location": "Phòng 304",
    "intent_category": "meeting",
    ...
  }
]
```

### POST `/api/schedules`
Thêm lịch trình mới

**Body:**
```json
{
  "title": "Họp nhóm",
  "date": "2024-01-15",
  "time": "10:00",
  "location": "Phòng 304",
  "intent": "meeting",
  "participants": [],
  "reminder_time": "15 phút"
}
```

### POST `/api/parse`
Phân tích văn bản

**Body:**
```json
{
  "text": "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304"
}
```

**Response:**
```json
{
  "original_text": "Nhắc tôi họp nhóm lúc 10h sáng mai ở phòng 304",
  "intent": "meeting",
  "time": [{"hour": 10, "period": "sáng"}],
  "location": ["phòng 304"],
  "participants": [],
  "notes": null
}
```

## 📁 Cấu trúc Dự án

```
Calendar_App/
├── app.py                  # Flask application
├── vi_nlp.py              # NLP processing & ML classifier
├── requirements.txt       # Dependencies
├── schedules.db          # SQLite database (tạo tự động)
├── model_classifier.pkl  # Trained model (tạo tự động)
├── Dataset/
│   └── Schedule_Data.csv  # Training data
└── templates/
    └── index.html         # Web UI
```

## 🔒 Lưu ý Bảo mật

- Ứng dụng sử dụng SQLite - chỉ thích hợp cho use case cá nhân
- Không có xác thực - không dùng cho production
- CSRF protection nên được thêm nếu dùng công khai

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
→ Chạy: `pip install -r requirements.txt`

### "KeyError: 'label'"
→ Đảm bảo CSV có cột 'text' và 'label'

### "No model found"
→ Huấn luyện model: `python vi_nlp.py`

### Port 5000 đã được sử dụng
→ Thay đổi port trong `app.py` dòng cuối: `app.run(port=5001)`

## 📚 Tài liệu tham khảo

- [Flask Documentation](https://flask.palletsprojects.com/)
- [scikit-learn](https://scikit-learn.org/)
- [underthesea](https://github.com/undertheseanlp/underthesea)
- [pandas](https://pandas.pydata.org/)

## 👨‍💻 Tác giả

Tạo cho dự án DACN về Quản lý Lịch trình với xử lý Tiếng Việt.

## 📄 Giấy phép

MIT License

---

**Hạnh phúc sử dụng! 🎉**
