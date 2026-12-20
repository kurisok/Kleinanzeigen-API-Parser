# Kleianzeigen-API-Parser
The project lets you extract listing data without having to dig into the site's HTML structure yourself. Most of the parsing logic is already built in just pass a link to a search page or a specific listing and call the functions you need.

# Dependencies
**Python 3.13**
<br>**Requests** — HTTP requests and session management</br>
**BeautifulSoup4** — HTML parsing and extraction
<br>**lxml** — HTML parser</br>

# Installation
1. Clone the repository:
```bash
git clone https://github.com/kurisok/Kleinanzeigen-API-Parser.git
```
2. Navigate to the project folder:
```bash
cd Kleinanzeigen-API-Parser
```
3. Install the required libraries:
```bash
pip install -r requirements.txt
```
or
```bash
pip install requests beautifulsoup4 lxml
```



# Features
***Search Page Scraping***
<br>Methods of the offer_page() class</br>
Get a list of listings from a search page:
| Function | Description | Return Type|
| :--- | :--- | :---|
| get_title() | Listing title | `str` |
| get_url() | Listing URL | `str` |
| get_price() | Listing price. | `str` |
| get_id() | Listing ID | `int` |

<br>***Single Listing Scraping***</br>
Methods of the offer() class
<br>Get data from a single listing page:</br>
| Function | Description | Return Type |
| :--- | :--- | :--- |
| `get_img()` | Image links | `list` |
| `get_title()` | Listing title | `str` |
| `get_price()` | Listing price or `"VB"` | `str` |
| `get_location()` | Seller location | `str` |
| `get_date()` | Listing active date (not implemented yet) | `str` |
| `get_viewad()` | View count (temporarily not working) | `int` |
| `get_details()` | Item details/specifications | `dict` |
| `get_description()` | Item description | `str` |
| `get_profile()` | Seller profile block (internal helper) | `Tag` / `None` |
| `get_name()` | Seller name | `str` |
| `get_achievement()` | Seller badges/achievements | `list` |
| `get_seller_type()` | Seller type (`True` for private seller, `False` otherwise) | `bool` |
| `get_wenn()` | Seller join date (`DD.MM.YYYY`) | `str` |
| `get_id()` | Listing ID | `int` |

***Additional functions***
| Function | Description | Return Type |
| :--- | :--- | :--- |
| `get_offers_carts(url, session)` | Retrieves offer cards from a search page | `list` |
| `get_next(url, session)` | Retrieves the next search page URL | `list` |
| `get_img_byte(url, name_file, save, session)` | Retrieves image bytes and optionally saves them | `list` |



# Usage examples
**1. Retrieving listing information**<br></br>
First, you need to import the offer class:
```python
from main import offer
```
To retrieve information about a listing, you need to create an instance of the offer class by passing the listing URL to it:
```python
item = offer("https://www.kleinanzeigen.de/s-anzeige/example/123456789-123-1234")
```
Once the object is created, you can use its methods to retrieve the required information:
```python
# Getting the title:
print(item.get_title())
# Getting the price:
print(item.get_price())
# Getting the location:
print(item.get_location())
# Getting the description:
print(item.get_description())
# Getting the item details:
print(item.get_details())   
```
**1.2 Retrieving seller information**<br></br>
Once the offer object is created, you can retrieve information about the seller:
```python
print(item.get_name())
print(item.get_seller_type())
print(item.get_wenn())
print(item.get_achievement())
```
**1.3 Retrieving listing images**<br></br>
The get_img() method returns a list of image URLs:
```python
images = item.get_img()

for image in images:
    print(image)
```
**2. Retrieving listings from a search page**<br></br>
The get_offers_carts() function is used to retrieve listings from a search page:
```python
from main import get_offers_carts, offer_page

url = "https://www.kleinanzeigen.de/s-iphone-15-pro/k0"

offers = get_offers_carts(url)

for cart in offers:
    item = offer_page(cart)

    print(item.get_title())
    print(item.get_price())
    print(item.get_url())
    print(item.get_id())
```
**3. Navigating to the next page**<br></br>
The get_next() function is used to retrieve the URL of the next search page
```python
from main import get_next

url = "https://www.kleinanzeigen.de/s-iphone-15-pro/k0"

next_page = get_next(url)

if next_page:
    print(next_page)
else:
    print("This is the last page")
```
**4. Downloading images**<br></br>
You can retrieve an image from a URL and save it to your computer:
```python
from main import offer, get_img_byte

item = offer("https://www.kleinanzeigen.de/s-anzeige/example/123456789-123-1234")

images = item.get_img()

name_file = 0

for image in images:
  name_file += 1
  
  get_img_byte(
      image_url,
      name_file=f"{name_file}.jpg",
      save=True
)
```



# Note
The HTML structure of Kleinanzeigen may change over time. If that happens, some parser functions may need to be updated.
Please use the parser responsibly and follow Kleinanzeigen's Terms of Service.
