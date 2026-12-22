#!/usr/bin/env python3

import requests
from datetime import date, timedelta
from bs4 import BeautifulSoup

afisha_url = f"https://kino-best.by/minsk?date={(date.today()+timedelta(days=1)).isoformat()}"

def main():
    # <div class="flex flex-col gap-5"> - все сеансы
        # section - сеансы почасово
        # внутри ul, каждый li - article
            # в article есть a - ссылка на страницу фильма и постер -
            # и div с инф-ой о фильме, внутри него - еще div с секциями-сеансами
    r = requests.get(afisha_url)
    r.raise_for_status()
    bs = BeautifulSoup(r.content, "lxml")
    root_div = bs.body.main.div.select("div.flex.flex-col.gap-5")
    for hour_section in root_div[0]("section", recursive=False):
        hour_section_ul = hour_section.ul
        for li in hour_section_ul.children:
            movie_article = li.article
            poster = movie_article.a.img["src"]
            print(poster)
            movie_div = movie_article.div
            movie_name = movie_div.a.text
            movie_link = movie_div.a["href"]
            print(movie_name, movie_link)
            if len(movie_div("p", recursive=False)) == 1:
                movie_description = movie_div.p.text
            movie_divs = movie_div("div", recursive=False)
            movie_specs = movie_divs[0]
            movie_event = movie_divs[1]
            movie_specs = movie_specs("span", recursive=False)
            if len(movie_specs) == 2:
                movie_rating = movie_specs.pop(0)("span", recursive=False)
                movie_rating_score = movie_rating[0].text
                movie_rating_source = movie_rating[1].text
            movie_specs_attr = movie_specs[0].text.split(" · ")
            movie_length, movie_age = movie_specs_attr[-2:]
            if len(movie_specs_attr) > 2:
                movie_genre = movie_specs_attr[0]
            print(movie_genre, movie_length, movie_age, sep="; ")
            event_sections = movie_event("section", recursive=False)
            movie_event_more = movie_event.details
            if movie_event_more:
                event_sections.extend(movie_event_more.div("section", recursive=False))
            for event_section in event_sections:
                cinema_name = event_section.a.text
                cinema_link = event_section.a["href"]
                print(cinema_name)
                for screening_li in event_section.ul.children:
                    screening_metadata = [t.text for t in screening_li.a.div.div("span", recursive=False)]
                    screening_time = screening_metadata[0]
                    if len(screening_metadata) > 1:
                        screening_price = screening_metadata[-1]
                    if len(screening_metadata) > 2:
                        screening_extras = screening_metadata[1]
                    print(screening_metadata)
        pass

if __name__ == "__main__":
    main()
