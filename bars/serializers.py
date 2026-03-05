from rest_framework import serializers
from .models import *


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'role']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class CategorySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

class StoreSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['store_name']

class ProductPhotosSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductPhotos
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class ProductListSerializer(serializers.ModelSerializer):
    products = ProductPhotosSerializer(many=True, read_only=True)
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'product_description', 'price', 'image_pr', 'products']

class StoreListSerializer(serializers.ModelSerializer):
    category = CategorySimpleSerializer()
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    good_grade = serializers.SerializerMethodField()
    class Meta:
        model = Store
        fields = ['id', 'store_name', 'category', 'store_image', 'avg_rating', 'count_people', 'good_grade']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


    def get_count_people(self, obj):
        return obj.get_count_people()


    def get_good_grade(self, obj):
        return obj.get_good_grade()

class ContactListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ["title",
            "contact_number",
            "social_network"]


class ContactDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ["title",
            "contact_number",
            "social_network"]

class ComboProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComboProduct
        fields = ['combo_name', "combo_description",
            "price", "combo_image"]


class ReviewSerializer(serializers.ModelSerializer):
    client_profile = UserProfileListSerializer()
    created_date = serializers.DateField(format('%d-%m-%Y'))
    class Meta:
        model = Review
        fields = ['client_profile', 'comment', 'stars', 'created_date']


class CategoryDetailSerializer(serializers.ModelSerializer):
    category_image = StoreListSerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['category_name', 'category_image']


class StoreDetailSerializer(serializers.ModelSerializer):
    category = CategorySimpleSerializer()
    owner = UserProfileSimpleSerializer()
    stores = ProductListSerializer(many=True, read_only=True)
    reviews_rating = ReviewSerializer(many=True, read_only=True)
    stores_product = ComboProductListSerializer(many=True, read_only=True)
    contacts = ContactListSerializer(many=True, read_only=True)
    class Meta:
        model = Store
        fields = ['store_name', 'category', 'store_image', 'store_description',
                  'address', 'owner', 'stores', 'reviews_rating', 'stores_product', 'contacts']


class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['store_name', 'store_image', 'store_description', 'address']

class ProductDetailSerializer(serializers.ModelSerializer):
    products = ProductPhotosSerializer(many=True, read_only=True)
    order_product = OrderSerializer(many=True, read_only=True)
    user_owner = UserProfileSimpleSerializer()
    category = CategorySimpleSerializer()
    store = StoreSimpleSerializer()
    created_date = serializers.DateField(format('%d-%m-%Y'))
    class Meta:
        model = Product
        fields = ["store", "category", "user_owner", "image_pr", "product_name", "product_description",
                  "price", "quantity", "created_date", "products", "order_product"]

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


class CourierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Courier
        fields = '__all__'



class ComboProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComboProduct
        fields = '__all__'


class CourierReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourierReview
        fields = '__all__'
