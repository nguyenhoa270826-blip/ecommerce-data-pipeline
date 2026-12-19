import pandas as pd
df=pd.read_csv("data/raw/Online_Retail.csv",encoding='ISO-8859-1')
print(len(df))  # Số lượng dòng dữ liệu
df['InvoiceDate']=pd.to_datetime(df['InvoiceDate'], format='%m/%d/%y %H:%M')  # Chuyển cột InvoiceDate sang kiểu datetime  
df=df.drop_duplicates()
print(len(df))  # Số lượng dòng dữ liệu sau khi loại bỏ các dòng trùng lặp
df['InvoiceNo']=df['InvoiceNo'].astype(str).str.strip()  # Chuyển cột InvoiceNo sang kiểu string và loại bỏ khoảng trắng thừa
cancelled_mask=df['InvoiceNo'].str.startswith('C')  # Tạo mặt nạ để lọc các dòng bị hủy đơn hàng
print(cancelled_mask.sum())  # Số lượng đơn hàng bị hủy
df=df[~cancelled_mask]  # Lọc ra các dòng không bị hủy đơn hàng
print(len(df))  # Số lượng dòng dữ liệu sau khi loại bỏ các đơn hàng bị hủy
print((df['Quantity']<=0).sum())  # Số lượng đơn hàng có số lượng âm
df=df[df['Quantity']>0]
print((df['UnitPrice']<=0).sum())  # Số lượng đơn hàng có giá âm
df=df[df['UnitPrice']>0]
print(len(df))  # Số lượng dòng dữ liệu sau khi loại bỏ các đơn hàng có số lượng âm và giá âm
df['Description']=df['Description'].fillna('Unknown').str.strip()
df["StockCode"] = df["StockCode"].astype(str).str.strip()
df["Country"] = df["Country"].astype(str).str.strip()
df['CustomerID']=df['CustomerID'].astype('Int64')  # Chuyển cột CustomerID sang kiểu Int64 để giữ nguyên giá trị NaN 
# "Int64" với chữ I hoa là kiểu số nguyên cho phép ô trống của Pandas. Sau dòng này, mã khách hàng hiện đúng dạng 17850, còn ô trống hiện là <NA>.
df['Revenue']=(df['Quantity']*df['UnitPrice']).round(2)  # Tạo cột Revenue bằng cách nhân Quantity với UnitPrice và làm tròn đến 2 chữ số thập phân 
df=df.sort_values('InvoiceDate')  # Sắp xếp dữ liệu theo cột InvoiceDate, ngày tăng dần, đỡn cũ nhát lên trước
print("\nKiểm chứng sau làm sạch:")
print("Số dòng cuối cùng:", len(df))
print("Số cột:", df.shape[1])
print("Giá trị thiếu mỗi cột:")
print(df.isna().sum())
print("Số dòng trùng lặp:", df.duplicated().sum())
print("Quantity nhỏ nhất:", df["Quantity"].min())
print("UnitPrice nhỏ nhất:", df["UnitPrice"].min())
print("Ngày sớm nhất:", df["InvoiceDate"].min())
print("Ngày muộn nhất:", df["InvoiceDate"].max())
print("Tổng doanh thu:", df["Revenue"].sum())
df.to_csv("data/processed/Online_Retail_clean.csv", index=False, date_format='%Y-%m-%d %H:%M:%S')  # Lưu dữ liệu đã làm sạch vào file CSV mới, không lưu chỉ số dòng
