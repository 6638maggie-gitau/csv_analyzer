import csv
import os


def load_data():
    data=[]

    try:
      print("Current directory:", os.getcwd())
      print("File location:", os.path.abspath("sales.csv"))
      print("File size:", os.path.getsize("sales.csv"), "bytes")
      with open("sales.csv","r") as file:
         reader=csv.DictReader(file)
         print("CSV columns:", reader.fieldnames)
      

         for row in reader:
            row["Quantity"]=int(row["Quantity"])
            row["Price"]=float(row["Price"])
            data.append(row)

      print("csv file loaded successfully!")

    except FileNotFoundError:
       print("Error: sales.csv file not found")
    return data



def display_records(data):
   if not data:
      print("No data available!")
      return
   for row in data:
      print(row)



def count_records(data):
   print("Total records:", len(data))



def calculate_total(data):
   total=0
   for row in data:
      total += row["Quantity"] * row["Price"]
   print("Total sales: ksh",total)



def calculate_avarage(data):
   if not data:
      print("No data available!")
      return
   total= sum(row["Price"] for row in data)
   average=total /len(data)
   print("Average producrt price: ksh",round(average,2))



def highset_price(data):
   if not data:
      print("No data available!")
      return

   highset=max(data, key=lambda row: row["Price"])
   print("Most expensive product:",highset["Product"])
   print("Price: ksh", highset["Price"])



def lowest_price(data):
   if not data:
      print("No data available!")
      return
   lowest =min(data, key=lambda row: row["Price"])
   print("Cheapest product:" ,lowest["Product"])
   print("Price: ksh",lowest["Price"])


def search_product(data):
   name=input("Enter the product name:").strip().lower()
   found =False

   for row in data:
      if row["Product"].lower()==name:
         print("Product found:", row)
         found=True

   if not found:
      print("Product not found")



def diaplay_columns(data):
   if data: 
    print("Available columns:", list(data[0].keys()))
   else:
      print("No data availble")



def export_report(data):
   if not data:
      print("No data available to export!")
      return

   total=sum(row["Quantity"] * row["Price"] for row in data)
   average=sum(row["Price"] for row in data) /len(data)

   with open("sales_report.txt" ,"w") as file:
      file.write("==CSV DATA ANALYSIS REPORT==")
      file.write("=" *30 +"\n")
      file.write(f"Total records:{len(data)} \n")
      file.write(f"Total sales: ksh {total:,.2f}\n")
      file.write(f"Average product price: ksh {average:,.2f}\n")

      print("Report exported successfully!")

def show_menu():
   print("==CSV DATA ANALYZER==")
   print("1.load_data")
   print("2.display_records")
   print("3.count_records")
   print("4.calculate_total")
   print("5.calculate_average")
   print("6.highest_price")
   print("7.lowest_price")
   print("8.search_product")
   print("9.display_columns")
   print("10.export_report")
   print("11.Exit")


def main():
   data=[]

   while True:
      show_menu()
      choice=input("Choose an option..")

      if choice=="1":
         data=load_data()
      elif choice=="2":
         display_records(data)
      elif choice=="3":
         count_records(data)
      elif choice=="4":
         calculate_total(data)
      elif choice=="5":
         calculate_avarage(data)
      elif choice=="6":
         highset_price(data)
      elif choice=="7":
         lowest_price(data)
      elif choice=="8":
         search_product(data)
      elif choice=="9":
         diaplay_columns(data)
      elif choice=="10":
         export_report(data)
      elif choice=="11":
         print("Have a good one")
         break
      else:
         print("Invalid option")


main()
   
   