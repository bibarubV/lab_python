#!/usr/bin/env python3

import requests
import sys
from datetime import datetime, date, time, timedelta
from bs4 import BeautifulSoup
from dataclasses import dataclass
from collections import defaultdict

afisha_domain_protocol = "https://kino-best.by"
afisha_city = "minsk"
afisha_date = date.today()+timedelta(days=1)
afisha_url = f"{afisha_domain_protocol}/{afisha_city}?date={afisha_date.isoformat()}"

@dataclass
class Movie:
    name: str
    link: str
    summary: str
    poster_url: str
    rating_score: float
    rating_source: str
    length: timedelta
    age: int
    genre: str

    def __str__(self):
        return f"Название: '{self.name}'\nСсылка: '{self.link}'\nОписание: '{self.summary}'\nПостер: '{self.poster_url}'\n" \
            f"Рейтинг: {self.rating_score}, {self.rating_source}\nХронометраж: {self.length}\nВозрастное ограничение: {self.age}+\n" \
            f"Жанр: {self.genre}"

@dataclass
class Cinema:
    name: str
    link: str

    def __str__(self):
        return f"Название: '{self.name}'\nСсылка: {self.link}"

@dataclass
class Screening:
    movie: Movie
    cinema: Cinema
    time: datetime
    price: float
    extras: str

    def __str__(self):
        return f"Фильм: '{self.movie.name}'\nКинотеатр: '{self.cinema.name}'\nВремя: {self.time.isoformat()}\nЦена: {self.price}\nДоп. информация: {self.extras}"

def main():
    # parsing
    movies = []
    cinemas = []
    screenings = []
    r = requests.get(afisha_url)
    r.raise_for_status()
    bs = BeautifulSoup(r.content, "lxml")
    root_div = bs.body.main.div.select("div.flex.flex-col.gap-5")
    for hour_section in root_div[0]("section", recursive=False):
        hour_section_ul = hour_section.ul
        for li in hour_section_ul.children:
            movie_article = li.article
            movie_poster = afisha_domain_protocol+movie_article.a.img["src"]
            movie_div = movie_article.div
            movie_name = movie_div.a.text
            movie_link = afisha_domain_protocol+movie_div.a["href"]
            movie_summary = movie_div.p.text if movie_div.p else None
            movie_divs = movie_div("div", recursive=False)
            movie_specs = movie_divs[0]
            movie_event = movie_divs[1]
            movie_specs = movie_specs("span", recursive=False)
            if len(movie_specs) == 2:
                movie_rating = movie_specs.pop(0)("span", recursive=False)
                movie_rating_score = float(movie_rating[0].text)
                movie_rating_source = movie_rating[1].text
            else:
                movie_rating_score, movie_rating_source = None, None
            movie_specs_attr = movie_specs[0].text.split(" · ")
            movie_length, movie_age = movie_specs_attr[-2:]
            movie_genre = movie_specs_attr[0] if len(movie_specs_attr) > 2 else None
            movie_length_split = movie_length.split()
            movie_length_hours, movie_length_minutes = 0, 0
            for i in range(0, len(movie_length_split), 2):
                n, units = movie_length_split[i:i+2]
                n = int(n)
                if units == "ч":
                    movie_length_hours = n
                elif units == "мин":
                    movie_length_minutes = n
            movie = None
            for m in movies:
                if m.link == movie_link:
                    movie = m
                    break
            if not movie:
                movie = Movie(movie_name, movie_link, movie_summary, movie_poster, movie_rating_score, movie_rating_source,
                                timedelta(hours=movie_length_hours, minutes=movie_length_minutes), int(movie_age.rstrip("+")),
                                movie_genre)
                movies.append(movie)
            event_sections = movie_event("section", recursive=False)
            movie_event_more = movie_event.details
            if movie_event_more:
                event_sections.extend(movie_event_more.div("section", recursive=False))
            for event_section in event_sections:
                cinema_name = event_section.a.text
                cinema_link = afisha_domain_protocol+event_section.a["href"]
                cinema = None
                for c in cinemas:
                    if c.link == cinema_link:
                        cinema = c
                        break
                if not cinema:
                    cinema = Cinema(cinema_name, cinema_link)
                    cinemas.append(cinema)
                for screening_li in event_section.ul.children:
                    screening_metadata = [t.text for t in screening_li.a.div.div("span", recursive=False)]
                    screening_time = time.strptime(screening_metadata[0], "%H:%M")
                    screening_price = float(screening_metadata[-1].removesuffix(" BYN")) if len(screening_metadata) > 1 else None
                    screening_extras = screening_metadata[1] if len(screening_metadata) > 2 else None
                    screening = Screening(movie, cinema, datetime.combine(afisha_date, screening_time), screening_price, screening_extras)
                    if screening not in screenings:
                        screenings.append(screening)
    # statistics
    screenings_by_cinema = defaultdict(int)
    min_ticket_price_screening = None
    max_ticket_price_screening = None
    avg_ticket_price = 0.
    paid_screenings = 0
    for s in screenings:
        screenings_by_cinema[s.cinema.name] += 1
        if s.price is not None:
            paid_screenings += 1
            avg_ticket_price += s.price
            if min_ticket_price_screening is None and max_ticket_price_screening is None:
                min_ticket_price_screening = s
                max_ticket_price_screening = s
                continue
            if s.price < min_ticket_price_screening.price:
                min_ticket_price_screening = s
            if s.price > max_ticket_price_screening.price:
                max_ticket_price_screening = s
    avg_ticket_price /= paid_screenings
    most_popular_cinema = max(screenings_by_cinema, key=screenings_by_cinema.get)
    # file i/o
    with open(sys.argv[1] if len(sys.argv) > 1 else "afisha.txt", "w", encoding="utf-8-sig") as f:
        f.write(f"Статистика для {afisha_url} на {afisha_date.isoformat()}\n")
        f.write(f"Минимальная стоимость билета: {min_ticket_price_screening.price} ('{min_ticket_price_screening.movie.name}' в '{min_ticket_price_screening.cinema.name}')\n")
        f.write(f"Максимальная стоимость билета: {max_ticket_price_screening.price} ('{max_ticket_price_screening.movie.name}' в '{max_ticket_price_screening.cinema.name}')\n")
        f.write(f"Средняя стоимость билета: {avg_ticket_price}\n")
        f.write(f"Самый загруженный кинотеатр: {most_popular_cinema} ({screenings_by_cinema[most_popular_cinema]} показов)\n")
        f.write(f"\n"+f"="*100+f"\n\n")
        for i, (name, items) in enumerate([("Кинотеатры", cinemas), ("Фильмы", movies), ("Показы", screenings)], start=1):
            f.write(f"{i}. {name}:\n\n")
            for item in items:
                f.write(str(item))
                f.write(f"\n\n")
            f.write(f"\n")

if __name__ == "__main__":
    main()
