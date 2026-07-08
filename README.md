# 💳 Credit Card Fraud Detection using Random Forest

## Overview

This project is a Credit Card Fraud Detection System built using the Random Forest Classifier. The model predicts whether a transaction is fraudulent or legitimate. The model is deployed using Flask as a REST API and tested using Postman.

---

## Features

- Credit Card Fraud Detection
- Random Forest Classifier
- Flask REST API
- JSON Request & Response
- Tested with Postman

---

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Pickle
- Postman

---

## Project Structure
```
Credit-Card-Fraud-Detection/
│── data/
│     └──credit_crad_fraud_custom.csv
│── model/
│     ├── model.pkl
│     └── scaler.pkl
│── images/
│     ├── postman-request.png
│     └── postman-response.png
│── app.py
│── train.py
│── requirements.txt
│── README.md

```

## Installation
```
git clone https://github.com/afzal-khan2872/credit-card-fraud-detection.git
```bash
cd credit-card-fraud-detection


bash
pip install -r requirements.txt


bash
python app.py

```

## API Endpoint

**POST /**

### Sample Request
```

json
{
  "transaction_amount": 85000,
  "user_age": 45,
  "user_gender": 1,
  "device_type": 0,
  "is_international": 1,
  "previous_fraud_flag": 1,
  "transaction_frequency": 30,
  "account_balance": 20000,
  "fraud_risk_score": 0.95,
  "hour": 2,
  "balance_ratio": 4.2,
  "high_amount_flag": 1,
  "merchant_Flipkart": 0,
  "merchant_Swiggy": 0,
  "merchant_Unknown": 1,
  "merchant_Zomato": 0,
  "category_Food": 0,
  "category_Luxury": 1,
  "category_Shopping": 0,
  "category_Transport": 0,
  "user_city_Delhi": 1,
  "user_city_Indore": 0,
  "user_city_Mumbai": 0,
  "user_city_Pune": 0,
  "user_city_Bhopal": 0
}
```
### Sample Response
```
json
{
  "prediction": "Fraudulent Transaction"
}
```


## Postman Request

![Postman Request](images/postman-request.png)

---

## Postman Response

![Postman Response](images/postman-response.png)

---

## Future Improvements

- Add a Frontend Interface
- Deploy the API on Cloud
- Improve Model Accuracy



## Author 👨‍💻

**Afzal Khan**

Aspiring Data Scienctist

GitHub: https://github.com/afzal-khan2872


## License 📄

This project is created for educational and learning purposes. Feel free to use and modify it for learning and academic projects.