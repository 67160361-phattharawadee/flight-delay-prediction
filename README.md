# ✈️ Flight Delay Prediction App

แอปพลิเคชันสำหรับทำนายว่าเที่ยวบินจะดีเลย์ 15 นาทีขึ้นไปหรือไม่
โดยใช้ข้อมูลสายการบินในสหรัฐอเมริกาและ Machine Learning Model

---

## 🎯 วัตถุประสงค์

- วิเคราะห์ข้อมูลการดีเลย์ของเที่ยวบินในสหรัฐอเมริกา
- หาปัจจัยที่ส่งผลต่อการดีเลย์
- สร้าง Model ทำนายว่าเที่ยวบินจะดีเลย์หรือไม่
- นำ Model ไป Deploy เป็น Web Application

---

## 📁 โครงสร้างไฟล์

```
📁 project/
├── data/                          ← โฟลเดอร์เก็บ Dataset
├── app.py                         ← Streamlit Web App
├── airline_delay_prediction.ipynb ← โค้ด Training Model
├── rf_model.pkl                   ← Random Forest Model
├── model_columns.pkl              ← Feature Columns
├── requirements.txt               ← Library ที่ใช้
└── README.md                      ← ไฟล์นี้
```

---

## 📊 Dataset

- **ที่มา:** [Kaggle — Airline On-Time Statistics and Delay Causes (BTS)](https://www.kaggle.com/datasets/daryaheyko/airline-on-time-statistics-and-delay-causes-bts)
- **ไฟล์:** Airline_Delay_Cause.csv
- **ข้อมูล:** สถิติการดีเลย์ของเที่ยวบินในสหรัฐอเมริกา รวบรวมจาก Bureau of Transportation Statistics (BTS)
- **Feature หลัก:**

| คอลัมน์ | ความหมาย |
|---------|---------|
| year | ปี |
| month | เดือน |
| carrier | รหัสสายการบิน |
| airport | รหัสสนามบิน |
| arr_flights | จำนวนเที่ยวบินทั้งหมด |
| arr_del15 | จำนวนเที่ยวบินที่ดีเลย์ ≥ 15 นาที |
| carrier_delay | ดีเลย์จากสายการบิน |
| weather_delay | ดีเลย์จากสภาพอากาศ |
| nas_delay | ดีเลย์จากระบบจราจรทางอากาศ |
| security_delay | ดีเลย์จากความปลอดภัย |
| late_aircraft_delay | ดีเลย์จากเครื่องบินมาสาย |

---

## ⚙️ ขั้นตอนการทำงาน

1. **โหลดและสำรวจข้อมูล** — ตรวจสอบโครงสร้าง ประเภทข้อมูล และสถิติเบื้องต้น
2. **จัดการ Missing Values** — เติม 0 ในคอลัมน์ delay และเติม Median ในคอลัมน์อื่น
3. **วิเคราะห์ข้อมูล (EDA)** — วาดกราฟ Distribution, Correlation, Trend และ Top Airlines
4. **เตรียม Feature** — แปลง Categorical เป็น Numeric ด้วย One-Hot Encoding
5. **แบ่งข้อมูล** — Train 80% / Test 20%
6. **เทรน Model** — เปรียบเทียบ Logistic Regression และ Random Forest
7. **วัดผล** — Accuracy, Classification Report, Confusion Matrix
8. **บันทึก Model** — บันทึกด้วย Pickle
9. **Deploy** — นำ Model ขึ้น Streamlit Cloud

---

## 🤖 Model

| Model | ความสามารถ |
|-------|-----------|
| Logistic Regression | Model พื้นฐาน ใช้เปรียบเทียบ |
| **Random Forest** | **Model หลักที่ใช้งานจริง** |

---

## 🚀 วิธีรันบนเครื่อง

```bash
# 1. ติดตั้ง Library
pip install -r requirements.txt

# 2. รันแอป
streamlit run app.py
```

---

## 📦 Library ที่ใช้

```
streamlit
pandas
numpy
scikit-learn
matplotlib
seaborn
```

---

## 🔗 Demo

👉 [เปิดแอป Streamlit]([ใส่ลิงก์หลัง Deploy](https://flight-delay-prediction-rcdsrd48rdsc7herfkf8xa.streamlit.app/))

---

## 👨‍💻 จัดทำโดย

- ชื่อ: ภัทรวดี โชควิสิฐกุล
- รหัสนักศึกษา: 67160361
- วิชา: Data Science and Data Mining   89022667

