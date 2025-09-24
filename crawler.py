import requests
import re

def crawl(url):
    print()
    print("---------------------Root URL:---------------------")
    print(url)
    print("---------------------------------------------------")
    print()

    response = requests.get(url)

    hrefs = re.findall(r'href="(.*?)"', response.text)

    for ref in hrefs:
        split_url = ref.split("?")
        query_params = split_url[-1].split("&")

        print()

        print(f"------Child URL:------")
        print(split_url[0])
        print(f"----------------------")

        if(len(query_params) > 1):
            print("------Params------")
            for param in query_params:
                print(param)
            print("------------------")

        print()


    return hrefs

url = "https://google.com"

#for url in crawl("https://google.com"):
crawl(url)

