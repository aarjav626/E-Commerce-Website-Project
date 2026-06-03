from .models import ProductItem
from django.shortcuts import render, HttpResponse , get_object_or_404 , redirect
from django.core.paginator import Paginator
from .models import reviews
from django.db.models import Avg
#from django.contrib.postgres.aggregates import JSONArrayAgg
from django.db.models.functions import JSONObject

from django.contrib.postgres.aggregates import ArrayAgg  # <-- Use ArrayAgg instead


# Create your views here.
def home(request):
    return render(request, "home.html")

def search_ProductItem(request):
    query = request.GET.get('q','')
    items = ProductItem.objects.all()
    results = items.filter(name__icontains=query)
    return render(request, 'search_results.html', {
    'results': results, 
    'q': query
})


def product_detail(request, product_id):
    # This fetches the product or safely throws a clean 404 if it doesn't exist
    product = get_object_or_404(ProductItem, id=product_id)
    
    # This looks for your detail_page.html inside your templates folder
    return render(request, 'detail_page.html', {'product': product})

#

def add_to_cart(request, product_id):
    if request.method == "POST":
        # Get the current cart from the user's session, or initialize an empty dictionary
        cart = request.session.get('cart', {})
        
        # Convert product_id to string since session keys must be strings
        prod_id_str = str(product_id)
        
        # Increase quantity if it exists, otherwise set it to 1
        if prod_id_str in cart:
            cart[prod_id_str] += 1
        else:
            cart[prod_id_str] = 1
            
        # Save the updated cart back into the session
        request.session['cart'] = cart
        
        # Redirect the user to the cart overview page
        return redirect('view-cart')
    
    return redirect('home')

def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_cost = 0
    
    # Fetch the actual Product objects from the database based on session IDs
    for product_id, quantity in cart.items():
        product = get_object_or_404(ProductItem, id=int(product_id))
        item_total = product.cost * quantity
        total_cost += item_total
        
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total
        })
        
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_cost': total_cost
    })


def remove_from_cart(request, product_id):
    if request.method == "POST":
        cart = request.session.get('cart', {})
        prod_id_str = str(product_id)

        # Check if the item exists in the cart, then delete it
        if prod_id_str in cart:
            del cart[prod_id_str]
            # Save the session to apply the changes
            request.session['cart'] = cart
            
        return redirect('view-cart')
        
    return redirect('home')


def search_ProductItem(request):
    
    query = request.GET.get('q', '')
    
    # 1. Gather all matching objects from database
    if query:
        results_list = ProductItem.objects.filter(name__icontains=query)
    else:
        results_list = ProductItem.objects.all()

    # 2. Setup paginator to break things into chunks of 3
    paginator = Paginator(results_list, 3)

    # 3. Read what page the user is currently trying to look at
    page_number = request.GET.get('page')
    
    # 4. Extract just that specific page chunk
    paginated_results = paginator.get_page(page_number)

    # 5. CRITICAL: Pass the paginated object under the key 'results'
    context = {
        'results': paginated_results,  # <-- This must match your template variable exactly!
        'q': query
    }
    
    return render(request, 'search_results.html', context)



# def display_table(request):
#     # Fetch all rows from your PostgreSQL table
#     all_rows = reviews.objects.all().order_by('id')
    
#     # Pass the data into the HTML template context
#     return render(request, 'index.html', {'rows': all_rows})

def display_table(request):
    # 1. Fetch all rows for the main table
    all_rows = reviews.objects.all().order_by('id')
    
    # 2. Automatically group by 'value' and calculate the average for each group
    # This generates a SQL 'GROUP BY value' query behind the scenes
    grouped_averages = reviews.objects.values('value').annotate(
        avg_review=Avg('review_1')
    ).order_by('value')
    
    # Pass both datasets to the template
    context = {
        'rows': all_rows,
        'grouped_averages': grouped_averages
    }
    
    return render(request, 'index.html', context)



def display_single_review(request):
    try:
        # Fetch the exact row where ID is 1
        single_row = reviews.objects.get(id=3)
    except reviews.DoesNotExist:
        single_row = None  # Handle the error if ID 1 doesn't exist

    return render(request, 'single_review.html', {'record': single_row})



# def display_grouped_reviews(request):
#     # This mimics SQL: 
#     # SELECT value, JSON_AGG(json_build_object('id', id, 'review_1', review_1, 'description_1', description_1)) 
#     # FROM your_table GROUP BY value;
    
#     grouped_data = reviews.objects.values('value').annotate(
#         items=JSONArrayAgg(
#             models.functions.JSONObject(
#                 id='id',
#                 review_1='review_1',
#                 description_1='description_1'
#             )
#         )
#     ).order_by('value')

#     return render(request, 'grouped_reviews.html', {'groups': grouped_data})


def display_grouped_reviews(request):
    # This correctly groups by 'value' and builds an array of JSON objects per group
    grouped_data = reviews.objects.values('value').annotate(
        items=ArrayAgg(
            JSONObject(
                id='id',
                review_1='review_1',
                description_1='description_1'
            )
        )
    ).order_by('value')

    return render(request, 'grouped_reviews.html', {'groups': grouped_data})


# def search_products(request):
#     query = request.GET.get('q', '').strip()
#     results = []
#     product = None

#     if query.isdigit(): # Ensure the search input is a number/ID
#         product = ProductItem.objects.filter(id=query).first()
#         # Find all reviews where 'value' column matches this product's ID
#         results = Reviews.objects.filter(value=query).order_by('id')

#     return render(request, 'search_results.html', {
#         'query': query,
#         'product': product,
#         'results': results
#     })



# def product_detail_view(request, product_id):
#     # 1. Grab the product
#     product = ProductItem.objects.get(id=product_id)
    
#     # 2. Automatically grab all matching reviews using the _set relationship!
#     # This completely replaces: Reviews.objects.filter(value=product_id)
#     all_matching_reviews = product.reviews_set.all()
    
#     return render(request, 'detail_page.html', {
#         'product': product, 
#         'reviews': all_matching_reviews
#     })



def product_detail_view(request, product_id):
    all_rows = reviews.objects.all().order_by('id')
    
    # 2. Automatically group by 'value' and calculate the average for each group
    # This generates a SQL 'GROUP BY value' query behind the scenes
    grouped_averages = reviews.objects.values('value').annotate(
        avg_review=Avg('review_1')
    ).order_by('value')
    
    # Pass both datasets to the template
    context = {
        'rows': all_rows,
        'grouped_averages': grouped_averages
    }
    
    #return render(request, 'index.html', context)
    # Safe way to fetch the product or show a 404 page if it doesn't exist
    product = get_object_or_404(ProductItem, id=product_id)
    
    # Using the Foreign Key backward lookup to get all matching reviews
    all_matching_reviews = product.reviews_set.all().order_by('id')
    
    return render(request, 'detail_page.html', {'product': product, 'reviews': all_matching_reviews}, context)


# return render(request, 'detail_page.html', {
#         'product': product, 
#         'reviews': all_matching_reviews
#     })


