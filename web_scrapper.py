import requests
from bs4 import BeautifulSoup

url_text = "https://www.booking.com/searchresults.en-gb.html?ss=Cochin%2C+India&efdco=1&label=en-in-booking-desktop-CmH43mrsjzqEEFQPgVycoAS652796016141%3Apl%3Ata%3Ap1%3Ap2%3Aac%3Aap%3Aneg%3Afi%3Atikwd-65526620%3Alp9149027%3Ali%3Adec%3Adm&aid=2311236&lang=en-gb&sb=1&src_elem=sb&src=index&dest_id=-2093645&dest_type=city&checkin=2026-01-26&checkout=2026-01-27&group_adults=2&no_rooms=1&group_children=0"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36"
}

response = requests.get(url_text, headers=headers)

if response.status_code == 200:
    html_text = response.text
    soup = BeautifulSoup(html_text, "html.parser")
    hotel_cards=soup.find_all('div',attrs={'data-testid':'property-card'})

    for hotel_card in hotel_cards:
        hotel_name = hotel_card.find('div',class_='b87c397a13').string.strip()
        hotel_price = hotel_card.find('span',attrs={'data-testid':'price-and-discounted-price'}).string.strip()
        hotel_location = hotel_card.find('span',class_='d823fbbeed f9b3563dd4').string.strip()
        hotel_rating = hotel_card.find('div',class_='f63b14ab7a f546354b44 becbee2f63').text.strip()
        hotel_score = hotel_card.find('div',class_='f63b14ab7a dff2e52086').text.strip()
        hotel_reviews = hotel_card.find('div',class_='fff1944c52 fb14de7f14 eaa8455879').text.split(" ")[0].strip()
        hotel_url = hotel_card.find('a').get('href')
        print(hotel_name,hotel_price,hotel_location)
        print(hotel_rating)
        print(hotel_score)
        print(hotel_reviews)
        print(hotel_url)
        print("")
    


elif response.status_code == 202:
    print("bot blocked by website")
else:
    print(response.status_code)
    print("Unsuccesful connection")
