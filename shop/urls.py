# from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', views.index , name="shophome"),
    path('products/<int:id>/', views.products , name="products"),
    path('all_products/', views.all_products , name="all_products"),
    path('save-design/', views.save_design , name="save_design"),
    path('blog/', views.blog , name="blog"),
    path('blog/<slug:slug>/', views.blog_detail , name="blog_detail"),              # client: URL = /blog/<post title>/
    # Old blog links (/blog_detail/<slug>/) -> /blog/<slug>/ (permanent, keeps Google rankings)
    path('blog_detail/<slug:slug>/', RedirectView.as_view(url='/blog/%(slug)s/', permanent=True), name="blog_detail_old"),
    path('retrieve-design/', views.retrieve_design_view, name='retrieve_design_request'),
    path("verify-code/", views.verify_design_code, name="verify_design_code"),
    path('design/<uid>/', views.load_design , name="load_design"),
    path('product_detail/<int:id>/', views.product_detail , name="product_detail"),
    path('service_detail/<int:id>/', views.service_detail , name="service_detail"),
    path('get_apparel_for/<int:id>/', views.get_apparel_for , name="get_apprel_for"),
    path('services/<slug:slug>/', views.service_page, name="service_page"),                 # custom URLs (slug set in the admin)
    path('get-apparel-for/<slug:slug>/', views.get_apparel_for_page, name="get_apparel_for_page"),
    path('contact_sales/', views.contact_sales , name="contact_sales"),
    path('contact_support/', views.contact_support , name="contact_support"),
    path('our_story/', views.our_story , name="our_story"),
    path('instant-quote/', views.instant_quote, name="instant_quote"),               # Instant Quote on its own page
    # Old Shop page -> new Shop page (permanent, keeps Google rankings)
    path('specials/', RedirectView.as_view(url='/shop/', permanent=True, query_string=True), name="specials"),

    # Shop pages (ShopDesign). Fixed paths first, then /shop/<occasion-slug>/
    path('shop/', views.shop_home, name="shop_home"),
    path('shop/occasions/', views.shop_occasions, name="shop_occasions"),
    path('shop/designs/', views.shop_designs, name="shop_designs"),
    path('shop/design/<slug:slug>/', views.shop_design_detail, name="shop_design_detail"),
    path('shop/<slug:slug>/', views.shop_occasion, name="shop_occasion"),
    path('product/<int:myid>', views.product , name="product"),
    path('category/', views.category , name="category"),
    path('checkout/', views.checkout , name="checkout"),
    path('cart/', views.cart , name="cart"),
    # path('contact/', views.contact , name="contact"),
    path('order_tracker/', views.order_tracker , name="order_tracker"),
    # path('about/', views.about , name="about"),
    path('login/', views.loginsys , name="loginsys"),
    path('logout/', views.logoutsys , name="logoutsys"),
    path('singup/', views.singup , name="singup"),
    path('search/', views.search , name="search"),
    path('terms-conditions/', views.terms_conditions , name="terms-conditions"),
    path('privacy-policy/', views.privacy_policy , name="privacy_policy"),
    path('shipping-policy/', views.shipping_policy , name="shipping_policy"),
    path('search_sticker/', views.search_sticker , name="search_sticker"),
    path('search_sticker_by_category/', views.search_sticker_by_category , name="search_sticker"),
    path('check_coupon/', views.check_coupon , name="check_coupon"),
    # path('allstores/', views.allstores , name="allstores"),
    # path('store/', views.store , name="store"),
    # path('seller/', views.seller , name="seller"),
    # path('sellerinfo/', views.sellerinfo , name="sellerinfo"),
    # path('signup-for-seller/', views.singupseller , name="singupseller"),
    # path('login-for-seller/', views.loginseller , name="loginseller"),
    # path('deshboard/', views.deshboard , name="deshboard"),
    # path('product-add/', views.productadd , name="productadd"),
    path('filter-data/', views.filter_data , name="filter_data"),
    path('load-more/', views.load_more , name="load-more"),
    path('carthtmlssdsd/', views.shopping_list , name="shopping_list"),
    path('flash-product-data/', views.flash_product_filter , name="flashproduct_filter"),
    path('flash-sale/', views.flash_sale , name="flash_sale"),
    path('service/', views.service , name="service"),
    path('rating/', views.rating , name="rating"),
    path('search_suggestion/', views.search_suggestion , name="search_suggestion"),
    path('customize-editor/<int:id>/<str:slug>/<int:pid>/', views.customizeEditor , name="customizeEditor"),
    path('design-lab/', views.design_lab, name="design_lab"),
    path('design-lab/save/', views.design_lab_save, name="design_lab_save"),
    path('cart/add-blank/', views.add_blank_to_cart, name="add_blank_to_cart"),   # "Buy blank" (no design)
    path('quote-data/', views.quote_data, name="quote_data"),                     # Instant Quote prices
    path('check_available/' , views.check_available , name="size"),
    path('loadmore-sticker/', views.loadmore_sticker , name="loadmore_sticker"),
    path('add-to-cart/', views.add_to_cart , name="add_to_cart"),
    path('add-to-cart-special/', views.add_to_cart_special , name="add_to_cart"),
    path('add-to-cart-shop-design/', views.add_to_cart_shop_design , name="add_to_cart_shop_design"),
    path('inspo-request/', views.inspo_request, name="inspo_request"),
    path('delete-cart-item/<int:cart_id>/', views.delete_cart_item, name='delete_cart_item'),
    path('get-sizes/<int:product_id>/', views.get_sizes_for_color, name='get_sizes_for_color'),

    # path("products/filter/", views.filter_products, name="filter_products"),
    path('filter-products/', views.filter_products, name='filter_products'),

    path('stripe/success/', views.stripe_success, name='stripe_success'),
    path('stripe/cancel/', views.stripe_cancel, name='stripe_cancel'),






 
]

# Product pages with custom URLs - must stay LAST so they never hide a real page:
# /<category-slug>/ lists the styles, /<category-slug>/<style-slug>/ is the product page.
urlpatterns += [
    path('<slug:cat_slug>/', views.category_styles, name='category_styles'),
    path('<slug:cat_slug>/<slug:style_slug>/', views.style_page, name='style_page'),
]
