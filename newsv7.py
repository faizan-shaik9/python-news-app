import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()



print("1. Search News")
print("2. View Saved Articles")
print("3. clear saved Articles")
print("4. Exit")

menu=(input("choose:"))
if menu == "1":
    topic=input("enter a topic:")
    art_no=int(input("how many articles you want to print:"))

    api_key = os.getenv("NEWS_API_KEY")
    url = "https://newsapi.org/v2/everything?q=" + topic + "&apiKey=" + api_key


    response=requests.get(url)
    if response.status_code == 200:
       data=response.json()
       again="y"
       while again =="y":
           for i,article in enumerate(data["articles"][:art_no],start=1):
                print("news",i,article["title"])
           try:
                choice = int(input("enter your number "))
                if choice < 1 or choice > art_no:
                    print("Invalid article number")
                    continue
           except:
                print("enter a number")
                continue 

           article=data["articles"][choice - 1]   
        
           print("\n" + "-" * 50)
           print("Title:", article["title"])
           print("Author:", article["author"])
           print("Description:", article["description"])
           print("Published:", article["publishedAt"])
           print("URL:", article["url"])
           print("-" * 50)

           save=input("\nsave article? (y/n):")
           if save == "y":
               with open("news.txt","a")as f:
                f.write(article["title"]+ "\n")
            
           again=input("\n Read another article? (y/n):")
    else:
     print("invalid")  



elif menu=="2":
    with open ("news.txt","r")as f:
        data1=f.read()
        print(data1)
elif menu =="3":
    with open ("data,txt","w")as f:
        pass
    print("saved articles cleared")

elif menu == "4":
    print("goodbye")
else:
    print("invalid option")            