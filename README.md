# Phishing Email Detection Model

## Overview
This project is a machine learning-based phishing email detection system built using Python and Scikit-learn. It classifies emails as "Phishing" or "Safe" based on textual content.

---

## Features
- Trains a model on phishing and legitimate email data
- Uses TF-IDF for feature extraction
- Applies Logistic Regression for classification
- Predicts whether an email is phishing or safe
- Displays accuracy and confusion matrix

---

## Technologies Used
- Python
- Scikit-learn
- Pandas
- Regular Expressions

---

## Project Structure
```
phishing_detector.py
```

---

## How to Run

1. Clone the repository:
```
git clone https://github.com/your-username/phishing-email-detector.git
```

2. Navigate to the project folder:
```
cd phishing-email-detector
```

3. Install dependencies:
```
pip install pandas scikit-learn
```

4. Run the program:
```
python phishing_detector.py
```

---

## Example

Input:
```
Enter an email message: Your account is locked click here to verify
```

Output:
```
Prediction: Phishing
```

---

## Learning Outcomes
- Understanding phishing detection techniques  
- Applying machine learning for classification  
- Using TF-IDF for text feature extraction  
- Evaluating models using accuracy and confusion matrix  

---

## Future Enhancements
- Use real-world large datasets  
- Improve accuracy with advanced models (Random Forest, SVM)  
- Build a web interface  
- Add URL-based feature analysis  

---

## Acknowledgment
This project was developed as part of a cybersecurity learning task to gain practical experience in phishing detection.
