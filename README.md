# Kleianzeigen-API-Parser
The project lets you extract listing data without having to dig into the site's HTML structure yourself. Most of the parsing logic is already built in just pass a link to a search page or a specific listing and call the functions you need.
# Features
***Search Page Scraping***
<br>Get a list of listings from a search page:</br>
| Function | Description | Return Type|
| :--- | :--- | :---|
| get_offers() | Listing all offer on Page | `list` |
| get_title(offer) | Listing title | `str` |
| get_url(offer) | Listing URL | `str` |
| get_price(offer) | Listing price. | `str` |

***Single Listing Scraping***
<br>Get data from a single listing page:</br>
| Function | Description | Return Type |
| :--- | :--- | :--- |
| `get_img()` | Image links | `list` |
| `get_title()` | Listing title | `str` |
| `get_price()` | Listing price or `"VB"` | `str` |
| `get_location()` | Seller location | `str` |
| `get_date()` | Listing active date (not implemented yet) | `None` |
| `get_viewad()` | View count (temporarily not working) | `str` / `int` |
| `get_details()` | Item details/specifications | `dict` |
| `get_description()` | Item description | `str` |
| `get_profile()` | Seller profile block (internal helper) | `Tag` / `None` |
| `get_name()` | Seller name | `str` |
| `get_achievement()` | Seller badges/achievements | `list` |
| `get_seller_type()` | Seller type (`True` for private seller, `False` otherwise) | `bool` |
| `get_wenn()` | Seller join date (`DD.MM.YYYY`) | `str` |
| `get_offer_id()` | Listing ID | `int` |

# Installation
1. Clone the repository:
```bash
git clone https://github.com/kurisok/Kleianzeigen-API-Parser.git
```
2. Navigate to the project folder:
```bash
cd Kleianzeigen-API-Parser
```
3. Install the required libraries:
```bash
pip install -r requirements.txt
```
or
```bash
pip install requests beautifulsoup4 lxml
```

# Note
The HTML structure of Kleinanzeigen may change over time. If that happens, some parser functions may need to be updated.
Please use the parser responsibly and follow Kleinanzeigen's Terms of Service.
