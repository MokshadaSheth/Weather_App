```md
# 🌦️ Command-Line Weather App (Python)

A beginner-friendly command-line weather application built using Python.  
It fetches real-time weather data for a user-specified city using the **OpenWeatherMap API** and displays essential information such as temperature, humidity, and weather conditions.

---

## 📌 Features

- Fetches **current weather data**
- Displays:
  - Temperature (°C)
  - Humidity (%)
  - Weather condition
- Secure API key handling using `.env`
- Basic error handling for invalid input and network issues

---

## 🛠️ Tech Stack

- Python 3
- OpenWeatherMap API
- `requests` library
- `python-dotenv` library

---

## 📂 Project Structure

```

weather-app/
│
├── weather_app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/weather-app.git
cd weather-app
````

### 2️⃣ Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 API Key Setup

1. Create an account at: [https://openweathermap.org/api](https://openweathermap.org/api)
2. Get your API key
3. Create a `.env` file in the project root:

```env
WEATHER_API_KEY=your_api_key_here
```

4. Make sure `.env` is added to `.gitignore`

---

## ▶️ How to Run the App

```bash
python weather_app.py
```

### Sample Output:

```
Enter city name: Pune

🌦️ Weather Information
City: Pune
Temperature: 29°C
Humidity: 65%
Condition: Clear sky
```

---

## 📦 requirements.txt

```
requests
python-dotenv
```

---

## ❗ Error Handling

* Invalid city name
* Empty input
* Network/API issues
* Missing API key

---

## 🚀 Future Enhancements

* Temperature unit conversion (°C / °F)
* Retry option without restarting the app
* GUI version using Tkinter or PyQt
* Hourly and daily forecasts

---

