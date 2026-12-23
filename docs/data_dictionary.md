# Data dictionary

Source file: `data/telco.csv` (Telco Customer Churn, Kaggle). It has 7,043 rows, one per customer, and 21 columns. The meanings below are read from the column names and values.

| Column | Meaning | Type | Values |
|---|---|---|---|
| customerID | Unique customer code | Text | 7,043 unique codes |
| gender | Customer's gender | Category | Female, Male |
| SeniorCitizen | Whether the customer is a senior citizen | Flag | 0 = no, 1 = yes |
| Partner | Has a partner | Category | Yes, No |
| Dependents | Has dependents | Category | Yes, No |
| tenure | Months with the company | Whole number | 0 to 72 |
| PhoneService | Has a phone service | Category | Yes, No |
| MultipleLines | Has more than one phone line | Category | Yes, No, No phone service |
| InternetService | Type of internet service | Category | DSL, Fiber optic, No |
| OnlineSecurity | Has the online security add-on | Category | Yes, No, No internet service |
| OnlineBackup | Has the online backup add-on | Category | Yes, No, No internet service |
| DeviceProtection | Has the device protection add-on | Category | Yes, No, No internet service |
| TechSupport | Has the tech support add-on | Category | Yes, No, No internet service |
| StreamingTV | Has streaming TV | Category | Yes, No, No internet service |
| StreamingMovies | Has streaming movies | Category | Yes, No, No internet service |
| Contract | Contract type | Category | Month-to-month, One year, Two year |
| PaperlessBilling | Receives bills electronically | Category | Yes, No |
| PaymentMethod | How the customer pays | Category | Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic) |
| MonthlyCharges | Amount charged each month | Decimal | 18.25 to 118.75 |
| TotalCharges | Amount charged so far | Decimal, stored as text | 11 blanks, all with tenure 0 |
| **Churn** | **Whether the customer left: the outcome being studied** | Category | Yes, No |

## Cleaning decisions

| Issue | Decision | Why |
|---|---|---|
| `TotalCharges` is text with 11 blanks | Converted to a number, blanks set to 0 | All 11 customers have zero tenure, so nothing has been billed yet |
| Possible duplicate customers | Checked: none found | Every `customerID` is unique |
| Other missing values | Checked: none found | |
| No new customers to score | 1,000 random customers held back from the analysis and training | They act as "new" customers for the call list |

After cleaning, 6,043 historical customers remain for the analysis, the model and the first two dashboard pages.
