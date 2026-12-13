from main import offer, get_offers, get_url

all_offers = get_offers("https://www.kleinanzeigen.de/s-iphone-15-pro/k0")
url = get_url(all_offers[0])

offer = offer(url)

print(offer.get_img())