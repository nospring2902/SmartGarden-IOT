# SmartGarden (chạy không cần phần cứng)

Mục tiêu README này: hướng dẫn **chạy frontend** trong trạng thái hiện tại với **mock sensor data** (không cần ESP32).

## Yêu cầu
- Windows + PowerShell
- Node.js (khuyến nghị 14/16 cho Angular 13) + npm
- Python 3.8+
- MySQL (có thể dùng MySQL Workbench hoặc mysql CLI)

## Quickstart (Frontend + Mock Data)

### 1) Tạo database và import schema
- Tạo DB tên `gardenpy`
- Import file [backend/smartgarden.sql](backend/smartgarden.sql)

Bạn có thể import bằng MySQL Workbench (Server → Data Import) hoặc dùng CLI nếu đã có `mysql` trong PATH.

### 2) Cấu hình MySQL credentials (phải khớp)
Mặc định repo đang dùng:
- user: `root`
- password: `123456789`
- db: `gardenpy`

Nếu máy bạn khác, sửa đồng thời 2 chỗ để giống nhau:
- [backend/app.py](backend/app.py): biến `db_config`
- [backend/mock_sensor_data.py](backend/mock_sensor_data.py): hàm `get_db_config()`

### 3) Chạy backend (lite mode)
Mở terminal PowerShell tại thư mục repo:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-lite.txt
python app.py
```

Backend chạy tại: `http://127.0.0.1:5000`

### 4) Bơm mock sensor data (không cần phần cứng)
Mở **terminal khác** (vẫn trong `backend` và đã activate venv):

```powershell
python mock_sensor_data.py
```

Tùy chọn:
```powershell
python mock_sensor_data.py --once
python mock_sensor_data.py --interval 2
```

Script sẽ insert liên tục vào bảng `sensor_data` để dashboard có dữ liệu.

### 5) Chạy frontend (Angular)
Mở terminal khác tại repo:

```powershell
cd Smart-Garden-front
npm install
npm start
```

Frontend chạy tại: `http://localhost:4200`

## Ghi chú
- Weather API (VisualCrossing) đang được bỏ qua nếu còn placeholder key, nên bạn không cần cấu hình để chạy demo.
- Điều khiển `Valve`/trạng thái `Rain` hiện đang là demo (in-memory state ở backend), chưa publish MQTT tới phần cứng.

## License
See [LICENSE](LICENSE).

