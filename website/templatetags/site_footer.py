from django import template
from django.utils.timezone import localdate

from website.models import Movie

register = template.Library()

FOOTER_CITIES = (
    ("Mumbai", "mumbai"),
    ("Delhi-NCR", "national-capital-region-ncr"),
    ("Chennai", "chennai"),
    ("Bengaluru", "bengaluru"),
    ("Hyderabad", "hyderabad"),
    ("Pune", "pune"),
    ("Ahmedabad", "ahmedabad"),
    ("Kolkata", "kolkata"),
    ("Kochi", "kochi"),
)

CITY_SECTIONS = (
    ("Cinemas", "https://in.bookmyshow.com/{city}/cinemas"),
    ("Plays", "https://in.bookmyshow.com/explore/plays-{city}"),
    ("Activities", "https://in.bookmyshow.com/explore/activities-{city}"),
)


@register.inclusion_tag("website/footer.html", takes_context=True)
def site_footer(context):
    return {
        "city_sections": [
            (category, [(city, url.format(city=slug)) for city, slug in FOOTER_CITIES])
            for category, url in CITY_SECTIONS
        ],
        "footer_movies": Movie.objects.filter(release_date__lte=localdate())
        .order_by("-release_date", "pk")[:10],
        "user": context.get("user"),
    }
