
import sys
from bs4 import BeautifulSoup
import requests

if len(sys.argv) != 2:
    print("You did not enter URL.")
    print("Please run the program like this:")
    print("python scraper.py https://example.com")
    sys.exit()

url = sys.argv[1]

htmlWebPage = requests.get(url)
if htmlWebPage.status_code != 200:
    print("Failed to retrieve webpage")
    sys.exit()

htmlPlainTxt = htmlWebPage.text
htmlStrutured = BeautifulSoup(htmlPlainTxt, "html.parser")

print("Title:")
if htmlStrutured.title is not None:
    title_text = htmlStrutured.title.text
    title_text = title_text.strip()
    print(title_text)
else:
    print("No title is present in this web page")
print ("\n")

print("Body Text:")

allscriptstag = htmlStrutured.find_all("script")
for scripttags in allscriptstag:
    scripttags.extract()

allstylesTag = htmlStrutured.find_all("style")
for styleTags in allstylesTag:
    styleTags.extract()

finalTxt = htmlStrutured.get_text()

allLines = finalTxt.split("\n")

for line in allLines:
    line = line.strip()
    if line:
        print(line)
print("\n")

print("Outlinks:")

allLinks = htmlStrutured.find_all("a")

for link in allLinks:
    address = link.get("href")
    if address:
        print(address)
