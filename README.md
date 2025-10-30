# 🗺️ โปรแกรมคำนวณเส้นทาง (Route Optimization)

โปรแกรมคำนวณเส้นทางที่สั้นที่สุดด้วย **Dijkstra's Algorithm** พร้อม GUI ที่สวยงามและทันสมัย สร้างด้วย Python และ PyQt6

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.x-green)
![PyQt6](https://img.shields.io/badge/PyQt6-6.6.1-orange)

## ✨ คุณสมบัติ

- ✅ ใช้ **Dijkstra's Algorithm** หาเส้นทางที่สั้นที่สุด
- ✅ โครงสร้างข้อมูล **Graph (Adjacency List)** และ **Priority Queue**
- ✅ แสดงขั้นตอนการทำงานของอัลกอริทึมแบบละเอียด
- ✅ GUI สวยงามด้วย PyQt6 และฟอนต์ Itim
- ✅ เพิ่ม/ลบเส้นทางได้แบบ Real-time
- ✅ รองรับการแสดงผลแบบ Responsive
- ✅ มีคู่มือการใช้งานและอธิบายอัลกอริทึมในตัว

## 📁 โครงสร้างโปรเจค

```
.
├── main.py              # ไฟล์หลัก - Logic และ Event Handling
├── ui_components.py     # UI Components - Banner, Cards, Widgets
├── ui_content.py        # HTML Content - คู่มือและเนื้อหาต่างๆ
├── ui_styles.py         # Stylesheets และ Icons
├── graph_algorithm.py   # Graph และ Dijkstra's Algorithm
├── Itim-Regular.ttf     # ฟอนต์ Itim (โหลดอัตโนมัติ)
├── requirements.txt     # Dependencies
├── README.md           # เอกสารนี้
└── INSTALL_FONT.md     # คู่มือเกี่ยวกับฟอนต์
```

## 🎯 เทคโนโลยีที่ใช้

- **Python 3.x** - ภาษาโปรแกรม
- **PyQt6** - GUI Framework
- **Dijkstra's Algorithm** - อัลกอริทึมหาเส้นทางสั้นที่สุด
- **Graph (Adjacency List)** - โครงสร้างข้อมูล
- **Priority Queue (heapq)** - จัดการลำดับโหนด
- **Itim Font** - ฟอนต์ไทยสวยงาม

## 📊 อัลกอริทึม Dijkstra

**Time Complexity:** O((V + E) log V)

- V = จำนวนโหนด (Vertices)
- E = จำนวนเส้นทาง (Edges)

**Space Complexity:** O(V)

**หลักการทำงาน:**

1. เริ่มต้นที่โหนดต้นทาง (ระยะทาง = 0)
2. ใช้ Priority Queue เลือกโหนดที่มีระยะทางสั้นที่สุด
3. อัปเดตระยะทางของโหนดข้างเคียง (Relaxation)
4. ทำซ้ำจนถึงจุดหมายหรือ Queue ว่าง
5. ย้อนกลับสร้างเส้นทางจากข้อมูล Previous Node

## 🚀 การติดตั้งและรัน

### 1. ติดตั้ง Dependencies

```bash
pip install -r requirements.txt
```

### 2. รันโปรแกรม

```bash
python main.py
```

โปรแกรมจะโหลดฟอนต์ Itim อัตโนมัติและแสดงหน้าต่างแอปพลิเคชัน

## 📖 การใช้งาน

### คำนวณเส้นทาง

1. เลือกจุดเริ่มต้นจาก dropdown "จาก:"
2. เลือกจุดหมายจาก dropdown "ไป:"
3. กดปุ่ม "คำนวณ"
4. ดูผลลัพธ์ในแท็บ "ผลลัพธ์"

### เพิ่มเส้นทางใหม่

1. กรอกชื่อเมือง/โหนดในช่อง "จาก:" และ "ไป:"
2. ระบุระยะทางเป็นกิโลเมตร
3. กดปุ่ม "เพิ่ม"

### รีเซ็ตข้อมูล

- กดปุ่ม "รีเซ็ต" เพื่อคืนค่ากลับเป็นข้อมูลเริ่มต้น

## 🗺️ ข้อมูลตัวอย่าง

โปรแกรมมีข้อมูลเส้นทางระหว่าง 12 เมืองในประเทศไทย:

- กรุงเทพฯ, นครปฐม, ชลบุรี, อยุธยา
- ราชบุรี, เพชรบุรี, หัวหิน
- ระยอง, จันทบุรี
- ลพบุรี, นครสวรรค์, พิษณุโลก, เชียงใหม่

## 🎨 ฟีเจอร์พิเศษ

### แท็บต่างๆ

1. **ผลลัพธ์** - แสดงเส้นทางและขั้นตอนการคำนวณ
2. **คู่มือการใช้งาน** - วิธีใช้โปรแกรมแบบละเอียด
3. **Dijkstra's Algorithm** - อธิบายอัลกอริทึมและหลักการทำงาน
4. **ผู้สร้าง** - ข้อมูลโปรเจคและเทคโนโลยีที่ใช้

### การแสดงผล

- ใช้ Box Drawing Characters สำหรับ UI ที่สวยงาม
- แสดงเส้นทางแบบ Step-by-Step
- มี [เริ่มต้น] และ [จุดหมาย] ชัดเจน
- แสดงสรุปจำนวนโหนดและเส้นทาง

## 🔧 การปรับแต่ง

### เพิ่มเส้นทางเริ่มต้น

แก้ไข `setup_sample_graph()` ใน `main.py`:

```python
routes = [
    ("เมืองA", "เมืองB", ระยะทาง),
]
```

### ปรับแต่งสี

แก้ไข `COLORS` ใน `ui_styles.py`:

```python
COLORS = {
    'primary': '#667eea',
    'secondary': '#764ba2',
}
```

## 🏗️ สถาปัตยกรรม

**Modular Design:**

- `main.py` - Logic และ Event Handling
- `ui_components.py` - UI Components (Banner, Cards)
- `ui_content.py` - HTML Content (คู่มือ, อธิบาย)
- `ui_styles.py` - Stylesheets และ Icons
- `graph_algorithm.py` - Graph และ Algorithm

**ข้อดี:**

- Code อ่านง่ายและบำรุงรักษาง่าย
- แก้ไขแยกส่วนได้โดยไม่กระทบส่วนอื่น
- Reusable และ Scalable

## 📸 ภาพหน้าจอ

โปรแกรมมี UI ที่สวยงามและใช้งานง่าย:

- แบนเนอร์หัวข้อพร้อมชื่อโปรแกรม
- การ์ดคำนวณเส้นทางพร้อม dropdown
- การ์ดเพิ่มเส้นทางใหม่
- แท็บแสดงผลลัพธ์และคู่มือ

## 🎓 การเรียนรู้

โปรเจคนี้เหมาะสำหรับ:

- ศึกษา Dijkstra's Algorithm
- เรียนรู้โครงสร้างข้อมูล Graph และ Priority Queue
- ฝึกสร้าง GUI ด้วย PyQt6
- ทำความเข้าใจ Modular Programming

## 🤝 การมีส่วนร่วม

หากต้องการปรับปรุงโปรแกรม:

1. Fork โปรเจค
2. สร้าง Feature Branch
3. Commit การเปลี่ยนแปลง
4. Push ไปยัง Branch
5. สร้าง Pull Request

## 📝 License

โปรเจคนี้เป็น Open Source สามารถนำไปใช้และปรับปรุงได้ตามต้องการ

## 👨‍💻 ผู้พัฒนา

สร้างด้วย ❤️ โดยใช้ Python และ PyQt6

---

**Version:** 1.0.0  
**Last Updated:** 2024  
**Python:** 3.x  
**PyQt6:** 6.6.1
