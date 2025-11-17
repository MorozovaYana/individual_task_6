from datetime import datetime

class BloggerStore:
    def __init__(self):
        # sample data; keys are integer IDs
        self._profiles = {
            1: {
                'id': 1,
                'name': 'svit.books',
                'slug': 'svit-books',
                'category': 'Book blogger',
                'short': 'Книжки, література',
                'social': {
                    'tik-tok': 'https://www.tiktok.com/@svit.books',
                },
                'posts': [
                    {'title': 'Як зекономити на акціях в книгарнях', 'type': 'article', 'date': '2025-08-10'},
                    {'title': '10 найкращих книг жанру детектив', 'type': 'video', 'date': '2025-06-05'},
                ],
                'bio': 'Світлана Ігорівна. Путівниця у світ книжок.'
            },
            2: {
                'id': 2,
                'name': 'eslavasabio',
                'slug': 'eslavasabio',
                'category': 'Book blogger',
                'short': 'Огляди книг та поради з догляду бібліотеки',
                'social': {
                    'tik-tok': 'https://www.tiktok.com/@eslavasabio',
                    'telegram': 't.me/eslavasabio_books',
                },
                'posts': [
                    {'title': 'Розпакування нової книжки', 'type': 'video', 'date': '2025-11-01'},
                    {'title': 'Перелік корисних порад щодо догляду бібліотеки вдома', 'type': 'article', 'date': '2025-10-15'},
                ],
                'bio': 'Eslava Sabio з Рівного. Найгарніша бібліотека в укр буктоці.'
            },
            3: {
                'id': 3,
                'name': 'stepova_rusalka',
                'slug': 'stepova-rusalka',
                'category': 'Book blogger',
                'short': 'Фанатам книжкових фентезі-косплеїв — сюди',
                'social': {
                    'tik-tok': 'https://www.tiktok.com/@stepova_rusalka?'
                },
                'posts': [
                    {'title': 'Чотири книжкові новинки, які заінтригували нас', 'type': 'article', 'date': '2025-09-20'},
                ],
                'bio': 'Кучкрява Ю. Книжки,косплеї,жарти,творчість і блискавки.'
            },
        }

        # example news items (each item has id, title, source, date)
        self._news = [
            {'id': 1, 'title': 'svit.books розповідає як зекономити на акціях в книгарнях', 'source': 'svit.books', 'date': '2025-11-01'},
            {'id': 2, 'title': 'eslavasabio виклала розпакування нової книжки', 'source': 'eslavasabio', 'date': '2025-08-12'},
            {'id': 3, 'title': 'stepova_rusalka зробила новий косплей до фентезі-книги', 'source': 'stepova_rusalka', 'date': '2025-09-21'},
        ]

    def list_profiles(self):
        # return profiles sorted by id
        return [self._profiles[k] for k in sorted(self._profiles.keys())]

    def get_profile_by_id(self, id_):
        return self._profiles.get(int(id_), None)

    def get_profile_by_slug(self, slug):
        for p in self._profiles.values():
            if p.get('slug') == slug:
                return p
        return None

    def list_news(self):
        # return news sorted by date descending
        return sorted(self._news, key=lambda x: x['date'], reverse=True)

    def latest_news(self, limit=3):
        return self.list_news()[:limit]


# singleton store for the app
STORE = BloggerStore()


