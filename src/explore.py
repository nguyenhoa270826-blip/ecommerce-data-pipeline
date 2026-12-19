import pandas as pd
df=pd.read_csv("data/raw/Online_Retail.csv",encoding='ISO-8859-1')
print(df.head(5))
print(df.shape) # Số lượng dòng và cột dữ liệu
print (df.columns)
print(df.isna().sum())      #Cột nào thiếu giá trị, thiếu bao nhiêu
print(df.duplicated().sum())  #Có bao nhiêu dòng bị trùng lặp
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], format='%m/%d/%y %H:%M')  #Chuyển cột InvoiceDate sang kiểu datetime   
print(df['InvoiceDate'].min())  #Ngày nhỏ nhất
print(df['InvoiceDate'].max())  #Ngày lớn nhất
cancelled=df[df['InvoiceNo'].astype(str).str.startswith('C')]  #Lọc ra các dòng bị hủy đơn hàng    
negative_quantity=df[df['Quantity']<0]  #Lọc ra các dòng có số lượng âm
negative_price=df[df['UnitPrice']<0]  #Lọc ra các dòng có giá âm    
print(len(cancelled))   # Số lượng đơn hàng bị hủy
print(len(negative_quantity))   # Số lượng đơn hàng có số lượng âm
print(len(negative_price))  # Số lượng đơn hàng có giá âm

