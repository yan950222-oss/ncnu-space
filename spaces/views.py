from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AccountCreationForm
from .models import Account, Floor, Room


def room_list(request):
    keyword = request.GET.get("q", "").strip()
    floor_code = request.GET.get("floor", "")
    rooms = Room.objects.select_related("floor").order_by("code")

    if keyword:
        rooms = rooms.filter(
            Q(code__icontains=keyword) | Q(name__icontains=keyword)
        )
    if floor_code:
        rooms = rooms.filter(floor__code=floor_code)

    return render(request, "room_list.html", {
        "rooms": rooms,
        "floors": Floor.objects.order_by("code"),
        "keyword": keyword,
        "floor_code": floor_code,
    })


def room_detail(request, code):
    room = get_object_or_404(Room.objects.select_related("floor"), code=code)
    return render(request, "room_detail.html", {"room": room})
def register(request):
    form = AccountCreationForm(request.POST if request.method == "POST" else None)

    if request.method == "POST" and form.is_valid():
        account = form.save(commit=False)
        account.review_status = Account.Review.PENDING
        account.is_active = False
        account.save()

        messages.success(request, "註冊已送出，請等待管理員審核。")
        return redirect("login")

    return render(request, "account_form.html", {
        "form": form,
        "title": "註冊",
    })
def floor_plan(request, code):
    floor = get_object_or_404(Floor, code=code)
    pins = floor.rooms.filter(
        map_x__isnull=False,
        map_y__isnull=False,
    ).order_by("code")

    return render(request, "floor_plan.html", {
        "floor": floor,
        "pins": pins,
    })