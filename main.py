import requests,smtplib
from datetime import datetime
from bs4 import BeautifulSoup
email="tempousee@gmail.com"
pswd="zakvohtppbicybjc"
#"https://www.amazon.in/Dell-Wm126-Black-Ambidextrous-Universal-Technology/dp/B01ALB3BW6"
""" "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7", 
    "Accept-Encoding": "gzip, deflate, br, zstd", 
    "Priority": "u=0, i", 
    "Sec-Ch-Ua": "\"Google Chrome\";v=\"135\", \"Not-A.Brand\";v=\"8\", \"Chromium\";v=\"135\"", 
    "Sec-Ch-Ua-Mobile": "?0", 
    "Sec-Ch-Ua-Platform": "\"Windows\"", 
    "Sec-Fetch-Dest": "document", 
    "Sec-Fetch-Mode": "navigate", 
    "Sec-Fetch-Site": "cross-site", 
    "Sec-Fetch-User": "?1", 
    "Upgrade-Insecure-Requests": "1","""
now = datetime.now()
time=f"{now.hour}:{now.minute}"
header={
    "Accept-Language":"en-US,en;q=0.9",
    "User_Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
}
amazon_response=requests.get(url="https://appbrewery.github.io/instant_pot/" ,headers=header)
amazon_data=amazon_response.text
soup=BeautifulSoup(amazon_data,"html.parser")
product=soup.find(name="span",id="productTitle")
product_dec=product.getText().split("\n")
product_title=product_dec[0]
price=soup.find(class_="a-price-whole")
price_value=price.getText().split(".")
product_price=int(price_value[0])
if time=="09:00" and product_price<100:
    with smtplib.SMTP("smtp.gmail.com",587) as connection:
        connection.starttls()
        connection.login(user=email,password=pswd)
        message=f"Subject:HurryUP Price Fall\n\n {product_title} is now available at price of {product_price} "
        connection.sendmail(from_addr=email,to_addrs="cherupellyraviteja2005@gmail.com",msg=message)
