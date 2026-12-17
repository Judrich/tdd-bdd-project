import random
from decimal import Decimal
import factory
from factory.fuzzy import FuzzyChoice, FuzzyDecimal
from service.models import Product


class ProductFactory(factory.Factory):
    """Creates fake products for testing."""

    class Meta:
        model = Product

    id = factory.Sequence(lambda n: n + 1)
    name = factory.Faker("word")
    description = factory.Faker("sentence")
    price = FuzzyDecimal(1.00, 999.99, 2)
    available = FuzzyChoice([True, False])
    category = FuzzyChoice(["FOOD", "CLOTHES", "ELECTRONICS", "HOME", "OTHER"])

    @factory.post_generation
    def set_price_or_rating(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            self.price = Decimal(str(extracted))
        elif getattr(self, "price", None) is None:
            self.price = Decimal(f"{random.uniform(5.0, 250.0):.2f}")
