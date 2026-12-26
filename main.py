import django_setup
from games.models import Game, Genre

action, _ = Genre.objects.get_or_create(name="Action")
adventure, _ = Genre.objects.get_or_create(name="Adventure")
rpg, _ = Genre.objects.get_or_create(name="RPG")

gta, _ = Game.objects.get_or_create(title="GTA V", release_year=2013, rating=9.5)
gta.genres.add(action, adventure)

witcher, _ = Game.objects.get_or_create(title="The Witcher 3", release_year=2015, rating=9.8)
witcher.genres.add(adventure, rpg)

cyberpunk, _ = Game.objects.get_or_create(title="Cyberpunk 2077", release_year=2020, rating=9.0)
cyberpunk.genres.add(action, rpg)
