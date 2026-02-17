from django.shortcuts import render,redirect, get_object_or_404
from .models import *
from django.contrib import messages
from django.db.models import Q

def shop(request):
    category = request.GET.get('category')  # fruit / vegetable

    if category:
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()

    return render(request, "shop.html", {
        "products": products,
        "selected_category": category
    })



# Add to Cart
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        product=product
    )

    if not created:
        cart_item.quantity += 1

    cart_item.save()
    return redirect('cart')
 

# Cart Page
def cart(request):
    # Get all cart items
    items = Cart.objects.all()

    # Calculate subtotal for each item
    for item in items:
        item.subtotal = item.product.price * item.quantity

    # Calculate total cart price
    total_price = sum(item.subtotal for item in items)

    # Optional: set flat shipping
    shipping = 3.00
    total_with_shipping = total_price + shipping

    return render(request, "cart.html", {
        "items": items,
        "total_price": total_price,
        "shipping": shipping,
        "total_with_shipping": total_with_shipping
    })
# Increase Quantity
def plus_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item = get_object_or_404(Cart, product=product)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart')


# Decrease Quantity
def minus_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item = get_object_or_404(Cart, product=product)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('cart')


# Remove Item
def remove_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Cart.objects.filter(product=product).delete()
    return redirect('cart')

from .models import Chackout, Cart, OrderItem

def chackout(request):
    cart_items = Cart.objects.select_related('product')
    subtotal = 0

    for item in cart_items:
        item.total_price = item.product.price * item.quantity
        subtotal += item.total_price

    shipping = 50 if subtotal > 0 else 0
    
    total = subtotal + shipping

    if request.method == 'POST':
        checkout = Chackout.objects.create(
            firstname=request.POST.get('firstname', ''),
            lastname=request.POST.get('lastname', ''),
            companyname=request.POST.get('companyname', ''),
            address=request.POST.get('address', ''),
            city=request.POST.get('city', ''),
            country=request.POST.get('country', ''),
            pincode=request.POST.get('pincode', 0),
            mobile=request.POST.get('mobile', 0),
            email=request.POST.get('email', ''),
            create_account=True if request.POST.get('create_account') else False,
            ship_to_different_address=request.POST.get('ship_to_different_address', ''),
            notes=request.POST.get('notes', '')
        )

        # Save cart items as order items
        for item in cart_items:
            OrderItem.objects.create(
                checkout=checkout,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        # Clear cart after order
        cart_items.delete()

        # return redirect('order_success', order_id=checkout.id)

    return render(request, "chackout.html", {
        'items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total
    })
    
def index(request): 
    return render(request, "index.html")



def shopdetail(request):
    return render(request, "shop-detail.html")



def search_item(request):
    query = request.GET.get('q', '').strip()

    if not query:
        return redirect('shop')

    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(descriptions__icontains=query)   # FIXED field name
    )

    return render(request, 'shop.html', {
        'products': products,
        'query': query
    })


def testimonial(request):
    return render(request, "testimonial.html")

def contact(request):
    if request.method == "POST" :
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )
        
        messages.success(request, "Message sent successfully!")
    return render(request,"contact.html")


def reg(request):
    if request.method == "POST":
        try:
            name = request.POST.get("name")
            contact = request.FILES.get("contact")  # FIXED
            email = request.POST.get("email")
            password = request.POST.get("password")
            address = request.POST.get("address")

            Register.objects.create(
                name=name,
                contact=contact,
                email=email,
                password=password,
                address=address
            )

            messages.success(request, "Registration successful!")
            return redirect("login")

        except Exception as e:
            # Any unexpected error
            messages.error(request, f"Error occurred: {e}")
            return render(request, "register.html")

    # GET request
    return render(request, "register.html")


def log(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Register.objects.filter(email=email, password=password).first()
            if user:
                messages.success(request, "Login successful")
                return redirect("index")
            else:
                messages.error(request, "Invalid email or password")
                return render(request, "login.html", {"email": email})
        except Exception as e:
            messages.error(request, f"Login failed: {str(e)}")
            return render(request, "login.html", {"email": email})

    # GET request → just show login form
    return render(request, "login.html")


