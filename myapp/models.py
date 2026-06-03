from django.db import models

class ProductItem(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    # New Image Field (blank=True, null=True allows products to not have an image)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class reviews(models.Model):
    # Django automatically creates an 'id' (Primary Key) column
    #name = models.CharField(max_length=200)
    #description = models.TextField()
    # value = models.DecimalField(max_digits=10, decimal_places=2)

    # review_1 = models.DecimalField(max_digits=10, decimal_places=2)
    # description_1 = models.TextField()

    # review_2 = models.DecimalField(max_digits=10, decimal_places=2)
    # description_2 = models.TextField()

    # review_3 = models.DecimalField(max_digits=10, decimal_places=2)
    # description_3 = models.TextField()

    # review_4 = models.DecimalField(max_digits=10, decimal_places=2)
    # description_4 = models.TextField()

    # review_5 = models.DecimalField(max_digits=10, decimal_places=2)
    # description_5 = models.TextField()


    #created_at = models.DateTimeField(auto_now_add=True)
    #in_stock = models.BooleanField(default=True)

    id = models.BigAutoField(primary_key=True)
    #value = models.IntegerField()
    value = models.ForeignKey(
        ProductItem, 
        on_delete=models.CASCADE, 
        db_column='value'  # Explicitly tell Django the database column name is 'value'
    )

    review_1 = models.DecimalField(max_digits=10, decimal_places=2)
    description_1 = models.TextField()

    class Meta:
        db_table = 'myapp_reviews'  # Crucial! Tells Django to use your existing table instead of making a new one.
        managed = False  # Tells Django not to alter or delete this table via migrations

    # def __str__(self):
    #     return self.name
