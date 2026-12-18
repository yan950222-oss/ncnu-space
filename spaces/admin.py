from .room_admin_form import RoomAdminForm
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import AccountCreationForm
from .models import Account, Floor, Room


@admin.register(Account)
class AccountAdmin(UserAdmin):
    add_form = AccountCreationForm
    add_fieldsets = (
        (None, {"fields": ("username", "password1", "password2")}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("帳號審核", {"fields": ("review_status",)}),
    )
    list_display = ("username", "review_status", "is_staff")
    list_filter = ("review_status", "is_staff", "is_superuser")
    readonly_fields = ("is_active",)

    def save_model(self, request, obj, form, change):
        obj.is_active = obj.review_status == Account.Review.APPROVED
        super().save_model(request, obj, form, change)


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    form = RoomAdminForm
    list_display = ("code", "name", "floor", "capacity")
    list_filter = ("floor",)
    search_fields = ("code", "name")


admin.site.register(Floor)