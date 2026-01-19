import requests
from bs4 import BeautifulSoup

url_text = "https://www.booking.com/searchresults.en-gb.html?ss=Cochin%2C+India&efdco=1&label=en-in-booking-desktop-CmH43mrsjzqEEFQPgVycoAS652796016141%3Apl%3Ata%3Ap1%3Ap2%3Aac%3Aap%3Aneg%3Afi%3Atikwd-65526620%3Alp9149027%3Ali%3Adec%3Adm&aid=2311236&lang=en-gb&sb=1&src_elem=sb&src=index&dest_id=-2093645&dest_type=city&checkin=2026-01-26&checkout=2026-01-27&group_adults=2&no_rooms=1&group_children=0"

headers = {
    'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_8 rv:4.0; km-KH) AppleWebKit/533.14.2 (KHTML, like Gecko) Version/5.0.3 Safari/533.14.2'
}

response = requests.get("https://httpbin.org/get",headers=headers)
print(response.json())