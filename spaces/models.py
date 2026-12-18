from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator
from django.db import models


class Account(AbstractUser):
    class Review(models.TextChoices):
        PENDING = "pending", "待審核"
        APPROVED = "approved", "已通過"
        REJECTED = "rejected", "已駁回"

    review_status = models.CharField(
        "審核狀態",
        max_length=8,
        choices=Review.choices,
        default=Review.APPROVED,
    )


class Floor(models.Model):
    code = models.SlugField("樓層代號", unique=True)
    name = models.CharField("樓層名稱", max_length=30)
    plan = models.ImageField("樓層圖", upload_to="floor-plans/", blank=True)

    def __str__(self):
        return self.name


class Room(models.Model):
    code = models.CharField("教室編號", max_length=30, unique=True)
    name = models.CharField("名稱", max_length=100)
    floor = models.ForeignKey(
        Floor,
        on_delete=models.PROTECT,
        related_name="rooms",
        verbose_name="所在樓層",
    )
    capacity = models.PositiveIntegerField("容納人數", null=True, blank=True)
    equipment = models.TextField("設備", blank=True)
    managing_unit = models.CharField("管理單位", max_length=100, blank=True)
    source_url = models.URLField("資料來源", blank=True)
    panorama = models.ImageField(
        "360° 全景照片", upload_to="panoramas/", blank=True,
    )
    map_x = models.PositiveSmallIntegerField(
        "圖上 X 座標（%）",
        null=True,
        blank=True,
        validators=[MaxValueValidator(100)],
    )
    map_y = models.PositiveSmallIntegerField(
        "圖上 Y 座標（%）",
        null=True,
        blank=True,
        validators=[MaxValueValidator(100)],
    )

    def __str__(self):
        return f"{self.code} {self.name}"