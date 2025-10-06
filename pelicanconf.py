AUTHOR = 'Shi'
SITENAME = 'Shis DevBlog'
SITETITLE = 'Shi Blogs'
SITESUBTITLE ='Software Entwicklung und mehr...'
SITEURL = 'https://ShiShidigital.github.io'  # Wichtig für GitHub Pages!

PATH = "content"

TIMEZONE = 'Europe/Berlin'

DEFAULT_LANG = 'de'

# Feed generation is usually not desired when deusing GitHub Pages
# FEED_ALL_ATOM = None
# CATEGORY_FEED_ATOM = None
# TRANSLATION_FEED_ATOM = None
# AUTHOR_FEED_ATOM = None
# AUTHOR_FEED_RSS = None

# Blogroll (Links im Footer/Sidebar)
LINKS = (
    ("GitHub", "https://github.com/ShiShidigital"),
)

# Social widget
SOCIAL = (
    ("github", "https://github.com/ShiShidigital"),
)

DEFAULT_PAGINATION = 5

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

STATIC_PATHS = ['images']   # Ordner content/images

ARTICLE_ORDER_BY = 'date'
REVERSE_ARTICLE_ORDER = True

DISPLAY_PAGES_ON_MENU = True # Statische Seiten im Hauptmenü
DISPLAY_CATEGORIES_ON_MENU = True # Zeigt Kategorien im Hauptmenü

MENUITEMS = ( ('Tags', '/tags.html'),('Archiv', '/archives.html'),)