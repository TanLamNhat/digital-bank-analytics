import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker('vi_VN')
np.random.seed(42)
random.seed(42)
N_CUSTOMERS = 5000
N_TRANSACTIONS = 500000

# --- Bảng 1: Khách hàng ---
customers = pd.DataFrame({
    'customer_id': [f'CUS{i:05d}' for i in range(1, N_CUSTOMERS+1)],
    'full_name':   [fake.name() for _ in range(N_CUSTOMERS)],
    'age':         np.random.randint(18, 65, N_CUSTOMERS),
    'gender':      np.random.choice(['Nam','Nữ'], N_CUSTOMERS),
    'city':        np.random.choice(['HCM','Hà Nội','Đà Nẵng','Cần Thơ','Hải Phòng'],
                       N_CUSTOMERS, p=[0.4,0.3,0.15,0.1,0.05]),
    'segment':     np.random.choice(['Mass','Silver','Gold','Platinum'],
                       N_CUSTOMERS, p=[0.5,0.3,0.15,0.05]),
    'onboard_date': [fake.date_between(start_date='-3y', end_date='today')
                       for _ in range(N_CUSTOMERS)],
    'kyc_status':  np.random.choice(['verified','pending','rejected'],
                       N_CUSTOMERS, p=[0.8,0.15,0.05]),
})

# Tính churn dựa trên logic thực tế
def calculate_churn(row):
    score = 0
    # KYC chưa verify → dễ churn hơn
    if row['kyc_status'] == 'pending':
        score += 2
    elif row['kyc_status'] == 'rejected':
        score += 4
    # Mass segment → dễ churn hơn
    if row['segment'] == 'Mass':
        score += 2
    elif row['segment'] == 'Silver':
        score += 1
    # Tuổi trẻ → dễ churn hơn
    if row['age'] < 25:
        score += 1
    # Random factor
    score += np.random.randint(0, 4)
    return 1 if score >= 6 else 0

customers['is_churned'] = customers.apply(
    calculate_churn, axis=1
)

# --- Bảng 2: Tài khoản ---
accounts = pd.DataFrame({
    'account_id':   [f'ACC{i:06d}' for i in range(1, N_CUSTOMERS+1)],
    'customer_id':  customers['customer_id'],
    'account_type': np.random.choice(['Thanh toán','Tiết kiệm','Đầu tư'],
                        N_CUSTOMERS, p=[0.6,0.3,0.1]),
    'open_date':    customers['onboard_date'],
    'balance':      np.round(np.random.exponential(15000000, N_CUSTOMERS), -3),
    'status':       np.random.choice(['active','inactive','frozen'],
                        N_CUSTOMERS, p=[0.85,0.1,0.05]),
})

# --- Bảng 3: Giao dịch ---
# Tạo mapping account_id -> segment
acc_to_segment = dict(zip(
    accounts['account_id'],
    accounts['customer_id'].map(
        dict(zip(customers['customer_id'], customers['segment']))
    )
))

# Amount trung bình theo segment — giống thực tế ngân hàng
def get_amount(account_id):
    segment = acc_to_segment.get(account_id, 'Mass')
    if segment == 'Platinum':
        return np.round(np.random.exponential(5000000), -3)
    elif segment == 'Gold':
        return np.round(np.random.exponential(2000000), -3)
    elif segment == 'Silver':
        return np.round(np.random.exponential(1000000), -3)
    else:
        return np.round(np.random.exponential(300000), -3)

acc_ids   = accounts['account_id'].tolist()
txn_types = ['Chuyển khoản','Thanh toán QR','Nạp tiền',
             'Rút ATM','Thanh toán bill','Mua sắm online']
txn_type_p = [0.30,0.25,0.15,0.10,0.12,0.08]

# Generate các cột không phụ thuộc amount trước
txn_account_ids = [random.choice(acc_ids) for _ in range(N_TRANSACTIONS)]

transactions = pd.DataFrame({
    'txn_id':     [f'TXN{i:07d}' for i in range(1, N_TRANSACTIONS+1)],
    'account_id': txn_account_ids,
    'txn_type':   np.random.choice(txn_types, N_TRANSACTIONS, p=txn_type_p),
    'amount':     [get_amount(acc_id) for acc_id in txn_account_ids],
    'txn_date':   [fake.date_time_between(start_date='-1y', end_date='now')
                    for _ in range(N_TRANSACTIONS)],
    'status':     np.random.choice(['success','failed','pending'],
                      N_TRANSACTIONS, p=[0.92,0.05,0.03]),
    'channel':    np.random.choice(['App','Web','ATM','POS'],
                      N_TRANSACTIONS, p=[0.55,0.20,0.15,0.10]),
})
# --- Bảng 4: Sản phẩm ---
products = pd.DataFrame({
    'product_id':   ['PROD001','PROD002','PROD003','PROD004','PROD005'],
    'product_name': ['Thẻ Visa Platinum','Vay tiêu dùng','Gửi tiết kiệm 12M','Bảo hiểm nhân thọ','Ví điện tử'],
    'category':     ['Thẻ','Tín dụng','Tiết kiệm','Bảo hiểm','Thanh toán'],
    'monthly_fee':  [150000, 0, 0, 200000, 0],
    'interest_rate':[0, 0.18, 0.065, 0, 0],
})

# --- Bảng 5: Đăng ký sản phẩm ---
cust_ids = customers['customer_id'].tolist()
n_sub = N_CUSTOMERS * 2
subscriptions = pd.DataFrame({
    'sub_id':      [f'SUB{i:05d}' for i in range(1, n_sub+1)],
    'customer_id': [random.choice(cust_ids) for _ in range(n_sub)],
    'product_id':  np.random.choice(products['product_id'], n_sub),
    'sub_date':    [fake.date_between(start_date='-2y', end_date='today')
                     for _ in range(n_sub)],
    'status':      np.random.choice(['active','cancelled'], n_sub, p=[0.75,0.25]),
})

# --- Lưu file ---
customers.to_csv('data/customers.csv', index=False, encoding='utf-8-sig')
accounts.to_csv('data/accounts.csv', index=False, encoding='utf-8-sig')
transactions.to_csv('data/transactions.csv', index=False, encoding='utf-8-sig')
products.to_csv('data/products.csv', index=False, encoding='utf-8-sig')
subscriptions.to_csv('data/subscriptions.csv', index=False, encoding='utf-8-sig')

print("Tao du lieu thanh cong!")
print(f"  Khach hang: {len(customers):,}")
print(f"  Giao dich:  {len(transactions):,}")
print(f"  Dang ky SP: {len(subscriptions):,}")