from sklearn.tree import DecisionTreeClassifier

# 1. Past Labeled Data (exact same bank loan example!)
# Feature (X): [CIBIL Score , property (Lakhs) , Bank Balance (Lakhs)]

X = [
    [812 , 120 , 6.4],      # Aarac -> Approved
    [545 , 0 , 0.38],       # Priya -> Rejected
    [760 , 85 , 4.8],       # Rahul -> Approved
    [698 , 40 , 2.1],       # Sheha -> Approved
    [512 , 12 , 0.22],      # Vikram -> Rejected  
    [790 , 200 , 9.5],      # Ananya -> Approved
    [601 , 0 , 0.65],       # Karan -> Rejected
]

# Labels (y): 1 = Approved , 0 = Rejected
y = [1 , 0 , 1 , 1 , 0 , 1 , 0]

# 2. Training - model learns the pattern from data
model1 = DecisionTreeClassifier(random_state=42)
model1.fit(X , y)

# 3. Inference - predicate for brand-new unseen applications
rohan = [[780 , 85 , 4.8]]     #Good CIBIL , 85 lakh Property , 4.8 lakh balance
risky = [[520 , 0 , 0.25]]     # Low CIBIL , no property , 25k balance

print("Rohan Loan Status :" , "Approved" if model1.predict(rohan)[0] == 1 else "Rejected")
print("Risky Loan Status :" , "Approved" if model1.predict(risky)[0] == 1 else "Rejected")