from django.contrib import admin
from django.urls import path
from voting import views


urlpatterns = [
    path('blockchain/', views.blockchain_view, name='blockchain'),
]

urlpatterns = [

    path('', views.home),  # Home page (Voting Webpage)

    path('admin/', admin.site.urls),
    path('dashboard/', views.blockchain_dashboard, name='dashboard'),

    path('vote/', views.cast_vote),

    path('mine/', views.mine_block),

    path('chain/', views.get_chain),

    path('validate/', views.validate_chain),

    path('results/', views.results),

    path('blockchain/', views.blockchain_view),
    path('results/', views.vote_results, name='results'),
    path('explorer/', views.explorer, name='explorer'),
    path('verify/', views.verify_chain, name='verify'),

]
