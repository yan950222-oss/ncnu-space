from django import forms

from .models import Room


class RoomAdminForm(forms.ModelForm):
    name = forms.ChoiceField(
        label="名稱",
        choices=(
            ("", "請選擇教室名稱"),
            ("一般教室", "一般教室"),
            ("視聽教室", "視聽教室"),
        ),
    )

    class Meta:
        model = Room
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        saved_name = self.instance.name
        field = self.fields["name"]

        if not self.instance._state.adding and saved_name and saved_name not in dict(field.choices):
            field.choices = (*field.choices, (saved_name, f"保留目前名稱（{saved_name}）"))
