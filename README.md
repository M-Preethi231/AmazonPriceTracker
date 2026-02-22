# Amazon Price Tracker 📉🛒

An **Amazon Price Tracker** that monitors product prices and notifies users when prices drop. This project helps users make smarter purchasing decisions by tracking historical price changes automatically.

---

## 🚀 Features

* 🔍 Track prices of Amazon products using product URLs
* 📉 Detect price drops automatically
* ⏰ Schedule regular price checks
* 📧 Email notifications when price goes below a target
* 🗂 Store price history for analysis
* ⚡ Simple and lightweight

---

## 🛠 Tech Stack

* **Language:** Python
* **Libraries:**

  * `requests`
  * `BeautifulSoup`
  * `smtplib`
  * `schedule`
* **Database (optional):** SQLite / CSV

---

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/amazon-price-tracker.git
   cd amazon-price-tracker
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## ⚙️ Configuration

1. Open `config.py` (or `.env` file)
2. Add the following details:

   ```env
   EMAIL=your_email@gmail.com
   PASSWORD=your_email_password
   TARGET_PRICE=999.99
   PRODUCT_URL=https://www.amazon.com/dp/PRODUCT_ID
   ```

> ⚠️ Use an **App Password** for Gmail instead of your real password.

---

## ▶️ Usage

Run the tracker:

```bash
python tracker.py
```

The script will:

* Fetch the current product price
* Compare it with the target price
* Send an email alert if the price drops

---

## 📊 Example Output

```
Current Price: $899.99
Target Price: $999.99
Alert sent! Price has dropped 🎉
```

---

## ❗ Limitations

* Amazon may block frequent requests
* HTML structure changes may break scraping
* Intended for educational purposes only

---

## 🔒 Disclaimer

This project is for **educational use only**. Scraping Amazon may violate their Terms of Service. Use responsibly.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch (`feature/awesome-feature`)
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this helpful, please ⭐ the repository!

Happy tracking! 🚀
