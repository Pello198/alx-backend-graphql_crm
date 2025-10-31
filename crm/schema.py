import graphene
from graphene_django import DjangoObjectType
from crm.models import Product

# GraphQL type for Product model
class ProductType(DjangoObjectType):
    class Meta:
        model = Product
        fields = ("id", "name", "stock")

# Mutation definition
class UpdateLowStockProducts(graphene.Mutation):
    class Arguments:
        increment = graphene.Int(required=False, default_value=10)

    success = graphene.Boolean()
    message = graphene.String()
    updated_products = graphene.List(ProductType)

    def mutate(self, info, increment):
        # Find low-stock products
        low_stock_products = Product.objects.filter(stock__lt=10)

        if not low_stock_products.exists():
            return UpdateLowStockProducts(
                success=False,
                message="No low-stock products found.",
                updated_products=[],
            )

        # Restock by incrementing each product’s stock
        updated = []
        for product in low_stock_products:
            product.stock += increment
            product.save()
            updated.append(product)

        return UpdateLowStockProducts(
            success=True,
            message=f"{len(updated)} product(s) restocked successfully.",
            updated_products=updated,
        )

# Schema registration
class Mutation(graphene.ObjectType):
    update_low_stock_products = UpdateLowStockProducts.Field()

# If you already have other queries/mutations, just merge this into them
schema = graphene.Schema(mutation=Mutation)
class Query(graphene.ObjectType):
    total_customers = graphene.Int()
    total_orders = graphene.Int()
    total_revenue = graphene.Float()

    def resolve_total_customers(root, info):
        return Customer.objects.count()

    def resolve_total_orders(root, info):
        return Order.objects.count()

    def resolve_total_revenue(root, info):
        return sum(order.total_amount for order in Order.objects.all())

schema = graphene.Schema(query=Query)