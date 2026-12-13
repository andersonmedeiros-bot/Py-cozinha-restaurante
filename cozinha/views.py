from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.forms import UserCreationForm

from cozinha.models import Cook, Dish, DishType


class DishTypeListView(generic.ListView):
    model = DishType
    context_object_name = "dish_type_list"
    template_name = "cozinha/dish_type_list.html"


class DishTypeCreateView(generic.CreateView):
    model = DishType
    fields = "__all__"
    template_name = "cozinha/dish_type_form.html"
    success_url = reverse_lazy("dish-type-list")


class DishTypeUpdateView(generic.UpdateView):
    model = DishType
    fields = "__all__"
    template_name = "cozinha/dish_type_form.html"
    success_url = reverse_lazy("dish-type-list")


class DishTypeDeleteView(generic.DeleteView):
    model = DishType
    template_name = "cozinha/dish_type_confirm_delete.html"
    success_url = reverse_lazy("dish-type-list")


class DishListView(generic.ListView):
    model = Dish
    queryset = Dish.objects.select_related("dish_type")
    template_name = "cozinha/dish_list.html"


class DishDetailView(generic.DetailView):
    model = Dish
    template_name = "cozinha/dish_detail.html"


class DishCreateView(generic.CreateView):
    model = Dish
    fields = "__all__"
    success_url = reverse_lazy("dish-list")


class DishUpdateView(generic.UpdateView):
    model = Dish
    fields = "__all__"
    success_url = reverse_lazy("dish-list")


class DishDeleteView(generic.DeleteView):
    model = Dish
    success_url = reverse_lazy("dish-list")

class CookCreateForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Cook
        fields = ("username", "first_name", "last_name", "years_of_experience")


class CookListView(generic.ListView):
    model = Cook
    context_object_name = "cook_list"
    template_name = "cozinha/cook_list.html"


class CookDetailView(generic.DetailView):
    model = Cook
    context_object_name = "cook"
    template_name = "cozinha/cook_detail.html"


class CookCreateView(generic.CreateView):
    model = Cook
    form_class = CookCreateForm
    template_name = "cozinha/cook_form.html"
    success_url = reverse_lazy("cook-list")


class CookUpdateView(generic.UpdateView):
    model = Cook
    fields = ("username", "first_name", "last_name", "years_of_experience")
    template_name = "cozinha/cook_form.html"
    success_url = reverse_lazy("cook-list")


class CookDeleteView(generic.DeleteView):
    model = Cook
    context_object_name = "cook"
    template_name = "cozinha/cook_confirm_delete.html"
    success_url = reverse_lazy("cook-list")
